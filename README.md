# Rota Vital - Mensageria

Atividade individual 2 - Infraestrutura de Software. ElasticMQ local, compatível com SQS.

## Execução

```sh
docker compose up -d
python -m pip install -r requirements.txt
python fila.py
python consumidor.py
```
Em outro terminal execute `python produtor.py`. Aguarde a reentrega. Pare os consumidores, reinicie o Docker Compose e recrie a fila; abra dois consumidores antes de executar o produtor novamente.

## Perguntas

1. A exclusão após processamento confirma o sucesso. Se apagar antes e ocorrer uma falha, o pedido pode ser perdido.
2. Os consumidores competem pelas mensagens; a divisão não precisa ser igual. Filas Standard não garantem ordem estrita. A distribuição e a ordem observadas devem ser verificadas nos logs da execução.
3. A entrega pelo menos uma vez exige tolerância a duplicatas. Usaria o requisicaoId como chave única persistente, com operação atômica para impedir emissão duplicada.
4. Durante 15 segundos a mensagem recebida fica invisível. Sem exclusão, volta a ficar disponível. Uma DLQ isola mensagens que excedem o limite de tentativas.
5. Na chamada síncrona o hospital espera a emissão; na assíncrona publica e pode continuar. Ganha desacoplamento e tolerância a picos, mas perde resposta imediata e precisa acompanhar o estado e tratar duplicatas.

## Evidências

O workflow de integração executa os cenários e disponibiliza logs como artefato. Resultados ainda precisam ser confirmados na aba Actions; não são simulados.

## Uso de IA

Utilizei o ChatGPT e o GitHub Copilot como ferramentas de apoio ao desenvolvimento, à documentação e à compreensão dos conceitos de mensageria. A revisão do código e a validação dos resultados dos testes são de minha responsabilidade. Os testes de integração foram configurados para verificar o funcionamento da fila, dos consumidores e da reentrega das mensagens.

## Referências

- https://github.com/softwaremill/elasticmq
- https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/standard-queues.html
