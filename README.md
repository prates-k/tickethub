# 🚀 TicketHub — Sistema de Gestão de Ordens de Serviço (SaaS)

O **TicketHub** é uma aplicação voltada para empresas de manutenção, suporte técnico e TI gerenciarem seus chamados de forma inteligente. O projeto foi estruturado com foco em regras de negócio reais, separação clara de níveis de acesso (personas) e inteligência analítica na operação.

---

## 🎯 Objetivo do Produto

Diferente de um CRUD simples, o TicketHub resolve problemas reais de fluxo de trabalho de uma central de atendimento, controlando desde a abertura do chamado pelo cliente até a resolução e monitoramento de métricas por parte da gerência.

---

## 🛠️ Tecnologias Utilizadas

* **Backend:** Python 5.0+ com Django
* **Banco de Dados:** SQLite (Desenvolvimento) / Preparado para PostgreSQL (Produção)
* **Frontend:** HTML5 & Tailwind CSS (via CDN)
* **Versionamento:** Git & GitHub

---

## 👥 Personas do Sistema

O sistema adapta sua interface e permissões de acordo com o papel do usuário logado:
* **Cliente (`CLIENT`):** Abre chamados, acompanha o status das suas solicitações e interage através do histórico de comentários.
* **Técnico de Suporte (`TECH`):** Visualiza a fila geral de chamados, assume ordens de serviço pendentes, altera o status do atendimento e adiciona pareceres técnicos.
* **Administrador/Gestor (`ADMIN`):** Possui controle total do sistema e acesso futuro ao painel de métricas de desempenho da equipe.

---

## 📅 Status do Desenvolvimento (Roadmap)

- [x] **Módulo 1: Fundação & Regras de Acesso (Auth)**
  - Configuração do projeto nativo e ambiente virtual (`venv`).
  - Criação do modelo de usuário customizado (`CustomUser`).
  - Customização do Painel Administrativo do Django para back-office.
- [x] **Módulo 2: Estrutura do Banco de Dados (Core)**
  - Modelagem das tabelas de Ordens de Serviço (`WorkOrder`) e Comentários (`TicketComment`).
  - Relacionamentos complexos e chaves estrangeiras amarradas às regras de negócio.
- [ ] **Módulo 3: Interface do Usuário (Views & Templates)** *(Próximo Passo)*
  - Implementação de telas de Login, Painel do Cliente e Abertura de Chamados com Tailwind CSS.
- [ ] **Módulo 4: Painel do Técnico & Histórico**
- [ ] **Módulo 5: Inteligência Analítica (Métricas e SLA)**

---

## ⚙️ Como Rodar o Projeto Localmente

### Pré-requisitos
* Python 3.10 ou superior instalado.

### Passo a Passo

1. **Clone o repositório:**
   ```bash
   git clone [https://github.com/seu-usuario/ticket-hub.git](https://github.com/seu-usuario/ticket-hub.git)
   cd ticket-hub