# conversor.py - versão 2
print("=== CONVERSOR DE TEMPERATURA ===")
print("1 - Fahrenheit para Celsius")
print("2 - Celsius para Fahrenheit")

opcao = input("Escolha a conversão (1 ou 2): ")

if opcao == "1":
    f = float(input("Digite a temperatura em Fahrenheit: "))
    c = (f - 32) * 5 / 9
    print(f"{f:.1f} °F = {c:.1f} °C")
elif opcao == "2":
    c = float(input("Digite a temperatura em Celsius: "))
    f = (c * 9) / 5 + 32
    print(f"{c:.1f} °C = {f:.1f} °F")
else:
    print("Opção inválida!")