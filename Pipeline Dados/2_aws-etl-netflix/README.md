# ETL de Dados Netflix: CSV para Parquet com AWS S3, Glue e Athena

Este projeto implementa um pipeline ETL simples e eficiente para transformar dados de um arquivo CSV da Netflix em formatos otimizados (JSON e Parquet), armazenando o resultado em um bucket S3 na AWS. O objetivo é facilitar análises rápidas e escaláveis utilizando serviços como AWS Glue e Athena.

---
## 📚 Visão Geral

- **Extração:** Leitura de um arquivo CSV contendo dados de filmes e séries da Netflix.
- **Transformação:** Conversão dos dados para os formatos JSON e Parquet, otimizando para consultas analíticas.
- **Carga:** Upload automático do arquivo Parquet para um bucket S3, pronto para ser consultado via Athena ou processado pelo Glue.

## 🗂️ Estrutura do Projeto

```
etl_parquet_s3_glue_athena/
│
├── config/
│   └── settings.py         # Configurações globais do pipeline
├── data/
│   └── netflix_movies_&_tvshows_data.csv  # Fonte de dados (não versionada)
├── output_file/
│   ├── netflix_movies_&_tvshows_data.json    # Saída JSON
│   └── netflix_movies_&_tvshows_data.parquet # Saída Parquet
├── src/
│   ├── csv_to_parquet.py   # Função principal de ETL
│   └── script.py           # Script de execução do pipeline
├── .env                    # Variáveis de ambiente (perfil AWS)
├── .gitignore              # Arquivos e pastas ignorados pelo git
└── README.md               # Documentação do projeto
```
---
## 🧩 Como Funciona

1. **Configuração:**  
   Defina as variáveis de ambiente no arquivo `.env` (exemplo: `PROFILE_NAME=admin`) e ajuste os caminhos em `config/settings.py` conforme necessário.

2. **Execução:**  
   Execute o pipeline rodando o script principal:
   ```sh
   python src/script.py
   ```

3. **Resultado:**  
   - Os arquivos JSON e Parquet serão gerados em `output_file/`.
   - O arquivo Parquet será automaticamente enviado para o bucket S3 configurado.
