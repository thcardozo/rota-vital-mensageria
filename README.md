# Rota Vital - Mensageria

Atividade individual 2 de Infraestrutura de Software, ADS, CESAR School. **Caminho A**, com ElasticMQ e a API compatível com Amazon SQS.

## Execução

Na pasta do repositório, com Docker em execução e Python 3.12 instalado:

```sh
docker compose up -d
docker compose ps
python -m pip install -r requirements.txt
python fila.py
```

O script `fila.py` usa o boto3 para criar a fila `guias` com `VisibilityTimeout=15` e imprimir a URL. No primeiro cenário, execute `python -u consumidor.py` em um terminal e `python produtor.py` em outro. Aguarde a mensagem inválida voltar. Pare o consumidor com Ctrl+C e execute `docker compose down`.

No segundo cenário, execute `docker compose up -d` e `python fila.py` novamente. Abra dois terminais com `python -u consumidor.py` antes de executar `python produtor.py` uma vez. Ao terminar, pare os consumidores e execute `docker compose down`.

## Resultados observados

A gravação mostra a execução em Linux com ElasticMQ 1.6.14 iniciado via JAR e Python 3.12.16. O [GitHub Actions](https://github.com/thcardozo/rota-vital-mensageria/actions/runs/46748469485/attempts/2) também executou os dois cenários com Docker Compose.

| Cenário | Mensagens enviadas | Guias e ACKs | Recebimentos da inválida | Primeira reentrega |
| --- | ---: | --- | --- | ---: |
| [Um consumidor](evidencias/cenario-1.txt) | 21 | 20 no PID 117 | 1, 2 | 15,020 s |
| [Dois consumidores](evidencias/cenario-2.txt) | 21 | 10 no PID 179 e 10 no PID 180 | 1, 2, 3 | 15,016 s |

Cada cenário confirmou as 20 requisições válidas, de R-001 a R-020, com 20 identificadores distintos. Com um consumidor, as guias saíram de R-001 a R-020 em sequência. A mensagem sem `requisicaoId` gerou erro e voltou à fila sem ACK.

## Perguntas

1. **Por que apagar só depois de processar?** A exclusão após gerar a guia confirma que aquela mensagem foi processada. Se o consumidor apagasse antes e falhasse em seguida, o pedido poderia se perder sem gerar a guia.
2. **Como os dois consumidores dividiram as mensagens e o que aconteceu com a ordem?** O PID 179 confirmou 10 guias e o PID 180 confirmou 10. A ordem global de geração das guias foi diferente da ordem de publicação. Pelos horários dos logs, a guia de R-012 foi gerada antes da de R-011. Segundo a AWS, a fila Standard tenta preservar a ordem de envio, mas pode entregar mensagens fora de ordem.
3. **Como lidar com uma entrega duplicada?** O consumidor precisa ser idempotente. Eu usaria `requisicaoId` como chave única persistente e gravaria a guia com uma operação atômica. Se o pedido já tivesse uma guia, o consumidor confirmaria a mensagem sem emitir outra.
4. **O que o visibility timeout e a DLQ fazem?** Depois de recebida, a mensagem fica temporariamente invisível. No teste com dois consumidores, a inválida ficou sem ACK e foi recebida de novo após 15,016 s, com `ApproximateReceiveCount` passando de 1 para 2. Uma DLQ separa mensagens que excedem o limite de tentativas e permite investigar a falha.
5. **Qual é a diferença entre a chamada síncrona e a assíncrona no Rota Vital?** Na chamada síncrona, o hospital espera a emissão da guia. Com a fila, ele envia o pedido e pode continuar enquanto o consumidor processa. Isso desacopla os serviços e ajuda a absorver picos, mas a guia chega depois e o sistema precisa acompanhar o estado do pedido e lidar com duplicatas.

## Evidências e vídeo

- [Fila no ar e timeout de 15 s](evidencias/fila-no-ar.png)
- [Captura com um consumidor](evidencias/um-consumidor.png)
- [Captura com dois consumidores e reentrega](evidencias/dois-consumidores.png)
- [Demonstração em vídeo (MP4)](evidencias/rota-vital-mensageria.mp4)
- [Logs e detalhes das evidências](evidencias/README.md)

## Uso de IA

Usei o ChatGPT e o GitHub Copilot como apoio no desenvolvimento, na compreensão dos conceitos e na documentação. O ChatGPT também apoiou a execução dos cenários e a produção do vídeo com narração sintética em português. A validação usou uma instância real do ElasticMQ, os logs dos processos e o teste de integração no GitHub Actions. Conferi a contagem de ACKs, os 20 identificadores distintos por cenário e os horários das reentregas nos logs publicados.

## Referências

- [ElasticMQ](https://github.com/softwaremill/elasticmq)
- [Amazon SQS: filas padrão](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/standard-queues.html)
- [Amazon SQS: visibility timeout](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-visibility-timeout.html)
