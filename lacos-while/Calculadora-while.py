
opcao = -1

print()
print("|**************************|")
print("|        Programa          |")
print("|       Calculadora        |")
print("|         Pytnon           |")
print("|**************************|")
print()

while opcao != 0:
    print()
    print("1 -> Somar")
    print("2 -> Subtrair")
    print("3 -> Dividir")
    print("4 -> Multiplicar")
    print("0 -> Sair")
    print()
    opcao = int(input("Escolha uma das opções: "))

    if opcao == 0 :
        print("Finalizando o programa....")
    elif opcao == 1 :
        print("Soma")
        numA = float(input("Digite um numero: ")) 
        numB = float(input("Digite um segundo numero: "))
        resultado = numA + numB 
        print(f"Seu resultado é: {resultado}!")
    elif opcao == 2 :
        print("Subtrai")
        numA = float(input("Digite um numero: ")) 
        numB = float(input("Digite um segundo numero: "))
        resultado = numA - numB 
        print(f"Seu resultado é: {resultado}!")
    elif opcao == 3 :
        print("Dividir")
        numA = float(input("Digite um numero: ")) 
        numB = float(input("Digite um segundo numero: "))
        if numB == 0:
            print("Indefinido - divisão por zero.")
        else :
            resultado = numA / numB 
            print(f"Seu resultado é: {resultado}!")
    elif opcao == 4 :
        print("Multiplicar")
        numA = float(input("Digite um numero: ")) 
        numB = float(input("Digite um segundo numero: "))
        resultado = numA * numB 
        print(f"Seu resultado é: {resultado}!")
    else :
        print("Opção inválida!")
