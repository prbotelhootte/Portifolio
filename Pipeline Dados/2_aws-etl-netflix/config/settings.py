# Nome base do arquivo de dados (sem extensão)
DATA_FILE_NAME = 'netflix_movies_&_tvshows_data'

# Caminho do arquivo CSV de entrada
CSV_FILE = f'data/netflix_movies_&_tvshows_data.csv'

# Diretório onde os arquivos de saída (JSON/Parquet) serão salvos
OUTPUT_DIR = 'output_file'

# Nome do bucket S3 de destino
BUCKET_NAME = 'etl-parquet-athena'

# Caminho/chave do arquivo Parquet dentro do bucket S3
S3_KEY = f'{DATA_FILE_NAME}.parquet'