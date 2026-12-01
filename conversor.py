print("1-F→C  2-C→F  3-C→K  4-K→C")
op = input("Opção: ")
v = float(input("Valor: "))

if op == "1":
    print((v - 32) * 5 / 9)
elif op == "2":
    print(v * 9 / 5 + 32)
elif op == "3":
    print(v + 273.15)
elif op == "4":
    print(v - 273.15)
else:
    print("Opção inválida!")