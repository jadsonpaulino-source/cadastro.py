nome = input("Nome do estudante: ")

try:
    nota = float(input("Nota: "))

    if 0 <= nota <= 10:

        if nota >= 7:
            situacao = "Aprovado"
        elif nota >= 5:
            situacao = "Recuperação"
        else:
            situacao = "Reprovado"

        print(f"Estudante: {nome}")
        print(f"Nota: {nota}")
        print(f"Situação: {situacao}")

    else:
        print("Nota fora do intervalo permitido.")

except ValueError:
    print("Digite uma nota numérica.")
