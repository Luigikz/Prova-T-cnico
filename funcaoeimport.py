#FUNÇÕES e IMPORT entre arquivos
#as funções ficam em funcoes_prova.py (mesma pasta) e aqui a gente importa

#jeito 1: importa só as que vai usar
from funcoes_prova import saudacao, somar, media, eh_par

#jeito 2: importa o arquivo todo e usa com o nome na frente
import funcoes_prova

#jeito 3: importa com apelido
import funcoes_prova as fp

#jeito 4: importa tudo (evite, fica difícil saber de onde veio cada função)
#from funcoes_prova import *

#função sem retorno: só faz alguma coisa (print)
saudacao("Luigi")

#função com retorno: devolve um valor pra guardar numa variável
resultado = somar(3, 4)
print("Soma:", resultado)

#função recebendo uma lista
print("Média:", media([8, 7, 9]))

#função que devolve True ou False (bool), usada direto no if
numero = 6
if eh_par(numero):
    print(numero, "é par")
else:
    print(numero, "é ímpar")

#usando com o nome do arquivo na frente
print("Fatorial de 5:", funcoes_prova.fatorial(5))
print("2024 é bissexto?", funcoes_prova.eh_bissexto(2024))
print("Dias em fevereiro de 2023:", fp.numero_de_dias(2, 2023))

#função que devolve duas coisas (vira tupla) e desempacota
menor, maior = funcoes_prova.min_max([5, 2, 9, 1])
print("Menor:", menor, "| Maior:", maior)

#parâmetro com valor padrão: se não passar, usa o padrão
print(funcoes_prova.potencia(5))                  #5 ao quadrado = 25
print(funcoes_prova.potencia(2, 10))              #2 elevado a 10 = 1024

#argumentos pelo nome (a ordem não importa)
print(funcoes_prova.potencia(expoente=3, base=2)) #8

#variável de dentro da função só existe lá dentro (escopo local)
def teste():
    x = 10                                        #local
    return x

#print(x)                                         #dá NameError, x não existe aqui fora
print(teste())

#como criar a sua: def nome(parametros): ... return valor
def dobro(numero):
    return numero * 2

print("Dobro de 7:", dobro(7))

#dica da prova: se o enunciado pedir a função "em arquivo separado",
#crie o .py das funções e dê from nome_do_arquivo import nome_da_funcao
#(o nome depois do from é o do ARQUIVO sem .py, depois do import é o da FUNÇÃO)