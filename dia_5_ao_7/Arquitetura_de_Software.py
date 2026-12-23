ARQUITETURA DE SOFTWARE
# É a forma como nos organizamos os componentes de uma aplicação, suas responsabilidades e a comunicação entre eles.

# -------------------------------------------------------------------------------------------------------------------------------------------------

POR EXEMPLO:
# Se quisermos fazer um sistema que tenha:

# - Cadastrar produtos.
# - Validar preços e estoques.
# - Consultar o banco de dados.
# - Atualizar informações.
# - Excluir produtos.
# - Retornar respostas para o frontend.

# Podemos fazer tudo isso em um unico arquivo, mas a medida que o sistema for escalando. O codigo ficaria confuso e muito mais dificil de escalar ou criar novas funcionalidades.
# Então por isso nos separamos cada arquivo com sua responsabilidade unica 

# -------------------------------------------------------------------------------------------------------------------------------------------------

PRINCIPIO DA RESPONSABILIDADE UNICA SRP
# A ideia cenral é simples. Uma classe ou modulo deve ter um unico motivo para mudar.

# -------------------------------------------------------------------------------------------------------------------------------------------------

# Pense nessa classe:
class Produto:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco

    def salvar_no_banco(self):
        # Código para salvar no SQL Server
        pass

    def enviar_email(self):
        # Código para enviar um email
        pass

    def calcular_desconto(self):
        return self.preco * 0.9

# Uma unica classe produto toma conta de representar o produto, salvar informações no banco, enviar emails e calcular descontos. Onde uma classe produto em tese não deveria enviar email...

# -------------------------------------------------------------------------------------------------------------------------------------------------

# Então fazemos assim:
class Produto:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco


class ProdutoRepository:
    def salvar(self, produto):
        # Salvar no banco
        pass


class EmailService:
    def enviar(self, mensagem):
        # Enviar email
        pass


class DescontoService:
    def calcular(self, produto):
        return produto.preco * 0.9

# Temos o mesmo sistema, mas muito mais limpo e organizado onde cada coisa faz sua cada coisa.

# -------------------------------------------------------------------------------------------------------------------------------------------------

ORGANIZAÇÃO DE PROJETOS

# Imagine esse projeto:

# Mini Product Manager/
# │
# ├── main.py
# └── produto.py

# - main.py: controla o fluxo do programa e o menu.
# - produto.py: contém a classe Produto e suas regras.

# Parece bom, mas deixar toda aplicação em apenas 2 arquivos pode dar ruim depois, então pra isso separamos em modulos e pacotes.

# -------------------------------------------------------------------------------------------------------------------------------------------------

MODULOS: #São arquivos que contem algo reutilizavel, como funções, classes e variáveis.

# EXEMPLO
# produto.py

# -------------------------------------------------------------------------------------------------------------------------------------------------

PACOTE: #É uma organização de modulos dentro de um diretorio. Normalmente, usamos um arquivo __init__.py para marcar o diretorio pacote.

# EXEMPLO:
# services/
# ├── __init__.py
# ├── produto_service.py
# └── usuario_service.py

# Resumindo: Módulo são arquivos e Pacote é um diretorio que agrupa esses modulos relacionados

# -------------------------------------------------------------------------------------------------------------------------------------------------

# Uma estrutura possível seria:
# product_manager/
# │
# ├── app.py - Inicializar a aplicação
# │
# ├── routes/ - Receber requisições HTTP
# │   ├── __init__.py
# │   └── produto_routes.py
# │
# ├── services/ - Executar regras de negócio
# │   ├── __init__.py
# │   └── produto_service.py
# │
# ├── repositories/ - Acessar o banco de dados
# │   ├── __init__.py
# │   └── produto_repository.py
# │
# ├── models/ - Representar entidades e dados
# │   ├── __init__.py
# │   └── produto.py
# │
# └── requirements.txt - Listar dependências

# -------------------------------------------------------------------------------------------------------------------------------------------------

COMO IMPORTAR CODIGOS E PACOTES DE OUTROS ARQUIVOS

# IMPORTANDO CODIGOS
# Imagine que temos esses arquivos:

# produto.py:
class Produto:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco

    def exibir(self):
        print(f"{self.nome}: R$ {self.preco:.2f}")

# main.py:
from produto import Produto

produto = Produto("Teclado", 300)

produto.exibir()

# Quando executamos o main.py, o Python importa a classe Produto que está no arquivo produtos.py
# E o responsavel por isso é esse trecho "from produto import Produto"

# - from produto: procure no módulo chamado produto.
# - import Produto: importe a classe chamada Produto.

# -------------------------------------------------------------------------------------------------------------------------------------------------

# IMPORTANDO PACOTES
# Agora imagine que a classe esteja dentro de uma pasta models:

# product_manager/
# │
# ├── main.py
# │
# └── models/
#     ├── __init__.py
#     └── produto.py

# O import passa a ser: 
# from models.produto import Produto

# -------------------------------------------------------------------------------------------------------------------------------------------------

ARQUITETURA EM CAMADAS

# Routes: Camadas de apresentação
# Responsavel por receber requisições HTTP e devolver respostas

# Exemplo:
@app.route("/produtos", methods=["GET"])
def listar_produtos():
    produtos = produto_service.listar()
    return jsonify(produtos), 200

# A rota recebe a solicitação e chama o serviço. Não deve ter regras de negocios, consultadas SQL ou algo que não seja coisas relacionadas a API

# -------------------------------------------------------------------------------------------------------------------------------------------------

# Services: Camada de negocios
# Responsavel por executar as regras e coordenar operações.

# Exemplo:
def cadastrar_produto(nome, preco, estoque):
    if preco <= 0:
        raise ValueError("Preço inválido")

    if estoque < 0:
        raise ValueError("Estoque inválido")

    produto = Produto(nome, preco, estoque)

    produto_repository.salvar(produto)

    return produto

# -------------------------------------------------------------------------------------------------------------------------------------------------

# Repositories: Camada de persistencia
# Responsavel por conversar com o banco de dados

# Exemplo:
def salvar(produto):
    cursor.execute(
        """
        INSERT INTO produtos (nome, preco, estoque)
        VALUES (?, ?, ?)
        """,
        (produto.nome, produto.preco, produto.estoque)
    )

    conexao.commit()

# O repository concentra as operações de persistencia

# -------------------------------------------------------------------------------------------------------------------------------------------------

# Uso real
# criamos um sistemas de produtos, e o usuario envia pelo frontend:
{
  "nome": "Mouse Gamer",
  "preco": 150,
  "estoque": 10
}

# A aplicação precisa:
# 1. Receber os dados HTTP.
# 2. Verificar se o preço é válido.
# 3. Salvar o produto no SQL Server.
# 4. Retornar uma resposta de sucesso.