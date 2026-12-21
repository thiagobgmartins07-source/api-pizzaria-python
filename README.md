# 🍕 API de Pizzaria

> 🚧 **STATUS: EM CONSTRUÇÃO** — Este projeto ainda não foi finalizado. Estou desenvolvendo e aprimorando as funcionalidades aos poucos, conforme avanço nos estudos de Python e desenvolvimento backend.

API REST para gerenciamento de usuários e pedidos de uma pizzaria, desenvolvida em Python com FastAPI. Este é um projeto pessoal de aprendizado e prática.

## 🛠️ Tecnologias

- **Python**
- **FastAPI** — criação das rotas da API
- **SQLAlchemy** — ORM e acesso ao banco de dados
- **SQLite** — banco de dados local
- **Pydantic** — validação dos dados
- **Alembic** — controle de migrações do banco
- **JWT (python-jose)** — geração e validação de tokens
- **Passlib / bcrypt** — hash e verificação de senhas
- **Uvicorn** — servidor ASGI

## ✨ Funcionalidades implementadas até o momento

### Autenticação e usuários
- Cadastro de usuários.
- Verificação para evitar cadastro com e-mail já utilizado.
- Armazenamento de senha com hash.
- Login com geração de access token e refresh token.
- Validação de token para proteger as rotas de pedidos.

### Pedidos
- Rota protegida para acesso à área de pedidos.
- Criação de pedidos associados a um usuário.
- Estrutura de dados para pedidos e itens de pedido.
- Estrutura inicial para cancelamento de pedidos.

**Atenção:** as funcionalidades listadas representam o estado atual do código. Algumas partes ainda precisam de ajustes, testes e conclusão. O projeto não está pronto para produção.

## 📁 Estrutura do projeto

```text
api-pizzaria-python/
├── alembic/
│   └── versions/       # Migrações do banco de dados
├── auth_routes.py      # Rotas de cadastro e autenticação
├── dependencies.py     # Sessão do banco e validação de tokens
├── main.py             # Inicialização da aplicação FastAPI
├── models.py           # Modelos e tabelas do banco
├── order_routes.py     # Rotas de pedidos
├── schemas.py          # Schemas de validação com Pydantic
├── requirements.txt    # Dependências do projeto
└── alembic.ini         # Configuração do Alembic
```

## ⚙️ Como executar localmente

### 1. Clone o repositório

```bash
git clone https://github.com/thiagobgmartins07-source/api-pizzaria-python.git
cd api-pizzaria-python
```

### 2. Crie e ative um ambiente virtual

Windows:

```bash
python -m venv venv
venv\Scripts\activate
```

Linux / macOS:

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Instale as dependências

```bash
pip install -r requirements.txt
```

### 4. Configure as variáveis de ambiente

Crie um arquivo chamado `.env` na raiz do projeto:

```env
SECRET_KEY=sua_chave_secreta
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

Use uma chave secreta própria e mantenha o arquivo `.env` fora do Git. O projeto já possui regras no `.gitignore` para ignorar arquivos de ambiente.

### 5. Inicie a aplicação

```bash
uvicorn main:app --reload
```

A API será iniciada localmente em:

`http://127.0.0.1:8000`

## 📚 Documentação da API

Com a aplicação em execução, acesse a documentação interativa gerada pelo FastAPI:

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## 🔌 Rotas disponíveis no código

| Método | Rota | Descrição |
|---|---|---|
| GET | `/auth/` | Rota inicial de autenticação |
| POST | `/auth/criar_conta` | Cadastro de usuário |
| POST | `/auth/login` | Login e geração de tokens |
| POST | `/auth/refresh` | Renovação do access token |
| GET | `/pedidos/` | Acesso à rota protegida de pedidos |
| POST | `/pedidos/pedido` | Criação de pedido |

As rotas de pedidos exigem autenticação via Bearer Token. Consulte o Swagger para visualizar os parâmetros e testar as requisições.

## 🎯 Objetivo de aprendizado

Neste projeto, estou praticando conceitos importantes de desenvolvimento backend, como:

- Construção de APIs REST.
- Organização de rotas e responsabilidades em módulos.
- Modelagem de dados e relacionamento entre tabelas.
- Operações com banco de dados usando SQLAlchemy.
- Validação de entrada com Pydantic.
- Autenticação e autorização com JWT.
- Proteção de senhas com hash.
- Uso de variáveis de ambiente e migrações de banco.

---

**Desenvolvido por Thiago Borges**  
Projeto pessoal de estudos em Python e desenvolvimento backend.
