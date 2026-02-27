# PROGRAMA INTEGRADO - CALCULADORA DE PAGAMENTO E IMC
# Autor: Assistente Python
# Descrição: Programa que oferece duas funcionalidades:
# 1. Cálculo de pagamento com diferentes condições
# 2. Cálculo de IMC (Índice de Massa Corporal)

def calcular_pagamento():
    """Função para calcular o valor a ser pago por um produto"""
    print("\n" + "=" * 60)
    print("CALCULADORA DE CONDIÇÕES DE PAGAMENTO")
    print("=" * 60)
    
    # Entrada do preço normal do produto
    while True:
        try:
            preco_normal = float(input("Digite o preço normal do produto: R$ "))
            if preco_normal <= 0:
                print("Por favor, digite um valor positivo.")
                continue
            break
        except ValueError:
            print("Por favor, digite um número válido.")
    
    # Exibição das opções de pagamento
    print("\n" + "=" * 60)
    print("CONDIÇÕES DE PAGAMENTO:")
    print("1 - À vista em dinheiro ou cheque (10% de desconto)")
    print("2 - À vista no cartão de crédito (15% de desconto)")
    print("3 - Em duas vezes (preço normal sem juros)")
    print("4 - Em duas vezes (preço normal + 10% de juros)")
    print("=" * 60)
    
    # Entrada da condição de pagamento
    while True:
        try:
            condicao = int(input("Digite o código da condição de pagamento (1-4): "))
            if condicao < 1 or condicao > 4:
                print("Por favor, digite um código válido (1 a 4).")
                continue
            break
        except ValueError:
            print("Por favor, digite um número válido.")
    
    # Cálculo do valor final de acordo com a condição escolhida
    print("\n" + "-" * 60)
    if condicao == 1:
        # À vista em dinheiro ou cheque - 10% de desconto
        valor_final = preco_normal * 0.9 # 10% de desconto
        print(f"Condição escolhida: À vista no cartão de crédito (15% de desconto)")
        print(f"Preço original: R$ {preco_normal:.2f}")
        print(f"Desconto: R$ {preco_normal * 0.15:.2f}")
        print(f"Valor final a pagar: R$ {valor_final}")
    elif condicao == 2:
        # À vista no cartão de crédito - 15% de desconto
        valor_final = preco_normal * 0.85 #15% de desconto
        print(f"Condição escolhida: À vista no cartão de crédito (15% de desconto)")
        print(f"Preço original: R$ {preco_normal:.2f}")
        print(f"Desconto: R$ {preco_normal * 0.15:.2f}")
        print(f"Valor final a pagar: R$ {valor_final:.2f}")
    elif condicao == 3: