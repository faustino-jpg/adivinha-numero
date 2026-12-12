# Jogo de Adivinhar o Número

Jogo de terminal feito em Python, com dois modos: tu adivinhas o número do computador, ou o computador adivinha o teu.

## Funcionalidades
- Três níveis de dificuldade (1 a 50, 1 a 100 e 1 a 500)
- Limite de tentativas por nível
- Dicas de "mais alto" e "mais baixo"
- Recorde de cada nível guardado num ficheiro
- Modo inverso: o computador adivinha o teu número com pesquisa binária
- Proteção contra entradas inválidas
- Opcão de jogar outra vez

## Como usar
1. Instala o Python 3
2. Descarrega este repositório
3. No terminal, dentro da pasta, corre:

    python main.py

4. Escolhe o modo:
    - **1**: tu adivinhas o número que o computador escolheu
    - **2**: pensas num número entre 1 e 100 e o computador tenta adivinhar. Responde `c` (certo), `a` (mais alto) ou `b` (mais baixo)

## Como funciona o modo inverso
O computador usa pesquisa binária: em cada tentativa escolhe o meio do intervalo que resta, e cada resposta corta o intervalo ao meio. Por isso, nunca precisa de mais de 7 tentativas para um número entre 1 e 100.

## O que aprendi
Ciclos, condições, funções, o módulo random, ficheiros JSON, tratamento de erros com try/except e pesquisa binária.