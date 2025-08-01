def buscar(li, chave):
    for indice, elem in enumerate(li):
        if elem == chave:
            return indice
    return -1

def obter_lista_do_usuario():
    li = []
    while True:
        valor = input("Digite um valor para adicionar à lista (ou deixe em branco para parar): ")
        if valor == "":
            break
        try:
            valor_int = int(valor)
            li.append(valor_int)
        except ValueError:
            print("Por favor, digite um número válido.")
    return li

def obter_chave_do_usuario(li):
    if not li:
        print("A lista está vazia. Não há valores para buscar.")
        return

    chave = input("Digite o valor que deseja buscar na lista: ")
    try:
        chave_int = int(chave)
        indice = buscar(li, chave_int)
        if indice != -1:
            print(f"A chave {chave_int} está no índice {indice} na lista.")
        else:
            print(f"A chave {chave_int} não foi encontrada na lista.")
    except ValueError:
        print("Por favor, digite um número válido para a busca.")

def main():
    print("MENU:")
    print("1. Adicionar uma lista")
    print("2. Buscar chave")
    print("3. Sair")

    while True:
        opc = input("Escolha uma opção: ")

        try:
            opc = int(opc)  # Converter entrada para inteiro
        except ValueError:
            print("Por favor, digite um número válido para a opção.")
            continue

        if opc == 1:
            lista = obter_lista_do_usuario()
        elif opc == 2:
            if 'lista' in locals():
                obter_chave_do_usuario(lista)
            else:
                print("Por favor, crie uma lista primeiro (opção 1).")
        elif opc == 3:
            print("Saindo do programa. Até logo!")
            break
        else:
            print("Opção inválida. Por favor, escolha uma opção válida.")

# Executar o menu principal
if __name__ == "__main__":
    main()
