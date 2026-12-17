import pandas as pd
import os
import boto3 
import pyarrow as pa
import pyarrow.parquet as pq
from config.settings import DATA_FILE_NAME

# Função principal de ETL:
# - Lê um arquivo CSV
# - Salva os dados em JSON e Parquet no diretório de saída
# - Faz upload do arquivo Parquet para um bucket S3
def process_csv(csv_file:str, output_dir:str, bucket_name:str, s3_key:str) -> None:
    os.makedirs(output_dir, exist_ok=True) # Garante que o diretório de saída existe
    
    profile_name = os.getenv('PROFILE_NAME', 'default') # Lê o perfil AWS do .env ou usa 'default'
    session = boto3.Session(profile_name=profile_name) 
    s3 = session.client('s3')
    
    df = pd.read_csv(csv_file)     # Lê o arquivo CSV em um DataFrame
    
    # Salva o DataFrame em formato JSON
    json_file = os.path.join(output_dir, f'{DATA_FILE_NAME}.json')
    df.to_json(json_file, orient='records', lines=False) 
    
    # Converte e salva o DataFrame em formato Parquet
    parquet_file = os.path.join(output_dir, f'{DATA_FILE_NAME}.parquet')
    table = pa.Table.from_pandas(df)
    pq.write_table(table, parquet_file)
    
    # Faz upload do arquivo Parquet para o bucket S3
    s3.upload_file(parquet_file, bucket_name, s3_key)