
#Aula -UC Programação de Aplicativos

#Mensagem de boas-vindas
print("=== Meu primeiro Programa===")

#Variável com uma mensagem
mensagem = "Olá, mundo!"
numero = 10
print(mensagem,numero)

#Soliciando o  nome do usuário
nome = input("Digite o seu nome: ")

#Exibindo saudações personalizadas
print("Bem-vindo(a),", nome, "! \n barra n para saltar uma linha \n")
print("Você acabou de escrever seu primeiro programa Python!")

#Calculadora simples
print("\n---CALCULADORA básica ---")

num1 = float(input("Digite o primeiro número: "))
num2 = float(input("Digite o segundo número: "))

soma = num1 + num2
subtracao = num1 - num2
multiplicacao = num1 * num2
divisao = num1 / num2

print(f"Soma: {num1} + {num2} = {soma}")
print(f"Subtração: {num1} - {num2} = {subtracao}")
print(f"Multiplicação: {num1} * {num2} = {multiplicacao}")
print(f"Divisão: {num1} / {num2} = {divisao}")


#Soliciando o  idade do usuário
idade = input("Digite a sua idade: ")

#Soliciando a cidade do usuário
cidade = input("Digite a sua cidade: ")

#Soliciando o curso do usuário
curso= input("Digite o seu curso: ")

#Soliciando área de serviço do usuário
area= input("Digite sua área de serviço desejada: ")



nome = input("Seu nome: ")
idade = int(input("Sua idade: "))

print(f"Olá, {nome}! \n")
print(f"Você tem {idade} anos. \n")
print(f"Em 15 anos, você terá {idade + 15}. \n ")

