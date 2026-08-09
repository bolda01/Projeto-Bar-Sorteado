class Cliente:
    #Funcao para registrar informacoes do cliente
    def __init__(self, nome, valor_gasto, pedidos, vip):
        self.nome = str(nome)
        self.valor_gasto = float(valor_gasto)
        self.pedidos = pedidos if isinstance(pedidos, list) else []
        self.vip = str(vip)

    #Aqui muda o metodo de visualizacao para string
    def __str__(self):
        return f"   ↳ {self.nome} (VIP: {self.vip}) | Gasto: R${self.valor_gasto:.2f} | Pedidos: {self.pedidos}"


class Mesa:
    def __init__(self, id_mesa):
        #caraqteristicas da mesa, como o id e a lista de clientes
        self.id_mesa = int(id_mesa)
        self.clientes = []  # Lista que guardará os objetos Cliente

    def adicionar_cliente(self, cliente):
        #Adiciona um cliente à mesa, recebendo um objeto Cliente como parâmetro
        self.clientes.append(cliente)

    def valor_total_mesa(self):
        # Soma o gasto de todos os clientes sentados nesta mesa
        return sum(cliente.valor_gasto for cliente in self.clientes)

    def __str__(self):
        return f"\n[ Mesa {self.id_mesa} ] - Total da Conta: R${self.valor_total_mesa():.2f}"