num_escolhido = 40
num_tentativas = 0

while True:
    chute = int(input("Escolha um número de 1 a 50: "))
    num_tentativas  += 1 
    if chute == num_escolhido:
        print("voce acertou! ")
        print("numero de tentativas: ", num_tentativas)
        break
    elif chute > num_escolhido:
        print("Número escolhido é maior do que a resposta")
    elif chute < num_escolhido:
        print("Número escolhido é menor do que a resposta")
    else:
        print("numero invalido")
