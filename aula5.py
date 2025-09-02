# Exceções personalizadas
# def funcao():
#     # Código que pode gerar uma exceção personalizada
#     if condicao:
#         raise Exception("Descrição do erro")


# try:
#     funcao()
# except Exception as e:
#     print(f"Erro: {str(e)}")

# Entradas/Saidas

nome = input("Insira seu nome: ")
idade = int(input("Insira sua idade: "))

print("Olá, "+ nome + "!")
print(f"Vc tem {idade} anos")

if idade >= 18:
    print("Voce já é maior de idade")
else:
    print("Voce é menor de idade")
