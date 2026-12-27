clientes = [
    ("Sigma", 200),
    ("William", 200),
    ("Primo", 0),
]

with open ("clientes.csv", "w", encoding="utf-8") as f:
    f.write("nome, mensalidade\n")
    for nome, mensalidade in clientes:
        f.write(f"{nome},{mensalidade}\n")
print("Arquivo gravado!")

total = 0
with open("clientes.csv", encoding="utf-8") as f:
    next(f)
    for linha in f:
        nome, mensalidade = linha.strip().split(",")
        mensalidade = int(mensalidade)
        total += mensalidade
        print(f"{nome} - R$ {mensalidade}")

print(f"Total: R$ {total}")