# LAB 02 - Packet Sniffing

## Objetivo

Analisar o trafego TCP do laboratorio e identificar os dados
transmitidos sem criptografia.

## Ferramenta

tcpdump no macOS.

## Captura

sudo tcpdump -i lo0 -nn -A -s 0 'tcp port 8085'

## Resultado observado

- Estabelecimento da conexao TCP.
- Identificacao das portas de origem e destino.
- Visualizacao de dados ficticios em texto claro.
- Encerramento ordenado da conexao.

## Conclusao

O TCP oferece mecanismos de entrega confiavel, mas nao garante
confidencialidade ou integridade criptografica.

Experimento realizado em ambiente local, controlado e autorizado.
