# lista_de_ocupacao: False = livre, True = ocupado
assentos = [False] * 10


def reservar_assentos():
  try:
    numero = int(input("Digite o número do assento para reservar (1 a 10): "))
    if 1 <= numero <= 10:
      if assentos[numero - 1] == False:
        assentos[numero - 1] = True
        print(f"Assento {numero} reservado com sucesso.")
      else:
        print(f"O assento {numero} já está ocupado.")
    else:
      print("Número de assento inválido.")
  except ValueError:
    print("Entrada inválida! Por favor, digite apenas números de 1 a 10.")


def liberar_assentos():
  try:
    numero = int(input("Digite o número do assento para liberar (1 a 10): "))
    if 1 <= numero <= 10:
      if assentos[numero - 1] == True:
        assentos[numero - 1] = False
        print(f"Assento {numero} liberado com sucesso.")
      else:
        print(f"O assento {numero} já está livre.")
    else:
      print("Número de assento inválido.")
  except ValueError:
    print("Entrada inválida! Por favor, digite apenas números de 1 a 10.")


def mostrar_mapa():
  print("\nMapa de ocupação dos assentos.")
  for i in range(10):
    if assentos[i] == True:
      status = "Ocupado"
    else:
      status = "Livre"
    print(f"Assento {i+1}: {status}")
  print()


def main():
  """Função principal que gerencia o menu interativo."""
  while True:
    print("\n=== GERENCIADOR DE ASSENTO ===")
    print("1. Reservar um assento")
    print("2. Liberar um assento")
    print("3. Mostrar mapa de ocupação")
    print("4. Sair")
    opcao = input("Escolha uma opção (1-4): ").strip()

    if opcao == "1":
      reservar_assentos()
    elif opcao == "2":
      liberar_assentos()
    elif opcao == "3":
      mostrar_mapa()
    elif opcao == "4":
      print("\nSaindo do programa... Até mais!")
      break
    else:
      print("\nOpção inválida. Tente novamente.")


if __name__ == "__main__":
  main()
