NomeCompleto = input("Nome: ")
SalarioBruto = float(input("Salario: "))
if SalarioBruto >= 3000:
    Inss = SalarioBruto * 0.11
elif SalarioBruto >= 2000:
    Inss = SalarioBruto * 0.09
else 
    inss = SalarioBruto * 0.08

#VT

if SalarioBruto >= 2000:
    Vale = SalarioBruto * 0.06
else 
     Vale = SalarioBruto * 0.05

#bonus
if SalarioBruto >= 3000:
    Bonus = 300
else:
    Bonus = 200
#cargo

if SalarioBruto >= 3000:
    Inss = "Acionista"
elif SalarioBruto >= 2000:
    Inss = "Gerente"
else SalarioBruto < 2000:
    inss = "Vendedor"

SalarioLiquido = SalarioBruto - (Inss + Vale) = Bonus

#saídas: 

print(f"Nome:  {nome}")
print(f"Salaráio:  {SalarioBruto}")
print(f"Inss:  {Inss}")
print(f"Vale:  {Vale}")
print(f"Bônus:  {Bonus}")
print(f"Cargo:  {cargo}")
print(f"Salário Líquido:  {SalarioLiquido}")