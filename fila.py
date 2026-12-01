import boto3

sqs = boto3.client('sqs', endpoint_url='http://localhost:9324', region_name='us-east-1', aws_access_key_id='x', aws_secret_access_key='x')
if __name__ == '__main__':
    print(sqs.create_queue(QueueName='guias', Attributes={'VisibilityTimeout': '15'})['QueueUrl'])
