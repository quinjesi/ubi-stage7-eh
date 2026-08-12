import boto3
def handler(event, context):
    s3 = boto3.client('s3')
    obj = s3.get_object(Bucket='netforge-ubi0300-0300c', Key='synthetic/crown-jewel.txt')
    content = obj['Body'].read().decode('utf-8')
    return {'statusCode': 200, 'body': content}
