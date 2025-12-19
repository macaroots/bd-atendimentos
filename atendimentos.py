from SetoresRepository import SetoresRepository

setoresRepository = SetoresRepository(
    host="127.0.0.1",
    user="root",
    password="admin",
    database="atendimentos"
)

def cadastrar():
    id = input("ID: ")
    nome = input("Nome: ")
    novoId = setoresRepository.inserir((id, nome))
    print(f'Registro #{novoId} inserido com sucesso!')

def listar():
    registros = setoresRepository.listar()

    print('ID\tNome')
    for registro in registros:
        id, nome = registro
        print(f'{id}\t{nome}')

while True:
    print('1. Cadastrar')
    print('2. Listar')
    print('3. Sair')
    opcao = int(input())
    if opcao == 1:
        cadastrar()
    elif opcao == 2:
        listar()
    elif opcao == 3:
        break

