PRINCIPIOS SOLID

# SOLID é um conjunto de cinco princípios de desenvolvimento orientado a objetos.

# Letra	Princípio	            Ideia central
# S	    Single Responsibility	Uma responsabilidade por classe
# O	    Open/Closed	            Aberto para extensão, fechado para modificação
# L	    Liskov Substitution	    Classes filhas devem substituir suas classes base
# I	    Interface Segregation	Interfaces específicas, sem métodos desnecessários
# D	    Dependency Inversion	Depender de abstrações, não de implementações concretas

# -------------------------------------------------------------------------------------------------------------------------------------------------

# S:Single Responsibility Principle (SRP)

# Uma classe deve ter uma única responsabilidade, ou seja, um único motivo principal para precisar ser modificada.

class Produto:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco

    def calcular_desconto(self):
        return self.preco * 0.9

    def salvar_no_banco(self):
        # Código para salvar no banco
        pass

    def enviar_email(self):
        # Código para enviar email
        pass

# -------------------------------------------------------------------------------------------------------------------------------------------------

# Usando o principio:
class Produto:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco


class DescontoService:
    def calcular(self, produto):
        return produto.preco * 0.9


class ProdutoRepository:
    def salvar(self, produto):
        # Código para salvar no banco
        pass


class EmailService:
    def enviar(self, mensagem):
        # Código para enviar email
        pass

# -------------------------------------------------------------------------------------------------------------------------------------------------

# O: Open/Closed Principle (OCP)
# Aberto para extensão, fechado para modificação. Esse princípio diz que devemos conseguir adicionar novos comportamentos ao sistema sem precisar modificar constantemente o código que já funciona.

# -------------------------------------------------------------------------------------------------------------------------------------------------

# Usando um sistema de pagamentos de exemplo:
class Pagamento:
    def processar(self, tipo, valor):
        if tipo == "cartao":
            print(f"Pagamento de R$ {valor} no cartão")

# Até aqui funciona, mas se colocarmos o "pix"?

class Pagamento:
    def processar(self, tipo, valor):
        if tipo == "cartao":
            print("Pagamento no cartão")

        elif tipo == "pix":
            print("Pagamento via Pix")

# Mas e se depois o boleto, paypal ou qualquer outra operação? A classe vai cada vez aumentando condições e precisa ser modificada a cada nova modalidade.

# -------------------------------------------------------------------------------------------------------------------------------------------------

# uma abordagem melhor seria:
class Pagamento:
    def processar(self, valor):
        pass


class PagamentoCartao(Pagamento):
    def processar(self, valor):
        print(f"Cartão: R$ {valor}")


class PagamentoPix(Pagamento):
    def processar(self, valor):
        print(f"Pix: R$ {valor}")


class PagamentoBoleto(Pagamento):
    def processar(self, valor):
        print(f"Boleto: R$ {valor}")

# Agora cada modalidade tem sua propria implementação, para adicionar mais uma basta criar outra classe. O sistema pode crescer atraves de novas implementações, preservando o comportamento das estruturas existentes.
# OBS: O OCP não proibe alterações no codigo. Ele busca evitar que toda nova funcionalidade exija modificar componentes estáveis. 

# -------------------------------------------------------------------------------------------------------------------------------------------------

# L: Liskov Substitution Principle (LSP)

# Uma classe filha deve poder substituir sua classe pai sem quebrar o funcionamento esperado do sistema.
# Vamos usar um exemplo de sistema de produtos.

# -------------------------------------------------------------------------------------------------------------------------------------------------

# Imagine uma classe principal:
class Produto:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco

    def calcular_preco(self):
        return self.preco

# Agora criamos uma classe filha:
class ProdutoComDesconto(Produto):
    def calcular_preco(self):
        return self.preco * 0.9

# Observe:
# - Produto retorna o preço original.
# - ProdutoComDesconto retorna o preço com desconto.
# Ambas podem ser utilizadas onde esperamos um objeto Produto.

produtos = [
    Produto("Notebook", 3500),
    ProdutoComDesconto("Mouse", 100)
]

for produto in produtos:
    print(produto.calcular_preco())

# A classe filha mantém o comportamento esperado do método calcular_preco(): retornar um preço válido.

# -------------------------------------------------------------------------------------------------------------------------------------------------

# Quando o LSP é violado?
# Imagine que criamos uma classe filha que altera completamente o comportamento esperado:

class ProdutoGratuito(Produto):
    def calcular_preco(self):
        raise Exception("Não é possível calcular o preço!")

# Agora temos um problema.

# Se alguma parte do sistema espera receber um Produto, mas recebe ProdutoGratuito, o programa pode quebrar quando tentar calcular o preço.
# A classe filha não está respeitando o contrato estabelecido pela classe pai.
# Guarde esta ideia: Herança não significa apenas aproveitar código de outra classe. Uma classe filha precisa preservar o comportamento esperado da classe base.

