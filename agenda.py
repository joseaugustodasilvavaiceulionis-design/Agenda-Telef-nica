agenda = []
contador = 1

def adicionar_contato():
    global contador

    nome = str(input("Digite o nome do contato: "))
    tel = str(input("Digite o número do contato: "))

    contato = {
        "codigo": str(contador),
        "nome": nome,
        "telefone": tel
    }

    agenda.append(contato)
    contador += 1

    print("Contato adicionado!")


def mostrar_contato():
    if not agenda:
        print("Agenda vazia!\n")
        return

    for contato in agenda:
        print(f"Código: {contato['codigo']}")
        print(f"Nome: {contato['nome']}")
        print(f"Telefone: {contato['telefone']}")


def buscar_contato():
    print("Selecione o meio que você irá buscar o contato:")
    busca = int(input("1 - Código\n2 - Nome\n3 - Telefone\n"))

    encontrado = False

    if busca == 1:
        codigo = str(input("Digite o código: "))
        for contato in agenda:
            if contato["codigo"] == codigo:
                print(contato)
                encontrado = True

    elif busca == 2:
        nome = str(input("Digite o nome: ")).lower()
        for contato in agenda:
            if nome in contato["nome"].lower():
                print(contato)
                encontrado = True

    elif busca == 3:
        telefone = str(input("Digite o telefone: "))
        for contato in agenda:
            if contato["telefone"] == telefone:
                print(contato)
                encontrado = True

    else:
        print("Opção inválida")
        return

    if not encontrado:
        print("Contato não encontrado")


def editar_contato():
    codigo = str(input("Digite o código do contato: "))

    for contato in agenda:
        if contato["codigo"] == codigo:

            print("1 - Nome\n2 - Telefone\n3 - Nome e Telefone")
            alterar = int(input("Escolha: "))

            if alterar == 1:
                contato["nome"] = str(input("Novo nome: "))

            elif alterar == 2:
                contato["telefone"] = str(input("Novo telefone: "))

            elif alterar == 3:
                contato["nome"] = str(input("Novo nome: "))
                contato["telefone"] = str(input("Novo telefone: "))

            else:
                print("Opção inválida")
                return

            print("Contato atualizado")
            return

    print("Contato não encontrado")


def ordenar_contato():
    n = len(agenda)

    for i in range(n):
        for j in range(0, n - i - 1):
            if agenda[j]["nome"].lower() > agenda[j + 1]["nome"].lower():
                agenda[j], agenda[j + 1] = agenda[j + 1], agenda[j]

    print("Contatos ordenados")


def apagar_contato():
    codigo = str(input("Digite o código do contato: "))

    for contato in agenda:
        if contato["codigo"] == codigo:
            print(contato)

            confirmar = str(input("Deseja apagar? (s/n): ")).lower()

            if confirmar == "s" or "S":
                agenda.remove(contato)
                print("Contato removido")
            else:
                print("Operação cancelada")
            return

    print("Contato não encontrado")


def menu():
    while True:
        print("\n1 - Adicionar contato")
        print("2 - Mostrar contatos")
        print("3 - Buscar contato")
        print("4 - Editar contato")
        print("5 - Ordenar contatos")
        print("6 - Apagar contato")
        print("0 - Sair")

        num = input("Escolha: ")

        if num == "1":
            adicionar_contato()
        elif num == "2":
            mostrar_contato()
        elif num == "3":
            buscar_contato()
        elif num == "4":
            editar_contato()
        elif num == "5":
            ordenar_contato()
        elif num == "6":
            apagar_contato()
        elif num == "0":
            print("Encerrando...")
            break
        else:
            print("Opção inválida")


menu()