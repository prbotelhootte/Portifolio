# 🌦️ Weather Data Pipeline

Pipeline ETL para ingestão, transformação e visualização de dados meteorológicos usando **Python**, **Apache Airflow**, **dbt**, **PostgreSQL** e **Superset**.

---

## 📖 Visão Geral

- **Extração:** Coleta dados da API WeatherStack com Python e insere no banco PostgreSQL.
- **Transformação:** dbt realiza modelagens em staging e marts no PostgreSQL.
- **Visualização:** Superset (opcional) conectado ao banco para dashboards interativos.
- **Orquestração:** Todo o fluxo é automatizado via Apache Airflow.

---

## 🗂️ Estrutura do Projeto

```
weather-data-project/
├── airflow/                # DAGs do Airflow
│   └── dags/
│       └── orchestrator.py
├── dbt/                    # Projeto dbt + perfil
│   ├── my_project/
│   └── profiles.yml
├── extract/                # Scripts de ingestão
│   ├── api_request.py
│   └── insert_records.py
├── postgres/               # Init script para Postgres
│   └── airflow_init.sql
├── .env                    # Variáveis de ambiente (não versionado)
├── Dockerfile              # Build customizado do Airflow
├── docker-compose.yml      # Orquestração dos containers
└── README.md
```

---

## ⚙️ Como Executar

### 1. Pré-requisitos

- Docker e Docker Compose
- Python 3.11+ (opcional, para testes locais)
- Chave da API WeatherStack

### 2. Clone o Repositório

```bash
git clone https://github.com/vbluuiza/weather-data-pipeline
cd weather-data-project
```

### 3. Configure o Arquivo `.env`

Crie um arquivo `.env` na raiz do projeto com o seguinte conteúdo (ajuste conforme necessário):

```env
# KEY da API WeatherStack
API_KEY=<sua_chave_api>

# Variáveis do Airflow
AIRFLOW_USER=<seu_usuario>
AIRFLOW_PASSWORD=<sua_senha>
AIRFLOW_FIRSTNAME=<seu_nome>
AIRFLOW_LASTNAME=<seu_sobrenome>
AIRFLOW_EMAIL=<seu_email>

# Variável de conexão ao banco (Airflow -> Postgres container)
AIRFLOW_DB_CONN=postgresql+psycopg2://<USUARIO>:<SENHA>@<HOST>:5432/<NOME_DO_BANCO>

# Variáveis do Postgres
POSTGRES_USER=<seu_usuario_db>
POSTGRES_PASSWORD=<seu_senha_db>
POSTGRES_DB=<seu_nome_db>

```

### 4. Suba os Containers

```bash
docker-compose up --build
```

- Acesse o Airflow: [http://localhost:8000](http://localhost:8000)
- Usuário e senha definidos no `.env`

### 5. Ative a DAG no Airflow

- Interface Airflow ➜ Ative a DAG `weather-api-orchestrator`
- Dispare manualmente ou aguarde a execução agendada

---

## 🧩 Principais Componentes

- **`airflow/dags/orchestrator.py`**: DAG principal que orquestra o pipeline.
- **`extract/api_request.py`**: Consulta a API da WeatherStack.
- **`extract/insert_records.py`**: Insere os dados no PostgreSQL.
- **`dbt/my_project/`**: Modelos e transformações com dbt.
- **`dbt/profiles.yml`**: Conexão do dbt com o banco.
- **`postgres/airflow_init.sql`**: Script para criação inicial do banco.

---

## 📝 Observações

- Os diretórios de logs e dados não são versionados (`.gitignore`).
- A DAG usa um `PythonOperator` para ingestão e um `DockerOperator` para rodar o dbt.
- O dbt roda em container com volumes montados para o projeto e o `profiles.yml`.
- Superset é opcional, mas pode ser facilmente integrado para visualização dos dados.
- Para rodar dbt localmente, garanta que o profile esteja em `~/.dbt/profiles.yml` ou use a variável de ambiente `DBT_PROFILES_DIR`.

---

## 📌 Referência

Este projeto foi inspirado em um conteúdo do canal [**Calvin Yoon**](https://www.youtube.com/watch?v=vMgFadPxOLk), adaptado e expandido para fins de aprendizado.
