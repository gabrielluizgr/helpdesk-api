# HelpDesk API

Sistema web e API REST para gerenciamento de chamados técnicos (tickets), controle de status, prioridades e histórico de alterações.

## Tecnologias

- Backend: Python, FastAPI, SQLAlchemy, Pydantic e Alembic
- Banco de Dados: SQLite
- Frontend: HTML, CSS e JavaScript (Fetch API + Modais)

## Funcionalidades

- Cadastro de usuários/técnicos e abertura de chamados.
- Listagem de tickets com filtros por `status`, `priority` e técnico responsável.
- Atualização parcial de chamados (`PATCH`) com controle de ciclo de vida (`open`, `in_progress`, `waiting`, `resolved`), exigência de texto de resolução e possibilidade de reabertura.
- Registro automático de histórico (`TicketHistory`) a cada mudança relevante.
- Interface web estática integrada para listar, criar, atualizar status inline e incluir chamados.

## Como Rodar Localmente

1. Clone o repositório e acesse a pasta:
   ```bash
   git clone [https://github.com/gabrielluizgr/helpdesk-api.git](https://github.com/gabrielluizgr/helpdesk-api.git)
   cd helpdesk-api

2. Crie e ative o ambiente virtual
   ```bash
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1

3. Instale as dependências e aplique as migrações:
   ```bash
   pip install -r requirements.txt
   alembic upgrade head
   
4. Inicie o servidor:
   ```bash
   uvicorn app.main:app --reload

5. Acesse `http://127.0.0.1:8000` para a interface web ou `http://127.0.0.1:8000/docs` para a documentação interativa (Swagger).

## Principais Endpoints

- Método (POST) Rota (/users) Descrição (Cria um novo usuário)
- Método (GET) Rota (/users) Descrição (Lista os usuários cadastrados)
- Método (POST) Rota (/tickets) Descrição (Cria um novo chamado)
- Método (GET) Rota (/tickets) Descrição (Lista os tickets com filtros)
- Método (PATCH) Rota (/tickets/{ticket_id) Descrição (Atualiza parcialmente os campos de algum chamado e registra histórico)
- Método (DELETE) Rota (/tickets/{ticket_id) Descrição (Remove um chamado)
