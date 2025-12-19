import mysql.connector

class SetoresRepository:
    def __init__(self, host, user, password, database):
        self.host = host
        self.user = user
        self.password = password
        self.database = database

    def conectar(self):
        return mysql.connector.connect(
            host=self.host,
            user=self.user,
            password=self.password,
            database=self.database
        )

    def inserir(self, setor):
        conexao = self.conectar()

        cursor = conexao.cursor()

        sql = "INSERT INTO setores (id, nome) VALUES (%s, %s)"
        cursor.execute(sql, setor)
        id = cursor.lastrowid

        conexao.commit()
        cursor.close()
        conexao.close()

        return id

    def listar(self):
        conexao = self.conectar()

        cursor = conexao.cursor()

        cursor.execute('SELECT * FROM setores')

        registros = cursor.fetchall()
        return registros