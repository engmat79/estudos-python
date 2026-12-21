print("comecei")
nome = "Edinaldo"
idade = 46
print(f"{nome} tem {idade} anos")
notas = [8.5, 7.0, 9.5, 6.0, 10.0]
print("maior:", max(notas))
print("menor:", min(notas))
print("média:", sum(notas) / len(notas))
aluno = {"nome": "Neto", "turma": "3º ano", "nota": 9.5}
print(aluno["nome"], "-", aluno["turma"], "-", aluno["nota"])

for nota in notas:
    if nota >= 7:
        print(nota, "aprovado")
    else:
        print(nota, "recuperação")
def media(notas):
    return sum(notas) / len(notas)

print("média pela função:", media(notas))