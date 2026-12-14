import sqlite3
import os

os.system("clear")

conexao = sqlite3.connect("bpessoas.db")
cursor = conexao.cursor()
cursor.execute("select id,nome,idade,fone from pessoas")
linhas = cursor.fetchall()
for id,nome,idade,fone in linhas:
    print(f"ID :{id} | Nome : {nome} | Idade : {idade} | Telefone : {fone}")
conexao.close()

 
