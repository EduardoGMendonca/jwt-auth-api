# API de Autenticação JWT com FastAPI e PostgreSQL
Este projeto implementa uma API RESTful de alto desempenho para autenticação e gerenciamento de usuários utilizando JSON Web Tokens (JWT). A solução oferece segurança robusta com hashing de senhas (bcrypt), integração com um banco de dados PostgreSQL e validação de email.

## Tecnologias Principais
Tecnologia	Descrição
Python	Linguagem de desenvolvimento.
FastAPI	Framework moderno e rápido para construção de APIs.
PostgreSQL	Banco de dados relacional robusto (via psycopg2-binary).
SQLAlchemy	ORM (Mapeador Objeto-Relacional) para manipulação de dados.
JWT	Padrão para criação de tokens de acesso seguros (via python-jose).
Bcrypt	Algoritmo de hashing seguro para senhas (via passlib).

## Instalação e Configuração
Siga os passos abaixo para configurar e rodar a API em seu ambiente local.

Pré-requisitos
Python 3.8+

Servidor PostgreSQL em execução (localmente ou via serviço de cloud).

1. Clonar o Repositório
Bash

git clone https://github.com/EduardoGMendonca/Portfolio_projects.git
cd Portfolio_projects/jwt-auth-api
2. Configurar o Ambiente Virtual e Dependências
Bash

#### Cria o ambiente virtual
python -m venv .venv

#### Ativa o ambiente virtual (Windows PowerShell)
.venv\Scripts\Activate.ps1

#### Instala todas as dependências
pip install -r requirements.txt
3. Configurar Variáveis de Ambiente (Segurança Pública)
Crie um arquivo chamado .env na raiz da pasta jwt-auth-api.

Atenção: Use esta estrutura e substitua os placeholders pelos seus valores reais.

Snippet de código

#### Configurações do Banco de Dados PostgreSQL
DATABASE_URL="postgresql://USUARIO:SENHA@HOST:PORTA/NOMEDOBANCO"

## Configurações de Segurança do JWT
#### A SECRET_KEY deve ser uma string longa e aleatória, gerada criptograficamente.
SECRET_KEY="SUA_CHAVE_SECRETA_CRIPOGRAFICAMENTE_GERADA" 
ALGORITHM="HS256"
ACCESS_TOKEN_EXPIRE_MINUTES=60
Nota de Segurança: O arquivo .env está no .gitignore e NÃO será enviado ao repositório público. Use valores seguros e complexos em seu ambiente de desenvolvimento.

4. Inicializar o Banco de Dados
Execute o arquivo create_table.py para criar as tabelas de usuário necessárias no banco de dados configurado:

Bash

python create_table.py
Rotas da API (Endpoints)
A API inicia automaticamente a documentação interativa (Swagger UI) em http://127.0.0.1:8000/docs.

Método	Endpoint	Descrição	Requer Autenticação
POST	/auth/register	Cria um novo usuário (validação de email inclusa).	Não
POST	/auth/login	Gera um token JWT para um usuário válido.	Não
GET	/users/me	Retorna informações do usuário autenticado.	Sim
GET	/users/{user_id}	Retorna um usuário específico pelo ID.	Sim
PUT	/users/{user_id}	Atualiza dados de um usuário existente.	Sim
DELETE	/users/{user_id}	Exclui um usuário do sistema.	Sim

## Como Rodar
Com o ambiente virtual ativado, inicie o servidor da aplicação:

Bash

uvicorn main:app --reload
A API estará rodando em: http://127.0.0.1:8000