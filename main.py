## Integrantes
# Manuela de Lima Ramos - RM572956
# Lena Halawi - RM572258
# Lyvia Correa de Amorim - RM569851
# Yasmin Souza Silva Martins - RM572102

meta_pontos = 100
pontos_quase = 80
pontos_credito = 120


def mostrar_menu():
    print("\n============================================")
    print("""        
        ░█▀▀▀█ █▀▀█ █──█ █── ░█─░█ █▀▀█ 
        ─▀▀▀▄▄ █──█ █──█ █── ░█─░█ █──█ 
        ░█▄▄▄█ ▀▀▀▀ ─▀▀▀ ▀▀▀ ─▀▄▄▀ █▀▀▀    
          """)
    print("============== BEM-VINDO(A) =================")
    print("1 - Calcular pontos de uma ação sustentável")
    print("2 - Converter pontos em créditos")
    print("3 - Ver mensagem do avatar")
    print("4 - Sair do menu")
    print("======================================")


def calcular_pontuacao_acao(tipo_acao, quantidade):
    tipo_acao = tipo_acao.lower().strip()

    if tipo_acao == "reciclagem":
        pontos_por_acao = 15
    elif tipo_acao == "bicicleta":
        pontos_por_acao = 20
    else:
        pontos_por_acao = 10

    total = pontos_por_acao * quantidade

    if total > meta_pontos:
        total = meta_pontos

    return total


def converter_pontos_em_credito(pontos):
    creditos = pontos // pontos_credito
    saldo_restante = pontos % pontos_credito
    return creditos, saldo_restante


def gerar_mensagem(nome, nivel, pontos):
    pontos_para_meta = meta_pontos - pontos

    if pontos >= meta_pontos:
        mensagem = (
            f"Parabéns, {nome}! Você completou a meta de {meta_pontos} "
            f"pontos no nível {nivel}. Sua missão sustentável foi concluída!"
        )
    elif pontos >= pontos_quase:
        mensagem = (
            f"Muito bem, {nome}! Você está no nível {nivel} e já fez "
            f"{pontos} pontos. Faltam só {pontos_para_meta} pontos para "
            f"completar a meta de {meta_pontos}."
        )
    else:
        pontos_para_quase_la = pontos_quase - pontos
        mensagem = (
            f"Vamos lá, {nome}! Você está no nível {nivel} com {pontos} "
            f"pontos. Faltam {pontos_para_quase_la} pontos para chegar no "
            f"destaque ({pontos_quase} pontos) e {pontos_para_meta} para "
            f"completar a meta."
        )

    return mensagem


def main():
    opcao = 0

    while opcao != 4:
        mostrar_menu()
        opcao = int(input("Escolha uma opção: "))

        if opcao == 1:
            tipo = input("Digite o tipo de ação (ex: reciclagem, bicicleta...): ")
            quantidade = int(input("Digite a quantidade: "))
            pontos = calcular_pontuacao_acao(tipo, quantidade)
            print(f"\nPontuação da ação: {pontos} de {meta_pontos} pontos")
            print("A meta por ação tem limite de 100 pontos para manter o desafio equilibrado.")

        elif opcao == 2:
            pontos = int(input("Digite a quantidade de pontos: "))
            creditos, saldo = converter_pontos_em_credito(pontos)
            print(f"\nVocê recebeu {creditos} crédito(s).")
            print(f"Saldo restante: {saldo} ponto(s).")
            print(f"Cada crédito precisa de {pontos_credito} pontos.")

        elif opcao == 3:
            nome = input("Digite o nome: ")
            nivel = int(input("Digite o nível: "))
            pontos = int(input("Digite os pontos: "))
            mensagem = gerar_mensagem(nome, nivel, pontos)
            print("\n" + mensagem)

        elif opcao == 4:
            print("\nTarefa encerrada Até a próxima missão!")

        else:
            print("\nOpção inválida! Escolha uma opção de 1 a 4.")


main()