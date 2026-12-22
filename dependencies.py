
from fastapi import Depends, HTTPException
from main import SECRET_KEY, ALGORITHM, oauth2_schema
from models import db, Usuario
from sqlalchemy.orm import sessionmaker, Session
from jose import jwt, JWTError


def pegar_sessao():
    try:
        SessionLocal = sessionmaker(bind=db)
        session = SessionLocal()
        yield session
    finally:
        session.close()


def verificar_token(
    token: str = Depends(oauth2_schema),
    session: Session = Depends(pegar_sessao)):
    try:
        dic_info = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])

        if dic_info.get("type") != "access":
            raise HTTPException(
                status_code=401,
                detail="Não é um access token")

        id_usuario = int(dic_info.get("sub"))

    except JWTError:
        raise HTTPException(
            status_code=401,
            detail="Acesso Negado, verifique a validade do token" )
    
    except (ValueError, TypeError):
        raise HTTPException(
            status_code=401,
            detail="ID do usuário inválido")

    usuario = session.query(Usuario).filter(
        Usuario.id == id_usuario).first()

    if not usuario:
        raise HTTPException(
            status_code=401,
            detail="Acesso Inválido" )

    return usuario


def verificar_refresh_token(
    token: str = Depends(oauth2_schema),
    session: Session = Depends(pegar_sessao)):
    try:
        dic_info = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])

        if dic_info.get("type") != "refresh":
            raise HTTPException(
                status_code=401,
                detail="Não é um refresh token"
            )

        id_usuario = int(dic_info.get("sub"))

    except JWTError:
        raise HTTPException(
            status_code=401,
            detail="Refresh token inválido ou expirado")
    
    except (ValueError, TypeError):
        raise HTTPException(
            status_code=401,
            detail="ID do usuário inválido" )

    usuario = session.query(Usuario).filter(
        Usuario.id == id_usuario).first()

    if not usuario:
        raise HTTPException(
            status_code=401,
            detail="Usuário não encontrado" )

    return usuario
