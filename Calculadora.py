num1 = int(input("Digite o primeiro numero: "))
num2 = int(input("Digite o segundo numero: "))
operacao = input("Digite a operação: ")

match operacao:
    case "+":
        resposta = num1 + num2 

    case "-":
        resposta = num1 - num2

    case "*":
            resposta = num1 * num2 

    case "/":
            resposta = num1 / num2 

print(f"Resultado é igual a: {resposta}")