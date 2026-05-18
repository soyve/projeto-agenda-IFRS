# Gerenciador de Tarefas

Aplicação web para organizar tarefas do dia a dia com categorias, prioridades e datas de vencimento.

Acesse o projeto online: **[https://gerenciador-de-tarefas.onrender.com](https://gerenciador-de-tarefas.onrender.com)**

> O projeto está hospedado gratuitamente no Render. Na primeira vez que abrir pode demorar alguns segundos para carregar.

---

## Para que serve

É uma agenda digital onde você pode:

- Criar tarefas com título, descrição, prioridade e data/hora de vencimento
- Organizar as tarefas em categorias como **Escola**, **Trabalho**, **Rotinas** ou criar as suas próprias
- Marcar tarefas como **concluídas** quando terminar
- **Filtrar** a lista por status (pendentes ou concluídas) e por categoria
- Excluir tarefas que não precisa mais

---

## Como funciona

O projeto é dividido em duas partes que trabalham juntas:

**Back-end (servidor)**
O servidor é feito em Python com Flask. Ele recebe as ações do usuário (criar, concluir, excluir uma tarefa), processa tudo e salva no banco de dados. Também disponibiliza uma API que o front-end usa para buscar e enviar dados.

**Front-end (interface)**
A interface é uma página HTML com CSS para o visual e JavaScript para a interação. Quando o usuário clica em "Criar Tarefa", o JavaScript envia os dados para o servidor, recebe a resposta e atualiza a lista na tela sem precisar recarregar a página.

**Banco de dados**
As tarefas e categorias são salvas em um banco de dados SQLite, que é um arquivo local simples gerenciado automaticamente pelo SQLAlchemy.

O fluxo completo funciona assim:

```
Usuário preenche o formulário e clica em "Criar Tarefa"
        ↓
JavaScript envia os dados para a API do Flask
        ↓
Flask valida os dados e salva no banco SQLite
        ↓
API retorna a confirmação em JSON
        ↓
JavaScript atualiza a lista de tarefas na tela
```

---

## Ferramentas utilizadas

| Ferramenta | Para que foi usada |
|---|---|
| **Python 3** | Linguagem principal do projeto |
| **Flask** | Framework para criar o servidor web e a API |
| **Flask-SQLAlchemy** | Biblioteca para comunicar com o banco de dados usando Python |
| **SQLite** | Banco de dados onde as tarefas e categorias são salvas |
| **HTML5** | Estrutura da interface |
| **CSS3** | Estilo e visual da interface |
| **JavaScript** | Interações da página e chamadas à API (Fetch API) |
| **Gunicorn** | Servidor de produção usado para hospedar o app no Render |
| **Render** | Plataforma gratuita onde o projeto está publicado na internet |
| **Git / GitHub** | Controle de versão e armazenamento do código |

---

## Como rodar localmente

Caso queira rodar o projeto no seu computador:

**1. Clone o repositório**
```bash
git clone https://github.com/soyve/projeto-agenda-de-tarefas-IFRS.git
cd projeto-agenda-de-tarefas-IFRS/meu-todo-app
```

**2. Crie e ative o ambiente virtual**
```bash
python -m venv .venv

# Windows
.venv\Scripts\activate

# Linux/macOS
source .venv/bin/activate
```

**3. Instale as dependências**
```bash
pip install -r requirements.txt
```

**4. Rode o servidor**
```bash
python app.py
```

**5. Acesse no navegador**
```
http://127.0.0.1:5000
```

---

## Estrutura do projeto

```
meu-todo-app/
├── app.py              # Servidor Flask e rotas principais
├── models.py           # Estrutura do banco de dados (Tarefa e Categoria)
├── requirements.txt    # Dependências do projeto
├── routes/
│   ├── tarefas.py      # API de tarefas (criar, listar, atualizar, excluir)
│   └── categorias.py   # API de categorias (criar, listar, excluir)
└── static/
    └── index.html      # Interface completa (HTML + CSS + JavaScript)
```

---

Projeto desenvolvido como trabalho prático para a disciplina de desenvolvimento web.
