#ARQUIVOS .txt: ler e escrever
#modos do open: "r" ler | "w" escrever (APAGA o que tinha) | "a" adicionar no final

#escrevendo (cria o arquivo se não existir)
arquivo = open("exemplo.txt", "w", encoding="utf-8")
arquivo.write("2016-07-01 00:00:07\t20.52\n")      #\t é tab, \n pula a linha
arquivo.write("2016-07-01 00:00:17\t18.10\n")
arquivo.write("2016-07-02 00:00:07\t22.75\n")
arquivo.close()                                   #sempre fechar

#with: fecha sozinho (mais seguro)
with open("exemplo.txt", "a", encoding="utf-8") as arquivo:
    arquivo.write("2016-07-02 00:00:17\t15.30\n")

#lendo tudo de uma vez (vira uma string só)
with open("exemplo.txt", "r", encoding="utf-8") as arquivo:
    conteudo = arquivo.read()
print(conteudo)

#lendo todas as linhas numa lista
with open("exemplo.txt", "r", encoding="utf-8") as arquivo:
    linhas = arquivo.readlines()
print("Quantidade de linhas:", len(linhas))

#lendo linha por linha (o mais usado)
with open("exemplo.txt", "r", encoding="utf-8") as arquivo:
    for linha in arquivo:
        linha = linha.strip()                     #tira o \n e espaços das pontas
        partes = linha.split("\t")                #separa pelo tab -> vira lista
        data = partes[0]
        temperatura = float(partes[1])            #tudo vem como texto, converte
        print(data, "->", temperatura)

#igual a questão 105: total, média, mínimo, máximo e quando foi o mínimo
total_linhas = 0
soma = 0
minima = None
maxima = None
data_minima = ""

with open("exemplo.txt", "r", encoding="utf-8") as arquivo:
    for linha in arquivo:
        partes = linha.strip().split("\t")
        data = partes[0]
        temperatura = float(partes[1])

        total_linhas += 1
        soma += temperatura

        if minima is None or temperatura < minima:
            minima = temperatura
            data_minima = data                    #só troca se for MENOR, então fica a primeira vez

        if maxima is None or temperatura > maxima:
            maxima = temperatura

print("Linhas:", total_linhas)
print(f"Média: {soma / total_linhas:.2f}")
print("Mínima:", minima, "em", data_minima)
print("Máxima:", maxima)

#guardando em lista de tuplas e dicionário (como na questão 106)
dias = {}

with open("exemplo.txt", "r", encoding="utf-8") as arquivo:
    for linha in arquivo:
        partes = linha.strip().split("\t")
        dia = partes[0].split(" ")[0]             #pega só a data, sem a hora
        temperatura = float(partes[1])

        if dia in dias:
            menor, maior = dias[dia]
            dias[dia] = (min(menor, temperatura), max(maior, temperatura))
        else:
            dias[dia] = (temperatura, temperatura)

print(dias)

#linhas separadas por ; (outro formato comum)
with open("alunos_exemplo.txt", "w", encoding="utf-8") as arquivo:
    arquivo.write("Ana;8.5\n")
    arquivo.write("Bia;6.0\n")

with open("alunos_exemplo.txt", "r", encoding="utf-8") as arquivo:
    for linha in arquivo:
        nome, nota = linha.strip().split(";")     #desempacota direto
        print(nome, float(nota))

#arquivo que não existe dá FileNotFoundError (trate com try/except)
try:
    with open("nao_existe.txt", "r") as arquivo:
        print(arquivo.read())
except FileNotFoundError:
    print("Arquivo não encontrado")

#o arquivo precisa estar na MESMA PASTA do .py, senão o open não acha