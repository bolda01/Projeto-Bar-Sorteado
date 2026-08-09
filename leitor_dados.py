import time
import ast
from modelos import Cliente, Mesa

def carregar_dados(nome_arquivo):
    inicio = time.time()
    
    
    # Cria um dicionário com as 6 mesas do bar vazias
    mesas_do_bar = {i: Mesa(i) for i in range(1, 7)}
    
    try:
        with open(nome_arquivo, 'r', encoding='utf-8') as f:
            for linha in f:
                linha = linha.strip()
                if not linha: 
                    continue
                
                dados = linha.split(';')
                
                id_mesa = int(dados[0])
                nome = dados[1]
                valor_gasto = dados[2]
                pedidos = ast.literal_eval(dados[3]) 
                vip = dados[4]

                # Cria o objeto Cliente (repare que tirei o id_mesa daqui)
                novo_cliente = Cliente(nome, valor_gasto, pedidos, vip)
                
                # Guarda o cliente dentro do objeto Mesa correto
                if id_mesa in mesas_do_bar:
                    mesas_do_bar[id_mesa].adicionar_cliente(novo_cliente)
                
    except FileNotFoundError:
        print(f"Erro: O arquivo {nome_arquivo} não foi encontrado.")

    fim = time.time()
    print(f"[Etapa 2] Leitura de '{nome_arquivo}' concluída em {fim - inicio:.5f} segundos.")
    
    # Retorna as mesas prontas para o main.py
    return mesas_do_bar