#Faça um algoritmo para ler a pontuação de um jogador e verificar se ela é maior ou igual a 500. Se for, o algoritmo deve somar 100 a essa pontuação.
# No final, o algoritmo deve imprimir o resultado da pontuação final.
pontuaçao = 500
pontuacao =int(input("Digite Pontuação:"))
if pontuacao >= 500:
    print(f"{pontuacao + 100} (+ 100 pts)")
else:
    print(pontuacao)