# -------------------------------------------------------------------------------------------------------------------------------------------------

# I: Interface Segregation Principle (ISP)

# Esse princípio diz que uma classe não deve ser obrigada a implementar métodos que não utiliza.
# Vamos imaginar um sistema de equipamentos de escritório.

# -------------------------------------------------------------------------------------------------------------------------------------------------

# Temos uma classe que representa uma impressora:
class Equipamento:
    def imprimir(self):
        pass

    def digitalizar(self):
        pass

    def enviar_fax(self):
        pass

# -------------------------------------------------------------------------------------------------------------------------------------------------

# Agora imagine que criamos uma impressora simples:
class ImpressoraSimples(Equipamento):
    def imprimir(self):
        print("Imprimindo documento")

    def digitalizar(self):
        pass

    def enviar_fax(self):
        pass

# Nossa impressora simples não digitaliza nem envia fax. Estamos obrigando a classe a implementar funcionalidades que não fazem parte de sua responsabilidade.
# Isso cria dependências desnecessárias.

# Resolvendo esse B.O...

class Imprimivel:
    def imprimir(self):
        pass

class Digitalizavel:
    def digitalizar(self):
        pass

class EnviavelFax:
    def enviar_fax(self):
        pass

# Agora cada equipamento implementa somente o que precisa:

class ImpressoraSimples(Imprimivel):
    def imprimir(self):
        print("Imprimindo documento")


class Multifuncional(Imprimivel, Digitalizavel, EnviavelFax):
    def imprimir(self):
        print("Imprimindo documento")

    def digitalizar(self):
        print("Digitalizando documento")

    def enviar_fax(self):
        print("Enviando fax")

# Ideia central do ISP:
# É melhor ter várias interfaces pequenas e específicas do que uma interface enorme obrigando todas as classes a implementar funcionalidades desnecessárias.

# -------------------------------------------------------------------------------------------------------------------------------------------------

# D: Dependency Inversion Principle (DIP)

# Esse princípio diz que módulos de alto nível não devem depender diretamente de módulos de baixo nível. Ambos devem depender de abstrações.
# Imagine nosso sistema de produtos.

# -------------------------------------------------------------------------------------------------------------------------------------------------

# Temos um serviço responsável por listar produtos:

class ProdutoService:
    def __init__(self):
        self.repository = ProdutoRepository()

    def listar_produtos(self):
        return self.repository.listar_todos()

# E um repositório:

class ProdutoRepository:
    def listar_todos(self):
        print("Buscando produtos no SQL Server")

# O ProdutoService depende diretamente de ProdutoRepository. Se amanhã quisermos trocar SQL Server por PostgreSQL ou utilizar uma API externa, podemos precisar modificar o serviço.
# Isso cria um acoplamento entre as classes. Podemos criar uma abstração que define o comportamento esperado.

# -------------------------------------------------------------------------------------------------------------------------------------------------

# No Python, podemos utilizar ABC:
from abc import ABC, abstractmethod

class ProdutoRepositoryInterface(ABC):

    @abstractmethod
    def listar_todos(self):
        pass

# Agora criamos implementações concretas:

class SQLServerRepository(ProdutoRepositoryInterface):

    def listar_todos(self):
        print("Buscando produtos no SQL Server")


class PostgreSQLRepository(ProdutoRepositoryInterface):

    def listar_todos(self):
        print("Buscando produtos no PostgreSQL")

# E nosso serviço passa a receber uma dependência:

class ProdutoService:

    def __init__(self, repository):
        self.repository = repository

    def listar_produtos(self):
        return self.repository.listar_todos()

# como utilizamos:

repository = SQLServerRepository()
service = ProdutoService(repository)
service.listar_produtos()

# Se quisermos trocar o banco:

repository = PostgreSQLRepository()
service = ProdutoService(repository)
service.listar_produtos()

# O ProdutoService não precisa saber qual banco está sendo utilizado. Ele só precisa receber algo que cumpra o contrato esperado. Isso é inversão de dependência.

# -------------------------------------------------------------------------------------------------------------------------------------------------

# O que é Injeção de Dependência?

# Outro conceito importante: Dependency Injection (DI). É quando uma classe recebe suas dependências de fora, em vez de criá-las internamente.

# No exemplo:
service = ProdutoService(repository)

# Estamos injetando o repositório no serviço. DIP é um princípio de arquitetura. DI é uma técnica que pode ajudar a implementá-lo.

# -------------------------------------------------------------------------------------------------------------------------------------------------

# Conexão com nosso projeto Flask:
# Atualmente, nosso produto_service.py importa diretamente listar_todos do repositório.
# Isso funciona perfeitamente para nosso exercício, mas cria uma dependência concreta.
# Em uma arquitetura mais robusta, poderíamos utilizar uma abstração e injetar a implementação do repositório no serviço.