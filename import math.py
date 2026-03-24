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

def exercicio11():
    C = float(input("Capital: "))
    i = float(input("Taxa: "))
    t = float(input("Tempo: "))

    
    simples = C * i + t
    composto = C * ((1 + i) ** t - 1)

    print("Juros Simples:", simples)
    print("Juros Compostos:", composto)

def exercicio12():
    idade = int(input("Idade: "))

    if idade <= 8:
        print("Infantil A")
    elif idade < 13:
        print("Infantil B")
    elif idade < 18:
        print("Juvenil A")
    elif idade < 21:
        print("Juvenil B")
    else:
        print("Sênior")

def exercicio13():
    idade = int(input("Idade: "))

    if idade < 16:
        print("Votar é proibido!")
    elif 18 <= idade < 65:
        print("Votar é obrigatório!")
    else:
        print("Votar é facultativo!")

def exercicio14():
    valor = float(input("Valor da compra: "))

    if valor >= 500:
        desconto = valor * 0.2
    elif valor >= 200:
        desconto = valor * 0.15
    else:
        desconto = valor * 0.1

    total = valor - desconto

    print("Valor:", valor)
    print("Desconto:", desconto)
    print("Total:", total)

def exercicio15():
    peso = float(input("Peso: "))
    altura = float(input("Altura: "))

    imc = peso / (altura ** 2)

    print("IMC:", imc)

    if imc < 18.5:
        print("Peso Baixo")
    elif imc < 25:
        print("Peso Normal")
    elif imc < 30:
        print("Sobrepeso")
    elif imc < 35:
        print("Obesidade I")
    elif imc < 40:
        print("Obesidade II")
    else:
        print("Obesidade III")

def exercicio16():
    a = float(input("Lado A: "))
    b = float(input("Lado B: "))
    c = float(input("Lado C: "))

    
    if a < b + c and b < a + c and c < a + b:
        print("Forma triângulo")
    else:
        print("Não forma triângulo")

def exercicio17():
    ano = int(input("Ano: "))

    if (ano % 400 == 0) or (ano % 4 == 0 and ano % 100 != 0):
        print("Ano bissexto")
    else:
        print("Não é bissexto")

def exercicio18():
    a = float(input("A: "))
    b = float(input("B: "))

    if a == 0:
        print("Não é equação do primeiro grau")
    else:
        x = -b / a
        print("Raiz:", x)

        if a > 0:
            print("Crescente")
        else:
            print("Decrescente")

def exercicio19():
    a = float(input("A: "))
    b = float(input("B: "))
    c = float(input("C: "))

    if a == 0:
        print("Não é equação do segundo grau")
        return

    delta = b**2 - 4*a*c

    if delta < 0:
        print("Não existem raízes reais")
    elif delta == 0:
        x = -b / (2*a)
        print("Raiz:", x)
        print("Raízes iguais")
    else:
        x1 = (-b + math.sqrt(delta)) / (2*a)
        x2 = (-b - math.sqrt(delta)) / (2*a)
        print("x1:", x1)
        print("x2:", x2)

def exercicio20():
    a = float(input("Ângulo 1: "))
    b = float(input("Ângulo 2: "))
    c = float(input("Ângulo 3: "))


    if a + b + c == 180:
        print("Não forma triângulo")
    else:
        if a == 90 or b == 90 or c == 90:
            print("Retângulo")
        elif a > 90 or b > 90 or c > 90:
            print("Obtusângulo")
        else:
            print("Acutângulo")

opcao = int(input("Escolha o exercicio (1-20): "))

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
elif opcao == 11:
    exercicio11()
elif opcao == 12:
    exercicio12()
elif opcao == 13:
    exercicio13()
elif opcao == 14:
    exercicio14()
elif opcao == 15:
    exercicio15()
elif opcao == 16:
    exercicio16()
elif opcao == 17:
    exercicio17()
elif opcao == 18:
    exercicio18()
elif opcao == 19:
    exercicio19()
elif opcao == 20:
    exercicio20()
else:
    print("Opcao invalida")