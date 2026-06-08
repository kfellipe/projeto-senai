def mostrar_linha():
    print("-" * 20)

dev = True

if dev == True:
    item1 = {
        "nome": "Item1",
        "valor": "24"
    }
    item2 = {
        "nome": "Item2",
        "valor": "26"
    }
    item3 = {
        "nome": "Item3",
        "valor": "27"
    }
    lista_itens = [item1, item2, item3]

else:
    lista_itens = []

while True:
    print("""--- MENU ---
    Bem vindo a loja SENAI""")
    print("1. Cadastrar")
    print("2. Listar")
    print("3. Excluir")

    opcao = input("Escolha uma opção: ")

    match int(opcao):

        case 1:
        
            nome_input = input("Digite o nome do item: ")
            valor_input = input("Digite o valor numérico: ")

            novo_item = {
                "nome": nome_input,
                "valor": valor_input
            }

            lista_itens.append(novo_item)
            print("Item cadastrado com sucesso!")
        case 2:
            mostrar_linha()
            for item in lista_itens:
                mostrar_linha()
                print(f"Nome: {item["nome"]}")
                print(f"Valor: {item["valor"]}")
                mostrar_linha()
        case 3:
            nome = input("Digite o nome do produto para remover: ")
            for item in lista_itens:
                if item["nome"] == nome:
                    lista_itens.remove(item)