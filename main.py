lista_itens = []

while True:
    print("""--- MENU ---
    Bem vindo a loja SENAI""")
    print("1. Cadastrar")
    print("2. Listar")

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
            print("-" * 20)
            for item in lista_itens:
                print("=" * 20)
                print(f"Nome: {item["nome"]}")
                print(f"Valor: {item["valor"]}")
                print("=" * 20)