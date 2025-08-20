"""print("CALCULADORA SIMPLES")

num1 = float(input("Digite o primeiro número: "))
num2 = float(input("Digite o segundo número:"))
operador = input("Digite o operador que deseja realizar o cálculo (+ , - , * , /)")

if operador == "+":
    resultado = num1 + num2
    print(resultado)

elif operador == "-":
    resultado = num1 - num2
    print(resultado)

elif operador == "*":
    resultado = num1 * num2
    print(resultado)

elif operador == "/":
    if num2 == 0:
        print("Não é possível realizar uma divisão por 0!")
    else:
        resultado = num1 / num2
        print(resultado)

else:
    print("Digite um dos operdores apresentados!")
"""

def calculadora():
    num1 = float(input("Digite o primeiro número: "))
    num2 = float(input("Digite o segundo número: "))
    operador = input("Difite um operador (+, -, *. /): ")

    if operador == "+":
        resultado = num1 + num2
        print(resultado)

    elif operador == "-":
        resultado = num1 - num2
        print(resultado)

    elif operador == "*":
        resultado = num1 * num2
        print(resultado)

    elif operador == "/":
        if num2 == 0:
            print("Não é possível realizar divisão por 0")
        else:
            resultado = num1 / num2
            print(resultado)

    else:
        print("Escolha um operador dos apresentados!")

calculadora()