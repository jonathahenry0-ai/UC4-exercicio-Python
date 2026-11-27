#Faça um algoritmo para ler a temperatura atual em °C e verificar se ela é maior que 35. Se for, o algoritmo deve somar 5 a essa temperatura.
#No final, o algoritmo deve imprimir o resultado da temperatura final.
graus = 35
graus = int(input("adicionar temperatura (atual):"))
if graus > 35:
    print(f"{graus + 5} graus (atualmente)")
else:
    print(graus)