idade = int(input("Idade: "))
match idade: 
    case _ if idade < 12:
        print("criança")
    case _ if idade < 18:
        print("Adolescente")
    case _ if idade < 60:
        print("Idoso")
    case _ if idade <= 60:
        print("Melhor Idade")
    case _ :
        print("Idade Inválida")