import mysql.connector

nome = input('Buscar por: ')

conexao = mysql.connector.connect(
  host="127.0.0.1",
  user="root",
  password="admin",
  database="atendimentos"
)

cursor = conexao.cursor()

cursor.execute("SELECT * FROM setores WHERE nome like %s", (nome,))

registro = cursor.fetchone()
id, nome = registro
print(f'{id}\t{nome}')

registros = cursor.fetchall()

print('ID\tNome')
for registro in registros:
  id, nome = registro
  print(f'{id}\t{nome}')
