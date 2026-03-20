import math

def exercicio1():
    n1 = float(input("Nota 1: "))
    n2 = float(input("Nota 2: "))
    n3 = float(input("Nota 3: "))
    n4 = float(input("Nota 4: "))
    media = (n1 + n2 + n3 + n4) / 4
    if media >= 7:
        print("Aprovado")
    else:
        print("Reprovado")

def exercicio2():
    sexo = input("Digite o sexo (M/F): ").lower()
    if sexo == "m":
        print("Masculino")
    elif sexo == "f":
        print("Feminino")
    else:
        print("Valor inválido")

def exercicio3():
    num = float(input("Digite um numero: "))
    if num >= 0:
        print("Raiz:", math.sqrt(num))
    else:
        print("Numero invalido")

def exercicio4():
    num = float(input("Digite um numero real: "))
    if num > 0:
        print(math.sqrt(num))
    else:
        print(num ** 3)

def exercicio5():
    num = int(input("Digite um numero inteiro: "))
    if num < 0:
        print("Numero invalido")
    else:
        print(num ** 2)

def exercicio6():
    num = int(input("Digite um numero: "))
    if num % 7 == 0:
        print("Divisivel por 7")
    else:
        print("Nao divisivel por 7")

def exercicio7():
    salario = float(input("Salario: "))
    prestacao = float(input("Prestacao: "))
    if prestacao > salario * 0.3:
        print("Emprestimo nao concedido")
    else:
        print("Emprestimo concedido")

def exercicio8():
    altura = float(input("Altura: "))
    sexo = input("Sexo (M/F): ").upper()
    if sexo == "M":
        peso = (72.7 * altura) - 58
    else:
        peso = (62.1 * altura) - 40
    print("Peso ideal:", peso)

def exercicio9():
    a = int(input("Valor A: "))
    b = int(input("Valor B: "))
    if a == b:
        print("Sao iguais")
    elif a > b:
        print("A eh maior")
    else:
        print("B eh maior")
        
def exercicio10():
    a = int(input("Valor A: "))
    b = int(input("Valor B: "))
    c = int(input("Valor C: "))

    if a == b or a == c or b == c:
        print("Os valores devem ser distintos")
    else:
        if a > b and a > c:
            print("Maior:", a)
        elif b > a and b > c:
            print("Maior:", b)
        else:
            print("Maior:", c)

opcao = int(input("Escolha o exercicio (1-10): "))

if opcao == 1:
    exercicio1()
elif opcao == 2:
    exercicio2()
elif opcao == 3:
    exercicio3()
elif opcao == 4:
    exercicio4()
elif opcao == 5:
    exercicio5()
elif opcao == 6:
    exercicio6()
elif opcao == 7:
    exercicio7()
elif opcao == 8:
    exercicio8()
elif opcao == 9:
    exercicio9()
elif opcao == 10:
    exercicio10()
else:
    print("Opcao invalida")