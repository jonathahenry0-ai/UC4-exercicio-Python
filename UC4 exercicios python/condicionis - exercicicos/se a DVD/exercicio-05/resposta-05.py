#Faça um algoritmo para ler a quantidade de um produto em estoque e verificar se ela é menor que 20. Se for, o algoritmo deve somar 50 a essa quantidade.
#No final, o algoritmo deve imprimir o resultado da quantidade atualizada do estoque.
em_estoque = 50
em_estoque =int(input("quantidade em estoque:"))
if em_estoque < 20:
    print(f"{em_estoque + 50}")
else:
    print(em_estoque)