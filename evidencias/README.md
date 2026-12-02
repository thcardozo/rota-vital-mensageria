# Evidências

Capturas do painel que acompanhou os processos durante a execução no ambiente Linux. O painel agrupa os ACKs e mostra os horários originais de Brasília (UTC−3). Os arquivos de texto contêm as saídas completas dos consumidores.

| Arquivo | O que mostra |
| --- | --- |
| [fila-no-ar.png](fila-no-ar.png) | Endpoint do ElasticMQ, URL da fila e atributo `VisibilityTimeout`. |
| [um-consumidor.png](um-consumidor.png) e [cenario-1.txt](cenario-1.txt) | Publicação de 21 mensagens, 20 guias confirmadas e reentrega da inválida. |
| [dois-consumidores.png](dois-consumidores.png) e [cenario-2.txt](cenario-2.txt) | Dois PIDs, divisão dos ACKs, guias emitidas por cada processo e novas tentativas da inválida. |
| [rota-vital-mensageria.mp4](rota-vital-mensageria.mp4) | Captura de tela da execução com narração sintética em português. |

O [teste de integração com Docker Compose](https://github.com/thcardozo/rota-vital-mensageria/actions/runs/46748469485/attempts/2) é uma execução independente. Os PIDs e horários do Actions são próprios daquele ambiente.
