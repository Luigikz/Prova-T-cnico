#DICIONÁRIOS: guardam pares chave -> valor, e podem ser alterados

#criando
aluno = {"nome": "Ana", "idade": 17, "nota": 8.5}
vazio = {}

print("Aluno:", aluno)

#acessando pela chave
print(aluno["nome"])
print(aluno.get("curso"))                         #não existe: devolve None (não dá erro)
print(aluno.get("curso", "sem curso"))            #não existe: devolve o valor padrão
#print(aluno["curso"])                            #não existe: dá KeyError

#adicionando e alterando (é a mesma coisa)
aluno["curso"] = "Informática"                    #chave nova: adiciona
aluno["nota"] = 9.0                               #chave que já existe: altera
print("Depois:", aluno)

#removendo
del aluno["idade"]
curso = aluno.pop("curso")                        #tira e devolve o valor
print("Depois de remover:", aluno, "| curso que saiu:", curso)

#verificando se a chave existe
if "nome" in aluno:
    print("Tem nome")

if "idade" not in aluno:
    print("Não tem idade")

#tamanho, chaves, valores, pares
print("Tamanho:", len(aluno))
print("Chaves:", list(aluno.keys()))
print("Valores:", list(aluno.values()))

#percorrendo
for chave in aluno:
    print(chave, "->", aluno[chave])

for chave, valor in aluno.items():
    print(chave, "->", valor)

#dicionário como CONTADOR (muito usado em prova)
palavras = ["sol", "lua", "sol", "mar", "sol", "lua"]
contagem = {}

for palavra in palavras:
    if palavra in contagem:
        contagem[palavra] += 1
    else:
        contagem[palavra] = 1

print("Contagem:", contagem)

#lista de dicionários (vários registros)
alunos = [
    {"nome": "Ana", "nota": 8.5},
    {"nome": "Bia", "nota": 6.0},
    {"nome": "Caio", "nota": 9.5},
]

for a in alunos:
    print(a["nome"], a["nota"])

#maior nota e quem tirou
melhor = alunos[0]
for a in alunos:
    if a["nota"] > melhor["nota"]:
        melhor = a
print("Melhor aluno:", melhor["nome"], "com", melhor["nota"])

#média da turma
soma = 0
for a in alunos:
    soma += a["nota"]
print(f"Média da turma: {soma / len(alunos):.2f}")

#dicionário com tupla no valor (ex: mínima e máxima de cada dia)
dias = {
    "2016-07-01": (17.1, 22.48),
    "2016-07-02": (15.0, 21.3),
}

for dia, (minima, maxima) in dias.items():
    print(dia, "mínima", minima, "máxima", maxima)

#dicionário com lista no valor
turmas = {"1A": ["Ana", "Bia"], "1B": ["Caio"]}
turmas["1B"].append("Davi")
print(turmas)

#ordenando por valor
notas = {"Ana": 8.5, "Bia": 6.0, "Caio": 9.5}

def pegar_nota(par):
    return par[1]

ordenado = sorted(notas.items(), key=pegar_nota, reverse=True)
print("Ranking:", ordenado)

#chave com a maior nota
maior_nota = max(notas.values())
for nome, nota in notas.items():
    if nota == maior_nota:
        print("Maior nota é de", nome)

#dicionário dentro de dicionário
escola = {"ana": {"idade": 17, "nota": 8.5}, "bia": {"idade": 16, "nota": 6.0}}
print(escola["ana"]["nota"])