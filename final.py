#FINAL: junta tudo (menu com while, lista, tupla, dicionário, arquivo, funções, try/except, math)
#Sistema de notas dos alunos
import math
from funcoes_prova import media, min_max

#função de menu
def mostrar_menu():
    print()
    print("1 - Cadastrar aluno")
    print("2 - Listar alunos")
    print("3 - Estatísticas da turma")
    print("4 - Salvar em arquivo")
    print("5 - Carregar do arquivo")
    print("0 - Sair")
    print()

#função que devolve aprovado ou reprovado
def situacao(media_aluno):
    if media_aluno >= 7:
        return "Aprovado"
    return "Reprovado"

#apresentação
print("Bem-vindo ao sistema de notas")

#lista de dicionários: cada aluno é um dicionário
alunos = []
opcao = ""

while opcao != "0":
    mostrar_menu()
    opcao = input("Escolha uma opção: ")

    #1 - cadastrar (try/except pra não quebrar se digitar letra na nota)
    if opcao == "1":
        try:
            nome = input("Nome do aluno: ")
            n1 = float(input("Nota 1: "))
            n2 = float(input("Nota 2: "))
            n3 = float(input("Nota 3: "))

            notas = (n1, n2, n3)                  #tupla com as notas
            aluno = {"nome": nome, "notas": notas, "media": media(notas)}
            alunos.append(aluno)
            print("Aluno cadastrado!")
        except ValueError:
            print("Valor inválido")

    #2 - listar
    if opcao == "2":
        if len(alunos) == 0:
            print("Nenhum aluno cadastrado")

        for aluno in alunos:
            print(f"{aluno['nome']} - média {aluno['media']:.2f} - {situacao(aluno['media'])}")

    #3 - estatísticas (função com retorno de tupla, math, dicionário contador)
    if opcao == "3":
        if len(alunos) == 0:
            print("Nenhum aluno cadastrado")
        else:
            medias = []
            contagem = {"Aprovado": 0, "Reprovado": 0}

            for aluno in alunos:
                medias.append(aluno["media"])
                contagem[situacao(aluno["media"])] += 1

            menor, maior = min_max(medias)

            print(f"Média da turma: {media(medias):.2f}")
            print(f"Média arredondada pra cima: {math.ceil(media(medias))}")
            print(f"Menor média: {menor:.2f} | Maior média: {maior:.2f}")
            print("Aprovados:", contagem["Aprovado"], "| Reprovados:", contagem["Reprovado"])

    #4 - salvar no arquivo
    if opcao == "4":
        with open("alunos.txt", "w", encoding="utf-8") as arquivo:
            for aluno in alunos:
                n1, n2, n3 = aluno["notas"]       #desempacota a tupla
                arquivo.write(f"{aluno['nome']};{n1};{n2};{n3}\n")
        print("Salvo em alunos.txt")

    #5 - carregar do arquivo
    if opcao == "5":
        try:
            alunos = []
            with open("alunos.txt", "r", encoding="utf-8") as arquivo:
                for linha in arquivo:
                    partes = linha.strip().split(";")
                    notas = (float(partes[1]), float(partes[2]), float(partes[3]))
                    alunos.append({"nome": partes[0], "notas": notas, "media": media(notas)})
            print(len(alunos), "alunos carregados")
        except FileNotFoundError:
            print("Arquivo não encontrado, salve primeiro (opção 4)")
        except (IndexError, ValueError):
            print("O arquivo está com o formato errado")

    if opcao == "0":
        print("Programa encerrado")