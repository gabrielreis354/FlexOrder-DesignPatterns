# FlexOrder - Documentação Técnica

Este repositório contém uma refatoração do módulo de checkout original, aplicando os padrões de projeto Strategy, Decorator e Facade para melhorar a coesão, reduzir acoplamento e alinhar o código aos princípios SOLID (especialmente SRP e OCP).

## Visão geral da nova arquitetura orientada a objetos

- Pedido (class `Pedido`): atua como contexto para as estratégias de pagamento e frete. Mantém apenas responsabilidades relacionadas ao pedido (cálculo do valor base e delegação das operações de pagamento/frete).
- Estratégias (`EstrategiaPagamento`, `EstrategiaFrete`): interfaces abstratas que definem contratos para processamento de pagamento e cálculo de frete. Implementações concretas apresentam comportamento intercambiável (ex.: `PagamentoPix`, `PagamentoCredito`, `FreteNormal`, `FreteExpresso`).
- Decorators (`PagamentoDecorator`, `DescontoPixDecorator`, `EmbalagemPresenteDecorator`): permitem adicionar comportamento (descontos, taxas) ao processamento de pagamento de forma dinâmica e encadeada, sem alterar as classes concretas de pagamento.
- Subsistemas separados (`SistemaEstoque`, `GeradorNotaFiscal`, `ProcessadorPagamento`): cada um com responsabilidade única sobre sua área.
- Fachada (`CheckoutFacade`): fornece uma interface de alto nível que orquestra o fluxo de checkout — verificação de estoque, finalização do pedido, registro de transação, atualização de estoque e geração de nota fiscal — mantendo o cliente livre da complexidade.

## Como cada padrão foi utilizado e por que (ligação com SRP/OCP)

1. Strategy (Padrão Comportamental)

   - Onde: `EstrategiaPagamento`, `EstrategiaFrete` e suas implementações.
   - Problema legado: o código original centralizava múltiplos algoritmos (pagamento, frete) em blocos condicionais (if/elif), violando o OCP (para adicionar um novo método de pagamento ou frete era preciso modificar a classe existente) e tornando manutenção perigosa.
   - Como resolveu: Ao extrair algoritmos para classes concretas que implementam uma interface, o `Pedido` simplesmente delega a operação — novas estratégias podem ser adicionadas sem modificar `Pedido` (OCP). Cada classe tem responsabilidade única (SRP): uma classe cuida apenas do cálculo/execução do seu algoritmo.

2. Decorator (Padrão Estrutural)

   - Onde: `PagamentoDecorator`, `DescontoPixDecorator`, `EmbalagemPresenteDecorator`.
   - Problema legado: descontos e taxas estavam misturados na lógica concreta, exigindo alterações diretas para combinar comportamentos (por exemplo: aplicar desconto + taxa). Isso violava o SRP (uma classe fazia cálculo+regras comerciais variadas) e o OCP (mudar combinações exigia editar código existente).
   - Como resolveu: Decorators permitem compor comportamentos em camadas em tempo de execução — por exemplo, um objeto `PagamentoPix` pode ser envolvido por `DescontoPixDecorator` e depois por `EmbalagemPresenteDecorator`. Isso evita ramificações condicionais e permite extender comportamento sem modificar classes existentes (OCP) e mantém responsabilidades separadas (SRP).

3. Facade (Padrão Estrutural)
   - Onde: `CheckoutFacade` encapsulando `SistemaEstoque`, `GeradorNotaFiscal` e `ProcessadorPagamento`.
   - Problema legado: o método monolítico de finalização do pedido expunha e orquestrava muitos passos, deixando clientes acoplados à ordem e detalhes das operações.
   - Como resolveu: A fachada oferece uma API simples (`realizar_checkout`) que coordena as chamadas aos subsistemas. Ela reduz o acoplamento do cliente com a sequência de operações e facilita evolução interna dos subsistemas sem afetar o código cliente (melhora SRP ao mover a orquestração para um componente dedicado).

## Violations corrigidas (resumo)

- SRP: Separação clara entre cálculo de valor/pedido, processamento de pagamento, cálculo de frete, regras de desconto/taxa (decorators), e subsistemas (estoque, nota fiscal, registro de pagamento).
- OCP: Adição de novos métodos de pagamento, regras de desconto ou tipos de frete não requer alteração das classes existentes; basta criar novas implementações das interfaces ou novos decorators.

## Como rodar (exemplo)

1. Assegure que você tem Python 3 instalado.
2. No diretório do projeto, execute:

```powershell
python checkout_refatorado.py
```

Isso executará dois cenários de teste já incluídos no arquivo, mostrando a composição de decorators, uso das estratégias e a fachada orquestrando o checkout.

## Como publicar no GitHub (passos rápidos)

1. Crie um repositório público no GitHub chamado `FlexOrder-DesignPatterns`.
2. No seu diretório local do projeto:

```powershell
git init;
git add .;
git commit -m "Refatoração: Strategy, Decorator, Facade - FlexOrder";
git branch -M main;
git remote add origin https://github.com/<seu-usuario>/FlexOrder-DesignPatterns.git;
git push -u origin main;
```

Substitua `<seu-usuario>` pelo seu usuário GitHub. Se preferir, crie o repositório via GitHub CLI ou a interface web e siga as instruções de push que o próprio GitHub fornece.

## Arquivos principais

- `checkout_refatorado.py` — implementação principal com Strategy, Decorator e Facade e exemplos de execução.

## Observações / Próximos passos sugeridos

- Adicionar testes unitários (pytest) cobrindo combinatórias de decorators e falhas dos subsistemas.
- Extrair subsistemas para módulos separados se o projeto crescer (manter pacotes por responsabilidade).
