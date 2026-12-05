#arquivo SÓ com funções, pra ser importado por outros arquivos (veja funcoes.py)
import math

def saudacao(nome):
    print(f"Olá, {nome}!")

def somar(a, b):
    return a + b

def media(valores):
    return sum(valores) / len(valores)

def eh_par(numero):
    return numero % 2 == 0

def eh_bissexto(ano):
    return ano % 4 == 0 and (ano % 100 != 0 or ano % 400 == 0)

def fatorial(numero):
    resultado = 1
    contador = numero

    while contador > 1:
        resultado *= contador
        contador -= 1

    return resultado

def min_max(valores):
    return min(valores), max(valores)

def potencia(base, expoente=2):
    return base ** expoente

def area_circulo(raio):
    return math.pi * raio ** 2

def numero_de_dias(mes, ano):
    if mes in (1, 3, 5, 7, 8, 10, 12):
        return 31

    if mes in (4, 6, 9, 11):
        return 30

    if eh_bissexto(ano):
        return 29

    return 28