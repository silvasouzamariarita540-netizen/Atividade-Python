nome = (input("Digite seu nome: "))
cpf = (input("Digite seu cpf: "))
tipo = (input("Digite o tipo do cliente (PREMIUM, GOLD ou REGULAR): "))
peso = float(input("Digite peso da sua bagagem : ")) 
if tipo == "PREMIUM":
    limite = 40
elif tipo == "GOLD":
    limite = 30
elif tipo == "REGULAR":
    limite = 20
    print("Cliente invalido!")

if peso > limite:
    limite + 2
    print("Excesso de bagagem, valor a ser pago: R$ ", limite + 2)

    if peso > limite:
        excesso = peso - limite
        valor = excesso * 2

        print(f"\nAtenção, {nome}. Você excedeu o limite de {limite}kg em {excesso:.2f}kg.")
        print(f"Será necessário pagar R$ {valor:.2f} no balcão.")

else:
        print(f"\nParabéns, {nome}! Sua bagagem está dentro do limite permitido de {limite}kg.")
        print("Boa viagem!")

        print("Digite seu nome:",nome)
        print("Digite seu cpf:",cpf)
        print("Digite o tipo do cliente :",tipo)
        print("Digite o peso da bagagem:",peso)

 


 