#LISTAS: guardam vários valores numa variável só e PODEM ser alteradas

#criando uma lista
frutas = ["maçã", "banana", "uva"]
numeros = [10, 5, 8, 3]
vazia = []

print("Lista de frutas:", frutas)

#acessando pelo índice (começa no 0)
print("Primeira fruta:", frutas[0])
print("Última fruta:", frutas[-1])
print("Do índice 0 até o 1:", frutas[0:2])       #o último índice não entra

#adicionando
frutas.append("laranja")                          #no final
frutas.insert(1, "pera")                          #numa posição
print("Depois de adicionar:", frutas)

#removendo
frutas.remove("uva")                              #pelo valor
ultima = frutas.pop()                             #tira a última e devolve ela
del frutas[0]                                     #pelo índice
print("Depois de remover:", frutas, "| a que saiu no pop:", ultima)

#alterando um item
frutas[0] = "kiwi"
print("Depois de alterar:", frutas)

#tamanho, soma, menor, maior, média
print("Quantidade:", len(numeros))
print("Soma:", sum(numeros))
print("Menor:", min(numeros))
print("Maior:", max(numeros))
print("Média:", sum(numeros) / len(numeros))

#ordenando
ordenada = sorted(numeros)                        #cria uma lista nova
print("Original:", numeros, "| Ordenada:", ordenada)
numeros.sort()                                    #altera a própria lista
numeros.sort(reverse=True)                        #do maior pro menor
print("Decrescente:", numeros)

#percorrendo com for
for numero in numeros:
    print(numero)

#percorrendo com índice
for i in range(len(numeros)):
    print(i, numeros[i])

#percorrendo com while
i = 0
while i < len(numeros):
    print(numeros[i])
    i += 1

#verificando se existe
if 8 in numeros:
    print("8 está na lista")

if 99 not in numeros:
    print("99 não está na lista")

#contando e achando a posição
repetidos = [1, 2, 2, 3, 2]
print("Quantas vezes o 2 aparece:", repetidos.count(2))
print("Posição do 3:", repetidos.index(3))

#lista de números pares (filtrando com if)
pares = []
for numero in range(1, 11):
    if numero % 2 == 0:
        pares.append(numero)
print("Pares:", pares)

#lendo valores do usuário e guardando na lista
notas = []

for i in range(3):
    nota = float(input(f"Informe a {i + 1}ª nota: "))
    notas.append(nota)

print("Notas:", notas)
print(f"Média: {sum(notas) / len(notas):.2f}")

#lista dentro de lista (matriz)
matriz = [[1, 2, 3], [4, 5, 6]]
print(matriz[1][2])                               #linha 1, coluna 2 -> 6

#copiando (cuidado: b = a NÃO copia, as duas apontam pra mesma lista)
a = [1, 2, 3]
b = a.copy()
b.append(4)
print(a, b)