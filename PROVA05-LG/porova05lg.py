# Programa para calcular média de alunos e situação de aprovação

# Solicita o número de alunos
num_alunos = int(input("Digite o número de alunos: "))

# Lista para armazenar médias dos alunos
medias_alunos = []

# Loop para cada aluno
for i in range(num_alunos):
    print(f"\nAluno {i+1}:")
    nome = input("Digite o nome do aluno: ")

    # Lista para armazenar as notas do aluno
    notas = []
    for j in range(1, 4):
        nota = float(input(f"Digite a nota {j}: "))
        notas.append(nota)

    # Calcula a média do aluno
    media = sum(notas) / len(notas)
    medias_alunos.append(media)

    # Verifica aprovação
    if media >= 7.0:
        situacao = "Aprovado"
    else:
        situacao = "Reprovado"

    # Exibe informações do aluno
    print(f"\nNome: {nome}")
    print(f"Notas: {notas}")
    print(f"Média: {media:.2f}")
    print(f"Situação: {situacao}")

# Calcula e exibe a média geral da turma
media_geral = sum(medias_alunos) / len(medias_alunos)
print(f"\nMédia geral da turma: {media_geral:.2f}")
