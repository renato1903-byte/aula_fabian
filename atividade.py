from collections import deque

fila = deque()

while True:
    print("\n1 - Chegada | 2 - Atender | 3 - Ver fila | 0 - Sair")
    op = input("Escolha: ")

    if op == "1":
        nome = input("Nome do cliente: ")
        fila.append(nome)
        print(f"{nome} entrou na fila.")
    elif op == "2":
        if fila:
            print(f"Atendendo: {fila.popleft()}")
        else:
            print("Fila vazia.")
    elif op == "3":
        print("Fila:", list(fila) if fila else "vazia")
    elif op == "0":
        break
    else:
        print("Opção inválida.")