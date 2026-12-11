import random
import json
import os

FICHEIRO = "recordes.json"

def carregar_recordes():
    if os.path.exists(FICHEIRO):
        with open(FICHEIRO, "r", encoding="utf-8") as f:
            return json.load(f)
    return {}

def guardar_recordes(recordes):
    with open(FICHEIRO, "w", encoding="utf-8") as f:
        json.dump(recordes, f, ensure_ascii=False, indent=2)

def jogar(recordes):
    print("Escolhe o nível de dificuldade:")
    print("1. Fácil (1 a 50)")
    print("2. Médio (1 a 100)")
    print("3. Difícil (1 a 500)")
    nivel = input("Nível: ")

    if nivel == "1":
        maximo = 50
        limite = 7
        nome = "facil"
    elif nivel == "3":
        maximo = 500
        limite = 12
        nome = "dificil"
    else:
        maximo = 100
        limite = 10
        nome = "medio"

    numero_secreto = random.randint(1, maximo)
    tentativas = 0

    print(f"Adivinha o número entre 1 e {maximo}! Tens {limite} tentativas.")

    while tentativas < limite:
        try:
            palpite = int(input("O teu palpite: "))
        except ValueError:
            print("Tens de escrever um número.")
            continue

        tentativas += 1

        if palpite < numero_secreto:
            print("Mais alto! Restam", limite - tentativas, "tentativas.")
        elif palpite > numero_secreto:
            print("Mais baixo! Restam", limite - tentativas, "tentativas.")
        else:
            print(f"Acertaste em {tentativas} tentativas!")
            melhor = recordes.get(nome)
            if melhor is None or tentativas < melhor:
                recordes[nome] = tentativas
                print("Novo recorde!")
            else:
                print(f"O teu recorde no nivel {nome} é {melhor}.")
            return

    print(f"Perdeste! O número secreto era {numero_secreto}.")

def computador_adivinha(recordes):
    print("Pensa num número entre 1 e 100, e eu vou tentar adivinhar.")
    baixo = 1
    alto = 100
    tentativas = 0

    while baixo <= alto:
        palpite = (baixo + alto) // 2
        resposta = input(f"É o {palpite}? (c = certo, a = mais alto, b = mais baixo): ").strip().lower()

        if resposta not in("c", "a", "b"):
            print("Resposta inválida. Por favor, responde com 'c', 'a' ou 'b'.")
            continue

        tentativas += 1

        if resposta == "c":
            print(f"Acertei em {tentativas} tentativas!")
            melhor = recordes.get("computador")
            if melhor is None or tentativas < melhor:
                recordes["computador"] = tentativas
                print("Novo recorde do computador!")
            else:
                print(f"O recorde do computador é {melhor}.")
            return
        elif resposta == "a":
            baixo = palpite + 1
        else:
            alto = palpite - 1

    print("Algo não bate certo... mudaste de número?")

recordes = carregar_recordes()

while True:
    print("\n1. Tu adivinhas o número")
    print("2. O computador adivinha o teu número")
    modo = input("Modo: ")

    if modo == "1":
        jogar(recordes)
    elif modo == "2":
        computador_adivinha(recordes)
    else:
        jogar(recordes)

    guardar_recordes(recordes)
    outra = input("Jogar outra vez? (s/n): ").strip().lower()
    if outra != "s":
        print("Obrigado por jogares! Até à próxima.")
        break