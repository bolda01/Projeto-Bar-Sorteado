import random
import time

# Lista de nomes para popular a matriz
NOMES = ["Artur", "Israel", "Maria", "João", "Lucas", "Ana", "Pedro", "Julia", "Matheus", "Pedro Prata", "Henrique", "Enzo do nevou", "Enzo sem nevou"]
ITENS = ["Whisky", "Cerveja", "Refrigerante", "Suco", "Petisco"]

def gerar_arquivo(nome_arquivo, qtd_linhas):
    inicio = time.time() # Inicia o cronômetro da Etapa 1
    
    #Adiciona os itens no arquivo .txt
    with open(nome_arquivo, 'w', encoding='utf-8') as f:
        for _ in range(qtd_linhas):
            id_mesa = random.randint(1, 6)
            nome = random.choice(NOMES)
            gasto = round(random.uniform(0.0, 150.0), 2)
            qtd_pedidos = random.randint(0, 3)
            pedidos = [random.choice(ITENS) for _ in range(qtd_pedidos)]
            vip = random.choice(["Sim", "Nao"])

            # Formato matricial de 5 colunas separadas por ponto e vírgula
            linha = f"{id_mesa};{nome};{gasto};{pedidos};{vip}\n"
            f.write(linha)

    fim = time.time() # Para o cronômetro
    tempo_total = fim - inicio
    print(f"[Etapa 1] Arquivo '{nome_arquivo}' ({qtd_linhas} linhas) gerado em {tempo_total:.5f} segundos.")

if __name__ == '__main__':
    print("INICIANDO A GERAÇÃO DOS 4 ARQUIVOS MATRICIAIS")
    
    # 1. Arquivo Pequeno (Tempo: Milissegundos)
    gerar_arquivo('dados_pequenos.txt', 1000)
    
    # 2. Arquivo Médio (Tempo: Fração de segundo)
    gerar_arquivo('dados_medios.txt', 50000)
    
    # 3. Arquivo Grande (Tempo: Próximo a 1 segundo)
    gerar_arquivo('dados_grandes.txt', 500000)
    
    # 4. Arquivo Gigante (Tempo: Alguns segundos)
    gerar_arquivo('dados_gigantes.txt', 3000000)
    
    print("TODOS OS ARQUIVOS FORAM GERADOS COM SUCESSO")