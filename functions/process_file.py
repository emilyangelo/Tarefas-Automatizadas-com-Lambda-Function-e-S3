import boto3

def lambda_handler(event, context):
    s3 = boto3.client('s3')
    bucket = event['Records'][0]['s3']['bucket']['name']
    key = event['Records'][0]['s3']['object']['key']
    
    print(f"Arquivo {key} enviado para o bucket {bucket}")
    
    # Exemplo simples: ler conteúdo do objeto (texto)
    obj = s3.get_object(Bucket=bucket, Key=key)
    data = obj['Body'].read().decode('utf-8')
    print(f"Conteúdo do arquivo: {data}")
    
    return {"status": "sucesso"}
