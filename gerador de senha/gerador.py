import random
import string

def gerar_Senha():
    caracteres = string.ascii_letters + string.digits + string.punctuation
    tamanho = int(input("Digite quantos caracteres: "))
    senha = ""
    for i in range(tamanho):
        senha += random.choice(caracteres)
    print("Senha gerada: ", senha)

gerar_Senha()