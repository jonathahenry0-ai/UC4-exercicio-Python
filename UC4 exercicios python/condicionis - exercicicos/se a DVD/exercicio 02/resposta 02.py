#Faça um algoritmo para ler o salário de um funcionário e verificar se ele é menor que 1500. Se for, o algoritmo deve somar 200 a esse salário.
#No final, o algoritmo deve imprimir o resultado do valor final do salário.
salario = 1500 
salario = int(input("digite seu salario:"))
if salario < 1500:
     print(f"{salario + 200} parabens")
else:
     print(salario)