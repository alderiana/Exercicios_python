def exibir_multiplos(x):
    if x == 0:
        print("Não é possível calcular múltiplos de zero.")
        return

    print(f"Múltiplos de {x} entre 1 e 100:")
    for numero in range(1, 101):
        # Verifica se o resto da divisão por x é zero
        if numero % x == 0:
            print(numero)

# Código principal
valor = int(input("Digite um número inteiro (x): "))
exibir_multiplos(valor)
