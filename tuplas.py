#TUPLAS: parecem listas, mas NÃO podem ser alteradas depois de criadas

#criando uma tupla
pessoa = ("Luigi", 18, "Santa Cruz")
coordenada = (10.5, 20.3)
unica = (5,)                                      #com um item só precisa da vírgula
vazia = ()

print("Pessoa:", pessoa)

#acessando (igual lista)
print(pessoa[0])
print(pessoa[-1])
print(pessoa[0:2])

#NÃO pode alterar
#pessoa[0] = "João"                               #dá TypeError, tupla não muda
#pessoa.append("x")                               #também dá erro

#desempacotando: separa a tupla em variáveis
nome, idade, cidade = pessoa
print(nome, idade, cidade)

#tamanho, contar, posição, existe
numeros = (4, 8, 15, 8, 23)
print("Tamanho:", len(numeros))
print("Quantas vezes o 8 aparece:", numeros.count(8))
print("Posição do 15:", numeros.index(15))
print("Menor:", min(numeros), "| Maior:", max(numeros), "| Soma:", sum(numeros))

if 23 in numeros:
    print("23 está na tupla")

#percorrendo
for numero in numeros:
    print(numero)

#para "alterar": converte pra lista, muda, e volta pra tupla
lista = list(pessoa)
lista[1] = 19
pessoa = tuple(lista)
print("Pessoa depois:", pessoa)

#lista de tuplas: cada tupla é um registro (parecido com as linhas do arquivo de temperaturas)
registros = [
    ("2016-07-01 00:00:07", 20.52),
    ("2016-07-01 00:00:17", 18.10),
    ("2016-07-01 00:00:27", 22.75),
]

for data, temperatura in registros:               #desempacota direto no for
    print(data, "->", temperatura)

#função que devolve uma tupla (vários valores de uma vez)
def min_max(valores):
    return min(valores), max(valores)

menor, maior = min_max([5, 2, 9, 1])
print("Menor:", menor, "| Maior:", maior)

#ordenando lista de tuplas por um campo
def segundo_item(registro):
    return registro[1]

registros.sort(key=segundo_item)                  #ordena pela temperatura
print("Ordenado pela temperatura:", registros)

#achando o registro com a menor temperatura
menor_registro = registros[0]
print("Menor temperatura:", menor_registro[1], "em", menor_registro[0])

#tupla dentro de tupla
ponto = ((1, 2), (3, 4))
print(ponto[1][0])                                #3