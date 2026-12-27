arquivo1 = [
    ("Sigma", 100 ),
    ("William", 200),
]

arquivo2 = [
    ("Primo", 0),
    ("Salão", 197),
]

for nome_arquivo, clientes in [("clientes1.csv", arquivo1), ("clientes2.csv", arquivo2)]:
    with open(nome_arquivo, "w", encoding="utf-8") as f:
        f.write("nome,mensalidade\n")
        for nome, mensalidade in clientes:
            f.write(f"{nome},{mensalidade}\n")
    print(f"{nome_arquivo} gravado!")
todos = []
total = 0

for nome_arquivo in ["clientes1.csv", "clientes2.csv"]:
    with open(nome_arquivo, encoding="utf-8") as f:
        linhas = f.readlines()[1:]
        for linha in linhas:
            nome, mensalidade = linha.strip().split(",")
            todos.append((nome, int(mensalidade)))
            total += int(mensalidade)
print(f"clientes consolidados: {len(todos)}")
for nome, mensalidade in todos:
    print(f"{nome} - R$ {mensalidade}")
print(f"Total geral: R$ {total}")
with open("relatorio.csv", "w", encoding="utf-8") as f:
    f.write("nome,mensalidade\n")
    for nome, mensalidade in todos:
        f.write(f"{nome},{mensalidade}\n")
print("relatorio.csv gravado!")