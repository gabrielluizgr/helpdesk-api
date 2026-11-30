const API_URL = 'http://127.0.0.1:8000';

const modal = document.getElementById('modal-chamado');
const btnAbrir = document.getElementById('btn-abrir-modal');
const btnFechar = modal ? modal.querySelector('.btn-fechar-modal') : null;
const formulario = document.getElementById('ticket-form');

const modalUsuario = document.getElementById('modal-usuario');
const btnAbrirUsuario = document.getElementById('btn-abrir-usuario');
const btnFecharUsuario = document.getElementById('btn-fechar-usuario');
const formUsuario = document.getElementById('user-form');       

if (btnAbrirUsuario && modalUsuario && btnFecharUsuario) {
    btnAbrirUsuario.addEventListener('click', () => {
        modalUsuario.classList.add('active');
    });

    btnFecharUsuario.addEventListener('click', () => {
        modalUsuario.classList.remove('active');
    });

    window.addEventListener('click', (evento) => {
        if (evento.target === modalUsuario) {
            modalUsuario.classList.remove('active');
        }
    });
}

if (formUsuario) {
    formUsuario.addEventListener('submit', async function(evento) {
        evento.preventDefault();

        const novoUsuario = {
            name: document.getElementById('user-name').value,
            email: document.getElementById('user-email').value,
            hashed_password: document.getElementById('user-password').value,
            role: document.getElementById('user-role').value
        };

        try {
            const resposta = await fetch(`${API_URL}/users/`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify(novoUsuario)
            });

            if (!resposta.ok) {
                const erroData = await resposta.json();
                throw new Error(erroData.detail || 'Erro ao cadastrar usuário.');
            }

            const usuarioCriado = await resposta.json();
            alert(`Usuário "${usuarioCriado.name}" cadastrado com ID #${usuarioCriado.id}!`);
            formUsuario.reset();
            modalUsuario.classList.remove('active');

        } catch (erro) {
            console.error('Erro:', erro);
            alert('Erro ao cadastrar usuário: ' + erro.message);
        }
    });
}

if (btnAbrir && modal && btnFechar) {
    btnAbrir.addEventListener('click', () => {
        modal.classList.add('active');
    });

    btnFechar.addEventListener('click', () => {
        modal.classList.remove('active');
    });

    window.addEventListener('click', (evento) => {
        if (evento.target === modal) {
            modal.classList.remove('active');
        }
    });
}

async function carregarChamados() {
    try {
        const resposta = await fetch(`${API_URL}/tickets/`);
        
        if (!resposta.ok) {
            throw new Error('Erro ao buscar os chamados.');
        }

        const tickets = await resposta.json();
        
        const container = document.getElementById('tickets-list');
        if (!container) return;
        
        container.innerHTML = ''; 

        if (tickets.length === 0) {
            container.innerHTML = '<p style="text-align: center; color: #6c757d; padding: 20px;">Nenhum chamado cadastrado no momento.</p>';
            return;
        }

        tickets.forEach(ticket => {
            const card = document.createElement('div');
            card.className = 'ticket-card';
            
            let prioridadeClass = 'badge-medium';
            let prioridadeTexto = 'Média';
            if (ticket.priority === 'low') {
                prioridadeClass = 'badge-low';
                prioridadeTexto = 'Baixa';
            } else if (ticket.priority === 'high') {
                prioridadeClass = 'badge-high';
                prioridadeTexto = 'Alta';
            }

            card.innerHTML = `
                <div class="ticket-main">
                    <div class="ticket-header-line">
                        <span class="ticket-id">#${ticket.id}</span>
                        <h3>${ticket.title}</h3>
                    </div>
                    <p>${ticket.description}</p>
                </div>
                <div class="ticket-meta">
                    <span class="badge ${prioridadeClass}">${prioridadeTexto}</span>
                    <select class="status-select" onchange="alterarStatusChamado(${ticket.id}, this.value)" title="Alterar Status">
                        <option value="open" ${ticket.status === 'open' ? 'selected' : ''}>Aberto</option>
                        <option value="in_progress" ${ticket.status === 'in_progress' ? 'selected' : ''}>Em andamento</option>
                        <option value="resolved" ${ticket.status === 'resolved' ? 'selected' : ''}>Resolvido</option>
                    </select>
                    <span class="client-tag">Cliente ID: ${ticket.client_id}</span>
                    <button class="btn-delete" onclick="deletarChamado(${ticket.id})" title="Excluir Chamado">🗑️</button>
                </div>
            `;
            
            container.appendChild(card);
        });

    } catch (erro) {
        console.error('Erro:', erro);
    }
}

async function deletarChamado(id) {
    if (!confirm(`Tem certeza que deseja excluir o chamado #${id}?`)) {
        return;
    }

    try {
        const resposta = await fetch(`${API_URL}/tickets/${id}`, {
            method: 'DELETE'
        });

        if (!resposta.ok) {
            throw new Error('Erro ao deletar o chamado.');
        }

        carregarChamados();

    } catch (erro) {
        console.error('Erro:', erro);
        alert('Não foi possível excluir o chamado.');
    }
}

if (formulario) {
    formulario.addEventListener('submit', async function(evento) {
        evento.preventDefault(); 

        const title = document.getElementById('title').value;
        const description = document.getElementById('description').value;
        const priority = document.getElementById('priority').value;
        const client_id = parseInt(document.getElementById('client_id').value);

        const novoChamado = {
            title,
            description,
            priority
        };

        try {
            const resposta = await fetch(`${API_URL}/tickets/?client_id=${client_id}`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify(novoChamado)
            });

            if (!resposta.ok) {
                const erroData = await resposta.json();
                throw new Error(erroData.detail || 'Erro ao criar chamado.');
            }

            formulario.reset();     
            modal.classList.remove('active'); 
            carregarChamados();     

        } catch (erro) {
            console.error('Erro:', erro);
            alert('Erro ao criar chamado: ' + erro.message);
        }
    });
}

async function alterarStatusChamado(id, novoStatus) {
    try {
        const resposta = await fetch(`${API_URL}/tickets/${id}`, {
            method: 'PATCH',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ status: novoStatus })
        });

        if (!resposta.ok) {
            const erroData = await resposta.json();
            throw new Error(erroData.detail || 'Erro ao atualizar o status.');
        }

        carregarChamados();

    } catch (erro) {
        console.error('Erro:', erro);
        alert('Não foi possível alterar o status: ' + erro.message);
        carregarChamados();
    }
}

carregarChamados();