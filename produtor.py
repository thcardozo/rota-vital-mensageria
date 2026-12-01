import json
from fila import sqs

url = sqs.get_queue_url(QueueName='guias')['QueueUrl']
for i in range(1, 21):
    sqs.send_message(QueueUrl=url, MessageBody=json.dumps({'requisicaoId': f'R-{i:03d}', 'hospital': 'H-Recife'}))
sqs.send_message(QueueUrl=url, MessageBody=json.dumps({'hospital': 'H-Recife'}))
print('21 mensagens enviadas', flush=True)
