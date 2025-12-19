import mysql.connector

id = input("ID: ")
nome = input("Nome: ")

conexao = mysql.connector.connect(
  host="127.0.0.1",
  user="root",
  password="admin",
  database="atendimentos"
)

cursor = conexao.cursor()

sql = "INSERT INTO setores (id, nome) VALUES (%s, %s)"
print(sql)
valores = (id, nome)
cursor.execute(sql, valores)

conexao.commit()
cursor.close()
conexao.close()

print(cursor.rowcount, "record inserted.")