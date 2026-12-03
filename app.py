import AtivCripto as app
import time
app.criar_tabela()

opcao = 0
while opcao != 3:
    app.menu()
    opcao = int(input("Digite a opção desejada:"))
    if opcao == 1:
        app.cadastrar_conta()
    elif opcao == 2:
        app.exibir_contas()
    elif opcao == 3:
        print("Saindo do programa...")
    else:
        print("Opção inválida. Tente novamente.")
        time.sleep(1)