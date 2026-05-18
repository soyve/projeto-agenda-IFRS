# Gerenciador de Tarefas

Aplicação web para organizar tarefas do dia a dia, com suporte a categorias, prioridades e datas/horários de vencimento. Desenvolvida com Python e Flask, com frontend em HTML, CSS e JavaScript.

---

## Funcionalidades

- Criar, visualizar e deletar tarefas
- Marcar tarefas como concluídas
- Definir **prioridade** (alta, média ou baixa)
- Associar tarefas a **categorias** personalizadas (ex: Escola, Trabalho, Rotinas)
- Definir **data e hora de vencimento**
- Filtrar tarefas por **status** (todas, pendentes, concluídas)
- Filtrar tarefas por **categoria**
- Gerenciar categorias: atalhos rápidos ou nome personalizado, e excluir

---

## Tecnologias Utilizadas

| Camada     | Tecnologia                                                       | Descrição                                       |
|------------|------------------------------------------------------------------|-------------------------------------------------|
| Back-end   | [Python 3](https://python.org)                                   | Linguagem principal                             |
| Back-end   | [Flask](https://flask.palletsprojects.com)                       | Framework web para criar a API REST             |
| Back-end   | [Flask-SQLAlchemy](https://flask-sqlalchemy.palletsprojects.com) | ORM para manipular o banco de dados com Python  |
| Banco      | [SQLite](https://sqlite.org)                                     | Banco de dados relacional local (arquivo `.db`) |
| Front-end  | HTML5 + CSS3                                                     | Estrutura e estilo da interface                 |
| Front-end  | JavaScript (Fetch API)                                           | Comunicação com a API REST sem recarregar       |

---

## Estrutura do Projeto

```
meu-todo-app/
├── app.py              # Inicialização do Flask e configurações
├── models.py           # Modelos do banco de dados (Tarefa e Categoria)
├── routes/
│   ├── tarefas.py      # Rotas da API REST para tarefas
│   └── categorias.py   # Rotas da API REST para categorias
├── static/
│   └── index.html      # Interface do usuário (HTML + CSS + JavaScript)
├── instance/
│   └── tarefas.db      # Banco de dados SQLite (gerado automaticamente)
└── README.md
```

---

## Como Instalar e Executar

### Pré-requisitos

- Python 3.8 ou superior instalado
- pip (gerenciador de pacotes do Python)

### Passo a passo

**1. Acesse a pasta do projeto:**

```bash
cd meu-todo-app
```

**2. Crie e ative um ambiente virtual:**

```bash
# Windows
python -m venv .venv
.venv\Scripts\activate

# Linux/macOS
python -m venv .venv
source .venv/bin/activate
```

**3. Instale as dependências:**

```bash
pip install flask flask-sqlalchemy
```

**4. Execute a aplicação:**

```bash
python app.py
```

**5. Acesse no navegador:**

```
http://127.0.0.1:5000
```

> O banco de dados `tarefas.db` é criado automaticamente na primeira execução dentro da pasta `instance/`.

---

## Como Usar

### Categorias (barra lateral esquerda)

- Clique nos **atalhos rápidos** (Escola, Trabalho, Rotinas, Pessoal) para criar categorias pré-definidas.
- Digite um nome no campo e clique em **+** para criar uma categoria personalizada.
- Clique em **Remover** ao lado de uma categoria para excluí-la.

### Criando uma Tarefa

Preencha o formulário "Nova Tarefa" e clique em **Criar Tarefa**:

| Campo         | Obrigatório | Descrição                                      |
|---------------|-------------|------------------------------------------------|
| Titulo        | Sim         | Nome da tarefa                                 |
| Descricao     | Não         | Detalhes ou observações                        |
| Prioridade    | Sim         | Alta, Media ou Baixa (padrão: Media)           |
| Categoria     | Não         | Vincula a tarefa a uma categoria existente     |
| Data e hora   | Não         | Data e horário de vencimento da tarefa         |

### Gerenciando Tarefas

- **Concluir** — marca a tarefa como concluída
- **Excluir** — remove a tarefa da lista

### Filtrando Tarefas

Use os botões acima da lista:

- **Todas / Pendentes / Concluidas** — filtra por status
- **Menu de categoria** — filtra por categoria (atualiza automaticamente)

---

## Como Funciona (Fluxo da Aplicação)

```
Usuário preenche o formulário no navegador
        ↓
JavaScript envia requisição para a API Flask (fetch)
        ↓
Flask recebe, processa com Python e salva no SQLite
        ↓
API retorna JSON com os dados atualizados
        ↓
JavaScript atualiza a lista na tela sem recarregar
```

---

## API REST

| Método | Endpoint               | Descrição                     |
|--------|------------------------|-------------------------------|
| GET    | `/api/tarefas/`        | Lista todas as tarefas        |
| GET    | `/api/tarefas/<id>`    | Busca uma tarefa por ID       |
| POST   | `/api/tarefas/`        | Cria uma nova tarefa          |
| PUT    | `/api/tarefas/<id>`    | Atualiza uma tarefa           |
| DELETE | `/api/tarefas/<id>`    | Deleta uma tarefa             |
| GET    | `/api/categorias/`     | Lista todas as categorias     |
| POST   | `/api/categorias/`     | Cria uma nova categoria       |
| DELETE | `/api/categorias/<id>` | Deleta uma categoria          |

**Filtros disponíveis:**
```
GET /api/tarefas/?status=pendente
GET /api/tarefas/?prioridade=alta
GET /api/tarefas/?categoria_id=1
```

**Exemplo de corpo para POST:**
```json
{
  "titulo": "Estudar para a prova",
  "descricao": "Capitulos 3 e 4",
  "prioridade": "alta",
  "status": "pendente",
  "categoria_id": 1,
  "data_vencimento": "2026-05-20T14:00"
}
```

---

## Autor

Desenvolvido como projeto prático para estudo de desenvolvimento web com Python e Flask.
