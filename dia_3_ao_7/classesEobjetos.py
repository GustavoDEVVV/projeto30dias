CLASSES

# Uma classe funciona como um modelo, uma estrutura que define quais dados e comportamentos seus objetos terão.

class Usuario:
    pass

# Aqui criamos uma classe chamada Usuario.
# O pass significa que não queremos executar nada dentro dela por enquanto. É apenas uma estrutura vazia.

OBJETOS

# Um objeto é uma instancia de um classe. Imagine que usuario seja a planta de uma casa. podemos construir varias casas utilizando a mesma planta.

class Usuario:
    pass

usuario1 = Usuario()
usuario2 = Usuario()

# OU seja , usuario1 e usuario2 são objetos da classe Usuario. Eles compartilham a mesma estrutura definida na classe, mas podem ter valores diferentes para seus atributos.

METODO CONSTRUTOR __INIT__

# É um método especial executado automaticamente quando criamos um objeto. Ele inicializa os atributos desse objeto.

class Usuario:

    def __init__(self, nome, email, idade):
        self.nome = nome
        self.email = email
        self.idade = idade


usuario1 = Usuario("Gustavo", "gusta@email.com", 24)

print(usuario1.nome)
print(usuario1.email)
print(usuario1.idade)

# RESULTADO:
# Gustavo
# gusta@email.com
# 24

self
# Representa a própria instância que está sendo utilizada.

self.nome = nome
# O primeiro nome representa o atributo armazenado no objeto. O segundo nome representa o parâmetro recebido pelo construtor.
# Essa distinção é importante.

QUANDO FAZEMOS:

usuario1 = Usuario("Gustavo", "gusta@email.com", 24)

# O Python cria o objeto e inicializa seus atributos com os valores fornecidos.

COMPORTAMENTOS DE OBJETOS
# Uma classe também pode possuir funções. Quando uma função pertence a uma classe, chamamos de método.

class Usuario:

    def __init__(self, nome, email, idade):
        self.nome = nome
        self.email = email
        self.idade = idade

    def apresentar(self):
        print(f"Olá! Meu nome é {self.nome}.")
        #utilizamos self.nome dentro do método para acessar o atributo daquele objeto.


usuario1 = Usuario("Gustavo", "gusta@email.com", 24)

usuario1.apresentar() # RESULTADO:Olá! Meu nome é Gustavo.

ENCAPSULAMENTO
# O encapsulamento é um conceito que permite controlar o acesso aos atributos e métodos de uma classe. Ele ajuda a proteger os dados e a manter a integridade do objeto.

ATRIBUTOS PUBLICOS E PRIVADOS

# PUBLICOS
# self.preco = preco
# Esse atributo é público. Pode ser acessado e alterado diretamente:
# print(produto1.preco)
# produto1.preco = 300

# CONVENÇÃO DE ACESSO PROTEGIDO
# utilizamos um underline (_) para indicar que um atributo é de uso interno da classe ou destinado a acesso controlado.
# class Produto:

#     def __init__(self, nome, preco):
#         self.nome = nome
#         self._preco = preco

# PRIVADOS
# Python também possui o mecanismo de name mangling, utilizando dois underlines:
# class Produto:

#     def __init__(self, nome, preco):
#         self.nome = nome
#         self.__preco = preco

# Isso dificulta, Mas existe uma maneira mais interessante de controlar esse acesso: @property.

# class Produto:

#     def __init__(self, nome, preco):
#         self.nome = nome
#         self.__preco = preco

#     @property
#     def preco(self):
#         return self.__preco

#     @preco.setter
#     def preco(self, novo_preco):
#         if novo_preco <= 0:
#             raise ValueError("O preço deve ser maior que zero.")

#         self.__preco = novo_preco

# Agora da pra fazer:

# produto1 = Produto("Teclado", 250)
# print(produto1.preco)
# produto1.preco = 300

# Continuamos utilizando produto1.preco, mas internamente o Python executa o getter ou setter correspondente.

# - @property: permite consultar o atributo.
# - @preco.setter: permite controlar sua alteração.
# - raise ValueError: impede a atribuição de um valor inválido.

# HERANÇA E REUTILIZAÇÃO DE CÓDIGO

# class Produto:

#     def __init__(self, nome, preco):
#         self.nome = nome
#         self.preco = preco

#     def exibir_informacoes(self):
#         print(f"Produto: {self.nome}")
#         print(f"Preço: R$ {self.preco:.2f}")


# class ProdutoDigital(Produto):

#     def __init__(self, nome, preco, tamanho_arquivo):
#         super().__init__(nome, preco)
#         self.tamanho_arquivo = tamanho_arquivo

#     def exibir_informacoes(self):
#         super().exibir_informacoes()
#         print(f"Tamanho: {self.tamanho_arquivo}")


# produto = ProdutoDigital("Curso Python", 49.90, "2 GB")

# produto.exibir_informacoes()

# -------------------------------------------------------------------------------------

# 1. super().__init__(nome, preco):
# Reaproveita o construtor da classe pai. Assim, não precisamos repetir a inicialização dos atributos.

# 2. Sobrescrita de métodos (override):
# A classe filha implementou seu próprio exibir_informacoes(), mas reaproveitou o método original com super() e acrescentou o tamanho do arquivo.
