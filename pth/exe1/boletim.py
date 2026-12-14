import os

os.system("clear")

print(" Nota de um boletim escolar")
print("+===========================+")
print("Média >= 7.0 Aprovado.")
print("Média entre 5 e 6.9 Exame.")
print("Média inferior a 5 Reprovado.")
print("------------------------------------")
print("ENTRADA DAS NOTAS")
n1=float(input("Primeira nota = "))
n2=float(input("Segunda nota  = "))
n3=float(input("Terceira nota = "))
n4=float(input("Quarta nota   = "))

media = (n1+n2+n3+n4)/4

if media >= 7:
    print("Aprovado com média %.1f" % media)
elif media >= 5:
    print("Exame com média %.1f" % media)
else:
    print("Reprovado com média %.1f" % media)

