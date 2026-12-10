nome = input("insirá o nome do estudante")

try:
      a = float(input("insira sua primeira nota nota"))


except ValueError:
      print("error o progama só aceita valores numericos")
      


print(f'{nome}: {a}')

