# LER TAREFA.MD PARA INSTRUÇÕES

class EstrategiaPagamento:
    def processar_pagamento(self, valor_final):
        """Interface para processamento de pagamento."""
        raise NotImplementedError("Este método deve ser implementado pelas subclasses.")
      
class EstrategiaFrete:
    def calcular_frete(self, valor_com_desconto):
        """Interface para cálculo de frete."""
        raise NotImplementedError("Este método deve ser implementado pelas subclasses.")

class PagamentoPix(EstrategiaPagamento):
    def processar_pagamento(self, valor_final):
        print(f"Processando pagamento de R${valor_final} via Pix.")
        return valor_final

class PagamentoCredito(EstrategiaPagamento):
    def processar_pagamento(self, valor_final):
        print(f"Processando pagamento de R${valor_final} via Cartão de Crédito.")
        return valor_final  # Sem desconto

class FreteNormal(EstrategiaFrete):
    def calcular_frete(self, valor_com_desconto):
        custo_frete = valor_com_desconto * 0.05
        print(f"Frete Normal: R${custo_frete:.2f}")
        return custo_frete
      
class FreteExpresso(EstrategiaFrete):
    def calcular_frete(self, valor_com_desconto):
        custo_frete = valor_com_desconto * 0.10 + 15.00  # Taxa extra
        print(f"Frete Expresso (com taxa): R${custo_frete:.2f}")
        return custo_frete

class PagamentoDecorator(EstrategiaPagamento):
    def __init__(self, pagamento: EstrategiaPagamento):
        self._pagamento = pagamento
    
    def processar_pagamento(self, valor):
        return self._pagamento.processar_pagamento(valor)

class EmbalagemPresenteDecorator(PagamentoDecorator):
    def processar_pagamento(self, valor):
        print("Adicionando taxa de embalagem para presente: R$5.00")
        valor_com_taxa = valor + 5.00
        return super().processar_pagamento(valor_com_taxa)
    
class DescontoPixDecorator(PagamentoDecorator):
    def processar_pagamento(self, valor):
        print("Aplicando 5% de desconto PIX.")
        valor_com_desconto = valor * 0.95
        return super().processar_pagamento(valor_com_desconto)

class Pedido:
    def __init__(self, itens, metodo_pagamento: EstrategiaPagamento, tipo_frete: EstrategiaFrete):
        """Inicializa o pedido com itens, método de pagamento e tipo de frete.

        Args:
            itens (list): A lista de itens do pedido.
            metodo_pagamento (EstrategiaPagamento): A estratégia de pagamento já decorada se necessário.
            tipo_frete (EstrategiaFrete): A estratégia de frete.
        """
        self.itens = itens
        self.metodo_pagamento = metodo_pagamento
        self.tipo_frete = tipo_frete
        self.valor_base = sum(item['valor'] for item in itens)
    
    def calcular_frete(self, valor_frete):
        return self.tipo_frete.calcular_frete(valor_frete)

    def finalizar_pedido(self):
        # Processa o pagamento com todos os decorators já aplicados
        valor_final = self.metodo_pagamento.processar_pagamento(self.valor_base)
        # Calcula o frete sobre o valor após os decorators
        custo_frete = self.calcular_frete(valor_final)
        valor_total = valor_final + custo_frete
        print(f"Valor total do pedido: R${valor_total:.2f}")
        return valor_total

class SistemaEstoque:
    def verificar_disponibilidade(self, itens):
        print("Verificando disponibilidade dos itens...")
        for item in itens:
            print(f"   -> Item {item['nome']} está disponível")
        return True

    def atualizar_estoque(self, itens):
        print("Atualizando estoque...")
        for item in itens:
            print(f"   -> Item {item['nome']} atualizado no estoque.")
        return True

class GeradorNotaFiscal:
    def gerar_nota_fiscal(self, pedido, valor_total):
        print(f"Gerando nota fiscal...")
        print(f"   -> Valor total: R${valor_total:.2f}")
        print("   -> Nota fiscal gerada com sucesso!")
        return True

class ProcessadorPagamento:
    def registrar_transacao(self, pedido, valor_total):
        print(f"Registrando transação no valor de R${valor_total:.2f}")
        return True

class CheckoutFacade:
    """
    Fachada que simplifica o processo de checkout coordenando todos os subsistemas.
    Fornece uma interface única para o cliente realizar todo o processo de compra.
    """
    def __init__(self):
        self.sistema_estoque = SistemaEstoque()
        self.gerador_nota = GeradorNotaFiscal()
        self.processador_pagamento = ProcessadorPagamento()

    def realizar_checkout(self, pedido: Pedido) -> bool:
        """
        Orquestra todo o processo de checkout de forma simplificada.
        Retorna True se o checkout foi bem sucedido, False caso contrário.
        """
        print("\n=== Iniciando Processo de Checkout ===")
        
        # 1. Verificar disponibilidade no estoque
        if not self.sistema_estoque.verificar_disponibilidade(pedido.itens):
            print("❌ Erro: Itens indisponíveis no estoque")
            return False

        # 2. Processar pedido e calcular valor final
        try:
            valor_total = pedido.finalizar_pedido()
        except Exception as e:
            print(f"❌ Erro ao processar pedido: {e}")
            return False

        # 3. Processar pagamento
        if not self.processador_pagamento.registrar_transacao(pedido, valor_total):
            print("❌ Erro: Falha no processamento do pagamento")
            return False

        # 4. Atualizar estoque
        if not self.sistema_estoque.atualizar_estoque(pedido.itens):
            print("❌ Erro: Falha ao atualizar estoque")
            return False

        # 5. Gerar nota fiscal
        if not self.gerador_nota.gerar_nota_fiscal(pedido, valor_total):
            print("⚠️ Aviso: Falha ao gerar nota fiscal")
            # Não retornamos False aqui pois a compra já foi realizada

        print("\n✅ Checkout realizado com sucesso!")
        return True

# Exemplo de uso
if __name__ == "__main__":
    # Criando o Facade
    checkout_facade = CheckoutFacade()

    # Cenário 1: Pedido com PIX + Desconto PIX + Embalagem Presente
    itens_pedido1 = [
        {'nome': 'Capa da Invisibilidade', 'valor': 150.0},
        {'nome': 'Poção de Voo', 'valor': 80.0}
    ]
    # Construindo a cadeia de decorators
    pagamento_base = PagamentoPix()
    pagamento_com_desconto = DescontoPixDecorator(pagamento_base)
    pagamento_completo = EmbalagemPresenteDecorator(pagamento_com_desconto)

    pedido1 = Pedido(
        itens=itens_pedido1,
        metodo_pagamento=pagamento_completo,
        tipo_frete=FreteNormal()
    )
    print("\n=== Teste Cenário 1 ===")
    checkout_facade.realizar_checkout(pedido1)

    # Cenário 2: Pedido com Cartão de Crédito + Embalagem Presente
    itens_pedido2 = [
        {'nome': 'Cristal Mágico', 'valor': 600.0}
    ]
    # Construindo a cadeia de decorators
    pagamento_base = PagamentoCredito()
    pagamento_com_presente = EmbalagemPresenteDecorator(pagamento_base)

    pedido2 = Pedido(
        itens=itens_pedido2,
        metodo_pagamento=pagamento_com_presente,
        tipo_frete=FreteExpresso()
    )
    print("\n=== Teste Cenário 2 ===")
    checkout_facade.realizar_checkout(pedido2)