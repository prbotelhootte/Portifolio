from csv_to_parquet import process_csv
from config.settings import CSV_FILE, OUTPUT_DIR, BUCKET_NAME, S3_KEY

# Script principal para executar o pipeline ETL:
# - Lê as configurações dos arquivos de settings
# - Chama a função de processamento ETL (process_csv)
# - Exibe mensagem de sucesso ao final
def main():
    csv_file = CSV_FILE
    output_dir = OUTPUT_DIR
    bucket_name = BUCKET_NAME
    s3_key = S3_KEY
    
    # Executa o processo ETL: leitura, transformação e upload
    process_csv(csv_file=csv_file, output_dir=output_dir, bucket_name=bucket_name, s3_key=s3_key)
    print('Função rodou com sucesso!')
    
main()

if __name__ == "__main__":
    main()