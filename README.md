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
