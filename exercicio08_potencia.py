def calcular_potencia(base, expoente):
    if expoente == 0:
        return 1
    
    resultado = 1
    for _ in range(expoente):
        resultado *= base
        
    return resultado

# Código principal (fora de função)
x = int(input("Digite o valor da base (x): "))
y = int(input("Digite o valor do expoente (y): "))

if y < 0:
    print("Por favor, digite um expoente inteiro maior ou igual a zero.")
else:
    potencia = calcular_potencia(x, y)
    print(f"O resultado de {x} elevado a {y} é: {potencia}")
