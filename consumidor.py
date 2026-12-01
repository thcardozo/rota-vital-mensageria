import json
import os
import time
from datetime import datetime
from fila import sqs

url = sqs.get_queue_url(QueueName='guias')['QueueUrl']
print(f'Consumidor PID={os.getpid()}', flush=True)
while True:
    resp = sqs.receive_message(QueueUrl=url, MaxNumberOfMessages=1, WaitTimeSeconds=5, MessageSystemAttributeNames=['ApproximateReceiveCount'])
    for m in resp.get('Messages', []):
        try:
            pedido = json.loads(m['Body'])
            if 'requisicaoId' not in pedido:
                raise ValueError('mensagem sem requisicaoId')
            time.sleep(0.3)
            print(f'{datetime.now().isoformat()} PID={os.getpid()} guia G-{pedido["requisicaoId"]}', flush=True)
            sqs.delete_message(QueueUrl=url, ReceiptHandle=m['ReceiptHandle'])
            print('ACK confirmado', flush=True)
        except Exception as e:
            print(f'{datetime.now().isoformat()} falhou; volta para a fila: {e}; {m.get("Attributes")}', flush=True)
