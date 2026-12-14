import os

os.system("clear")
print("Máquina divisora")
print("Dividindo A por B")
print("-----------------------")
a = int(input("Entre com A : "))
b = int(input("Entre com B : "))
if b == 0:
    print("Não é possível realizar a divisão")
else:
    r = a/b
    print("Resultado = %.1f" %r)
