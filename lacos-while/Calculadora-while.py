def Somar(n1, n2):
    return n1 + n2

def Subtrair(n1, n2):
    return n1 - n2

def Dividir(n1, n2):
    return n1 / n2

def Multiplicar(n1, n2):
    return n1 * n2


opcao = -1

print()
print("|**************************|")
print("|        Programa          |")
print("|       Calculadora        |")
print("|         Python           |")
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
        n1 = float(input("Digite um numero: ")) 
        n2 = float(input("Digite um segundo numero: "))
        resultado = Somar(n1, n2) 
        print(f"Seu resultado é: {resultado}!")
    elif opcao == 2 :
        print("Subtrai")
        n1 = float(input("Digite um numero: ")) 
        n2 = float(input("Digite um segundo numero: "))
        resultado = Subtrair(n1, n2)  
        print(f"Seu resultado é: {resultado}!")
    elif opcao == 3 :
        print("Dividir")
        n1 = float(input("Digite um numero: ")) 
        n2 = float(input("Digite um segundo numero: "))
        if n2 == 0:
            print("Indefinido - divisão por zero.")
        else :
            resultado = Dividir(n1, n2)  
            print(f"Seu resultado é: {resultado}!")
    elif opcao == 4 :
        print("Multiplicar")
        numA = float(input("Digite um numero: ")) 
        numB = float(input("Digite um segundo numero: "))
        resultado = Multiplicar(n1, n2) 
        print(f"Seu resultado é: {resultado}!")
    else :
        print("Opção inválida!")
