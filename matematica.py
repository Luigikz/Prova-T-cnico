#IMPORTS e CÁLCULOS

#operadores básicos (não precisam de import)
print(7 + 2, 7 - 2, 7 * 2)
print(7 / 2)                                      #3.5 (divisão normal)
print(7 // 2)                                     #3 (divisão inteira)
print(7 % 2)                                      #1 (resto)
print(7 ** 2)                                     #49 (potência)
print(abs(-5))                                    #5 (valor absoluto)
print(round(3.14159, 2))                          #3.14
print(max(3, 9, 5), min(3, 9, 5))

#módulo math
import math

print(math.pi)
print(math.sqrt(16))                              #raiz quadrada
print(math.pow(2, 3))                             #potência (devolve float)
print(math.ceil(4.1))                             #arredonda pra cima -> 5
print(math.floor(4.9))                            #arredonda pra baixo -> 4
print(math.factorial(5))                          #120

#jeitos de importar
from math import sqrt, pi                         #usa sem o "math." na frente
print(sqrt(25), pi)

import math as m                                  #apelido
print(m.sqrt(36))

#módulo random
import random

print(random.randint(1, 10))                      #inteiro de 1 a 10
print(random.random())                            #float entre 0 e 1
print(random.choice(["a", "b", "c"]))             #escolhe um da lista
lista = [1, 2, 3, 4]
random.shuffle(lista)                             #embaralha a própria lista
print(lista)

#módulo statistics
import statistics

notas = [7, 8, 6, 9, 8]
print(statistics.mean(notas))                     #média
print(statistics.median(notas))                   #mediana
print(statistics.mode(notas))                     #moda (o que mais repete)

#módulo datetime
from datetime import datetime, date

agora = datetime.now()
print(agora.year, agora.month, agora.day)
print(agora.strftime("%d/%m/%Y %H:%M"))           #formatando

nascimento = date(2008, 5, 20)
hoje = date.today()
print("Dias vividos:", (hoje - nascimento).days)

#cálculos que aparecem em prova
#média aritmética
n1, n2, n3 = 7.0, 8.0, 6.5
print(f"Média aritmética: {(n1 + n2 + n3) / 3:.2f}")

#média geométrica e harmônica
print(f"Média geométrica: {(n1 * n2 * n3) ** (1 / 3):.2f}")
print(f"Média harmônica: {3 / (1 / n1 + 1 / n2 + 1 / n3):.2f}")

#porcentagem e desconto
preco = 200
print("Com 15% de desconto:", preco - preco * 15 / 100)
print("Com 10% de acréscimo:", preco * 1.10)

#juros compostos: montante = capital * (1 + taxa) ** meses
capital, taxa, meses = 1000, 0.02, 12
print(f"Montante: {capital * (1 + taxa) ** meses:.2f}")

#área de figuras
raio = 5
print(f"Círculo: {math.pi * raio ** 2:.2f}")
print(f"Esfera (superfície): {4 * math.pi * raio ** 2:.2f}")
print(f"Cilindro (superfície): {2 * math.pi * raio * (raio + 10):.2f}")

#hipotenusa
print(math.sqrt(3 ** 2 + 4 ** 2))                #5.0

#par ou ímpar, divisível
numero = 12
print(numero % 2 == 0)                            #True se for par
print(numero % 3 == 0 and numero % 4 == 0)

#ano bissexto
ano = 2024
print(ano % 4 == 0 and (ano % 100 != 0 or ano % 400 == 0))

#formatando números no print
valor = 1234.5678
print(f"{valor:.2f}")                             #2 casas decimais
print(f"R$ {valor:,.2f}")                         #com separador de milhar
print(f"{0.256:.1%}")                             #porcentagem -> 25.6%