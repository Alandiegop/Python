#Variavies e atribuição de valor 
nome = "nome"
soma1 = 0
soma2 = 0
soma_idade = 0
soma_pessoa = 0

#Inico do laço de repetição
while True:
   #entrada de dados para entrar na competição
   nome = input("\nDigite o nome do competidor: ")
   idade = int(input("Digite a idade do competidor: "))
   peso = float(input("Digite o peso do competidor: "))
   #condicões
   if idade >= 20 and idade <=30:
      #calculos para somar idades e quantidade de pessoas
      soma_idade = soma_idade + idade
      soma_pessoa = soma_pessoa + 1
      #condicionais para dividir categorias 
      if peso <= 79:
         soma1 = soma1 + 1 #calcular quantidade de participante nesta categoria
      elif peso >= 80:
         soma2 = soma2 + 1
   else:
      #saida de dados para o usuario não qualificado para competição
      print("Competidor ", nome, ". Não pode competir\n")
   #comando de escolha
   comando = input("Digite sair para encerrar as inscrições ou precione enter para continuar: ")
   if comando.lower() == "sair":
      print("Inscrições encerradas\n")
      break
#soma da media de idade dos participantes
media = soma_idade / soma_pessoa

#saida de dados para o usuario
print("Total de competidores inscritos: ", soma_pessoa, " competidores\n")
print("Qauntidade de competidores na categoria abaixo de 80kg (Peso leve) é de: ", soma1, " competidores\n")
print("Quantidade de competidores na categoria acima de 80kg (Peso pesado) é de: ", soma2, " competidores\n")
print("A média de idade dos competidores são: ", media)