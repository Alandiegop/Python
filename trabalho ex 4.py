#Variaveis
nome = "nome"
i = 1
#Inicio do laço de repetição
while i <= 5:
    #Entrada de dados pelo usuario
    nome = input("Digite o nome do funcionario: ")
    salario = float(input("Digite o salario do funcionario R$ "))
    horas = int(input("Digite a quantidade de horas trabalhada "))
    if horas <= 9: #primeira condição sem acrecimo
        sal_final = salario
        print("Funcionario, ", nome,". Recebera R$ ", sal_final)
    elif horas >= 10 and horas <= 11:#segunda condição com acrecimo da hora extra
        #conta, para encontrar o salario final do funcionario
        hora_extra = horas - 8
        vl_hora = (salario / 30)/8
        vlh_extra = (vl_hora * 1.20) + hora_extra
        sal_final = (vlh_extra * 30) + salario
        print("Funcionario, ", nome,". Recebera R$ ", sal_final)#saida de dados para o usuario
    elif horas >=12:#terceira condição
        #conta, para encontrar o salario final do funcionario
        hora_extra = horas - 8
        vl_hora = (salario / 30)/8
        vlh_extra = (vl_hora * 1.30) + hora_extra
        sal_final = (vlh_extra * 30) + salario
        print("Funcionario, ", nome,". Recebera R$ ", sal_final)#saida de dados para i usuario
    else:#Aviso de erro para o usuario
        print("Erro! Você digitou um numero negativo.")
    i = i + 1
