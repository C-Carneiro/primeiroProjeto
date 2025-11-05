dia = input("Escolha um número de 1 a 7: ")
match dia: 
    case "1":
        print("é domingo")
    case "2":
        print("é segunda")
    case "3":
        print("é terça")
    case "4":
        print("é quarta")
    case "5":
        print("é quinta")
    case "6":
        print("é sexta")
    case "7":
        print("é sabado")

mes = int(input("escolha um número entre 1 e 12: "))
match mes:
    case 1:
        print("Janeiro")
    case 2:
        print("Fevereiro")
    case 3:
        print("Março")
    case 4:
        print("Abril")
    case 5:
        print("Maio")
    case 6:
        print("Junho")
    case 7:
        print("Julho")
    case 8:
        print("Agosto")
    case 9:
        print("Setembro")
    case 10:
        print("Outubro")
    case 11:
        print("Novembro")
    case 12:
        print("Dezembro")
    
x = int(input("escolha um número: "))
y = int(input("escolha um número: "))
z = input("escolha uma Operação: ")
match z: 
    case "+":
        print(x + y)
    case "-":
        print(x - y)
    case "*":
        print(x * y)
    case "/":
        print(x / y)
    case _:
        print("Opção Inválida")