# -*- coding: utf-8 -*-

def main():
    """
    Função principal que executa o sistema bancário.
    """

    # Menu de opções para o usuário.
    menu = """
    ================ MENU ================
    [d]\tDepositar
    [s]\tSacar
    [e]\tExtrato
    [q]\tSair
    => """

    # Variáveis para armazenar o estado da conta.
    saldo = 0
    limite = 500  # Limite de valor por saque.
    extrato = ""  # String para armazenar o histórico de transações.
    numero_saques = 0
    LIMITE_SAQUES = 3  # Constante para o número máximo de saques diários.

    # Loop principal do programa.
    while True:
        # Exibe o menu e solicita a opção do usuário.
        opcao = input(menu)

        # --- Operação de Depósito ---
        if opcao == "d":
            print("---------- Depósito ----------")
            try:
                # Solicita o valor do depósito.
                valor_deposito = float(input("Informe o valor do depósito: R$ "))

                if valor_deposito > 0:
                    # Atualiza o saldo.
                    saldo += valor_deposito
                    # Adiciona a transação ao extrato.
                    extrato += f"Depósito:\t+ R$ {valor_deposito:.2f}\n"
                    print("\n=== Depósito realizado com sucesso! ===")
                else:
                    print("\n@@@ Operação falhou! O valor informado é inválido. Tente novamente. @@@")

            except ValueError:
                print("\n@@@ Operação falhou! Por favor, insira um valor numérico. @@@")

        # --- Operação de Saque ---
        elif opcao == "s":
            print("---------- Saque ----------")
            try:
                # Solicita o valor do saque.
                valor_saque = float(input("Informe o valor do saque: R$ "))

                # Verifica se o número de saques diários foi excedido.
                excedeu_saques = numero_saques >= LIMITE_SAQUES
                # Verifica se o valor do saque excede o limite por operação.
                excedeu_limite = valor_saque > limite
                # Verifica se há saldo suficiente para o saque.
                excedeu_saldo = valor_saque > saldo

                if excedeu_saques:
                    print("\n@@@ Operação falhou! Você excedeu o número máximo de saques diários. @@@")

                elif excedeu_limite:
                    print(f"\n@@@ Operação falhou! O valor do saque excede o limite de R$ {limite:.2f} por operação. @@@")

                elif excedeu_saldo:
                    print("\n@@@ Operação falhou! Você não tem saldo suficiente. @@@")
                
                elif valor_saque > 0:
                     # Atualiza o saldo.
                    saldo -= valor_saque
                    # Adiciona a transação ao extrato.
                    extrato += f"Saque:\t\t- R$ {valor_saque:.2f}\n"
                    # Incrementa o contador de saques.
                    numero_saques += 1
                    print("\n=== Saque realizado com sucesso! ===")

                else:
                    print("\n@@@ Operação falhou! O valor informado é inválido. @@@")

            except ValueError:
                print("\n@@@ Operação falhou! Por favor, insira um valor numérico. @@@")

        # --- Operação de Extrato ---
        elif opcao == "e":
            print("\n================ EXTRATO ================")
            # Verifica se houve movimentações.
            if not extrato:
                print("Não foram realizadas movimentações.")
            else:
                print(extrato)
            # Exibe o saldo final formatado.
            print(f"\nSaldo:\t\t  R$ {saldo:.2f}")
            print("==========================================")
        
        # --- Sair do Sistema ---
        elif opcao == "q":
            print("\nObrigado por usar nosso sistema. Até logo!\n")
            break # Encerra o loop e o programa.

        # --- Opção Inválida ---
        else:
            print("\n@@@ Operação inválida, por favor selecione novamente a operação desejada. @@@")


# Ponto de entrada do script.
if __name__ == "__main__":
    main()
