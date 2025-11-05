'''
x = int(input("Escolha o primeiro número: "))
y = int(input("Escolha o segundo número número: "))


if (x == y):
    print(f"O número {x} é igual ao número {y}")
elif (x > y):
    print(f"O número {x} é maior que o número {y}")
else:
    print(f"O número {x} é menor que o  número {y}")

if x % 2 == 0:
    par
else impar
'''
print("==============Opções===========")
print("1 - Par ou Ímpar")
print("2 - Maior ou Menor")
print("3 - Dobro")
x = int(input("Escolha entre a opção 1, 2, 3: "))
match x:
    case 1:
        print("1 - Par ou Ímpar")
        a = int(input("Escolha o primeiro número: "))
        if a % 2 == 0:
            print(a, "esse número é par")
        else:
            print(a, "esse número é impar")
    case 2:
        print("2 - Maior ou Menor")
        b = int(input("Escolha o primeiro número: "))
        c = int(input("Escolha o segundo número: "))
        
        if  c == b: 
                print(c, "é igual a ", b)
        elif c > b: 
                print(c," maior que",b)
        else:
                print(c,"menor que",b)

    case 3:
        print("3 - Dobro")
        d = int(input("Escolha um número: "))
        e = (d * 2)
        print("o dobro do seu número é ", e)
    
    case _:
        print("Opção Inválida")