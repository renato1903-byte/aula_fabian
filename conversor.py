# conversor.py - versão final (junta as 5 versões da atividade)
#
# v1: Fahrenheit -> Celsius       C = ((F - 32) * 5) / 9
# v2: Celsius -> Fahrenheit       F = (C * 9) / 5 + 32
# v3: Celsius -> Kelvin           K = C + 273.15
#     Kelvin -> Celsius           C = K - 273.15
# v4: menu para escolher a conversão
# v5: melhor apresentação e usabilidade (loop, validação, formatação)
# v6: Fahrenheit -> Kelvin        K = (F - 32) * 5/9 + 273.15
#     Kelvin -> Fahrenheit        F = (K - 273.15) * 9/5 + 32
# v7: Celsius -> Rømer            Rø = (C * 21 / 40) + 7,5
#     Rømer -> Celsius            C = (Rø - 7,5) * 40 / 21


# ---------- Funções de conversão ----------
def fahrenheit_para_celsius(f):
    return ((f - 32) * 5) / 9


def celsius_para_fahrenheit(c):
    return (c * 9) / 5 + 32


def celsius_para_kelvin(c):
    return c + 273.15


def kelvin_para_celsius(k):
    return k - 273.15


def fahrenheit_para_kelvin(f):
    return (f - 32) * 5 / 9 + 273.15


def kelvin_para_fahrenheit(k):
    return (k - 273.15) * 9 / 5 + 32


def celsius_para_romer(c):
    return (c * 21 / 40) + 7.5


def romer_para_celsius(r):
    return (r - 7.5) * 40 / 21


# ---------- Entrada de dados ----------
def ler_temperatura(unidade):
    while True:
        texto = input(f"Digite a temperatura em {unidade}: ").replace(",", ".")
        try:
            return float(texto)
        except ValueError:
            print("  ⚠ Valor inválido. Digite um número (ex.: 25 ou 36.5).")


def mostrar_menu():
    print()
    print("=" * 40)
    print("      CONVERSOR DE TEMPERATURA")
    print("=" * 40)
    print(" 1 - Fahrenheit para Celsius")
    print(" 2 - Celsius para Fahrenheit")
    print(" 3 - Celsius para Kelvin")
    print(" 4 - Kelvin para Celsius")
    print(" 5 - Fahrenheit para Kelvin")
    print(" 6 - Kelvin para Fahrenheit")
    print(" 7 - Celsius para Rømer")
    print(" 8 - Rømer para Celsius")
    print(" 0 - Sair")
    print("-" * 40)


# ---------- Programa principal ----------
def main():
    while True:
        mostrar_menu()
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "0":
            print("\nEncerrando o programa. Até logo!")
            break

        elif opcao == "1":
            f = ler_temperatura("Fahrenheit")
            print(f"\n  Resultado: {f:.2f} °F = {fahrenheit_para_celsius(f):.2f} °C")

        elif opcao == "2":
            c = ler_temperatura("Celsius")
            print(f"\n  Resultado: {c:.2f} °C = {celsius_para_fahrenheit(c):.2f} °F")

        elif opcao == "3":
            c = ler_temperatura("Celsius")
            print(f"\n  Resultado: {c:.2f} °C = {celsius_para_kelvin(c):.2f} K")

        elif opcao == "4":
            k = ler_temperatura("Kelvin")
            if k < 0:
                print("  ⚠ Kelvin não pode ser negativo (zero absoluto = 0 K).")
            else:
                print(f"\n  Resultado: {k:.2f} K = {kelvin_para_celsius(k):.2f} °C")

        elif opcao == "5":
            f = ler_temperatura("Fahrenheit")
            print(f"\n  Resultado: {f:.2f} °F = {fahrenheit_para_kelvin(f):.2f} K")

        elif opcao == "6":
            k = ler_temperatura("Kelvin")
            if k < 0:
                print("  ⚠ Kelvin não pode ser negativo (zero absoluto = 0 K).")
            else:
                print(f"\n  Resultado: {k:.2f} K = {kelvin_para_fahrenheit(k):.2f} °F")

        elif opcao == "7":
            c = ler_temperatura("Celsius")
            print(f"\n  Resultado: {c:.2f} °C = {celsius_para_romer(c):.2f} °Rø")

        elif opcao == "8":
            r = ler_temperatura("Rømer")
            print(f"\n  Resultado: {r:.2f} °Rø = {romer_para_celsius(r):.2f} °C")

        else:
            print("\n  ⚠ Opção inválida! Escolha de 0 a 8.")


if __name__ == "__main__":
    main()