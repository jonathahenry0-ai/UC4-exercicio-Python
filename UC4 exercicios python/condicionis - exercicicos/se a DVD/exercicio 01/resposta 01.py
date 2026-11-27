# Faça um algoritmo para ler o valor total de uma compra e verificar se ele é maior que 200. Se for, o algoritmo deve subtrair 30 desse valor. 
# No final, o algoritmo deve imprimir o resultado do valor a pagar.
valor_total = 200
valor_total = int(input("digite o valor total da compra: "))
if valor_total > 200:
    print(valor_total - 30)
else:
    print(valor_total)