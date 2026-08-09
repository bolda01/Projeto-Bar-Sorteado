#Observação mudar qual arquivo quer ler na linha 150 (dados_gigantes, dados_grandes, dados_medio ou dados_pequenos)

import time
import random
from leitor_dados import carregar_dados
from modelos import Cliente, Mesa

# O Dicionário de preços
CARDAPIO = {
    1: {"nome": "Whisky", "preco": 25.50},
    2: {"nome": "Cerveja", "preco": 12.00},
    3: {"nome": "Refrigerante", "preco": 6.00},
    4: {"nome": "Suco", "preco": 8.00},
    5: {"nome": "Petisco de Carne", "preco": 45.00}
}

def adicionar_cliente(mesas):
    nome = input("Nome do cliente: ")
    try:
        id_mesa = int(input("Mesa (1-6): "))
        if id_mesa in mesas:
            print("\nDeseja registrar o primeiro pedido agora?")
            for chave, item in CARDAPIO.items():
                print(f"{chave} - {item['nome']} (R${item['preco']:.2f})")
            print("0 - Nenhum pedido (Apenas sentar)")
            
            escolha_texto = input("Escolha uma opção (0 a 5): ")
            
            #Liga o cronometro
            inicio = time.time() 
            
            novo_cliente = Cliente(nome, 0.0, [], "Nao")
            
            try:
                escolha = int(escolha_texto)
                if escolha in CARDAPIO:
                    item = CARDAPIO[escolha]
                    novo_cliente.pedidos.append(item['nome'])
                    novo_cliente.valor_gasto += item['preco']
                    print(f"Pedido de '{item['nome']}' anotado!")
                elif escolha != 0:
                    print("Opção inválida. Cliente acomodado sem pedidos iniciais.")
            except ValueError:
                print("Entrada inválida. Cliente acomodado sem pedidos iniciais.")

            mesas[id_mesa].adicionar_cliente(novo_cliente)
            
            #Finaliza o crnômetro
            tempo_execucao = time.time() - inicio
            
            print(f"Cliente {nome} adicionado com sucesso à Mesa {id_mesa}!")
            print(f"[Tempo Adição: {tempo_execucao:.6f}s]")
            
        else:
            print("Número de mesa inválido (Escolha de 1 a 6).")
    except ValueError:
        print("Entrada inválida para o número da mesa.")


def buscar_cliente(mesas):
    inicio = time.time()
    nome_busca = input("Digite o nome para buscar: ").lower()
    encontrado = False
    
    for id_mesa, mesa in mesas.items():
        for c in mesa.clientes:
            if c.nome.lower() == nome_busca:
                print(f"Encontrado na Mesa {id_mesa}:")
                print(c)
                encontrado = True
                
    if not encontrado:
        print("Cliente não encontrado em nenhuma mesa.")
    print(f"[Tempo Busca: {time.time() - inicio:.6f}s]")

def remover_cliente(mesas):
    inicio = time.time()
    nome_remover = input("Digite o nome do cliente a remover: ").lower()
    removido = False
    
    for id_mesa, mesa in mesas.items():
        tamanho_original = len(mesa.clientes)
        mesa.clientes = [c for c in mesa.clientes if c.nome.lower() != nome_remover]
        if len(mesa.clientes) < tamanho_original:
            removido = True
            print(f"Cliente removido da Mesa {id_mesa}.")
            
    if not removido:
        print("Cliente não encontrado.")
    print(f"[Tempo Remoção: {time.time() - inicio:.6f}s]")

def realizar_sorteio(mesas):
    inicio = time.time()
    
    todos_clientes = []
    for mesa in mesas.values():
        todos_clientes.extend(mesa.clientes)
        
    if not todos_clientes:
        print("Nenhum cliente no bar para participar do sorteio!")
        return

    sorteado = random.choice(todos_clientes)
    
    id_mesa_sorteado = None
    for id_m, m in mesas.items():
        if sorteado in m.clientes:
            id_mesa_sorteado = id_m
            break

    print(f"\nSORTEIO! O cliente {sorteado.nome} (Mesa {id_mesa_sorteado}) ganhou 3 pedidos!")
    
    escolhas = random.choices(list(CARDAPIO.values()), k=3)
    mais_caro = max(escolhas, key=lambda x: x['preco'])

    nomes_pedidos = [e['nome'] for e in escolhas]
    print(f"Pedidos escolhidos: {nomes_pedidos}")
    print(f"Valor cobrado (apenas o mais caro): {mais_caro['nome']} - R${mais_caro['preco']:.2f}")

    sorteado.pedidos.extend(nomes_pedidos)
    sorteado.valor_gasto += mais_caro['preco']
    print(f"[Tempo Sorteio: {time.time() - inicio:.6f}s]\n")

def fechar_bar_e_salvar(mesas, nome_novo_arquivo="estado_final_bar.txt"):
    inicio = time.time()
    
    with open(nome_novo_arquivo, 'w', encoding='utf-8') as f:
        for id_mesa, mesa in mesas.items():
            for c in mesa.clientes:
                linha = f"{id_mesa};{c.nome};{c.valor_gasto:.2f};{c.pedidos};{c.vip}\n"
                f.write(linha)
                
    print("\n=== FATURAMENTO FINAL DO ESTABELECIMENTO ===")
    total_geral = 0
    for id_mesa, mesa in mesas.items():
        print(mesa)
        for c in mesa.clientes:
            print(c)
        total_geral += mesa.valor_total_mesa()
        
    print(f"\nFATURAMENTO TOTAL DO BAR: R${total_geral:.2f}")
    print(f"Estado salvo com sucesso no arquivo: '{nome_novo_arquivo}'.")
    print(f"[Tempo Salvamento: {time.time() - inicio:.6f}s]")

def main():
    print("--- Inicializando o Sistema do Bar da Sorte ---")
    
    #Inserir o arquivo que foi usado para teste
    print("\nIniciando o Menu Interativo (carregando dados)...")
    mesas_ativas = carregar_dados('dados_medios.txt')

    while True:
        print("\n--- MENU DO GARÇOM ---")
        print("1. Adicionar Novo Cliente")
        print("2. Buscar Cliente")
        print("3. Remover Cliente")
        print("4. Realizar Sorteio da Rodada")
        print("5. Fechar Bar, Exibir Contas e Salvar (Sair)")
        opcao = input("Escolha uma opção: ")

        if opcao == '1':
            adicionar_cliente(mesas_ativas)
        elif opcao == '2':
            buscar_cliente(mesas_ativas)
        elif opcao == '3':
            remover_cliente(mesas_ativas)
        elif opcao == '4':
            realizar_sorteio(mesas_ativas)
        elif opcao == '5':
            fechar_bar_e_salvar(mesas_ativas)
            break
        else:
            print("Opção inválida.")

if __name__ == '__main__':
    main()