-- PRIMEIRO CODIGO SQL
USE loja_virtual;
GO

CREATE TABLE produtos (
    id INT IDENTITY(1,1) PRIMARY KEY,
    nome NVARCHAR(100) NOT NULL,
    preco DECIMAL(10,2) NOT NULL,
    estoque INT NOT NULL
);

-- ENTENDENDO O CÓDIGO:
-- Código	            Significado

-- USE loja_virtual	    Seleciona nosso banco
-- CREATE TABLE	        Cria uma tabela
-- id INT	            Identificador numérico
-- IDENTITY(1,1)	    Gera IDs automaticamente, começando em 1
-- PRIMARY KEY	        Define a chave primária
-- NVARCHAR(100)	    Texto de até 100 caracteres
-- DECIMAL(10,2)	    Número decimal com duas casas
-- NOT NULL	            Impede valores nulos

-- -CADASTRANDO PRODUTOS COM INSERT
INSERT INTO produtos (nome, preco, estoque)
VALUES
    ('Teclado', 300.00, 10),
    ('Notebook', 3500.00, 5),
    ('Mouse', 80.00, 15);

-- CONSULTANDO DADOS COM SELECT:
SELECT * FROM produtos;

-- - SELECT: seleciona informações.
-- - *: representa todas as colunas.
-- - FROM: indica de qual tabela queremos buscar os dados.

-- Também podemos selecionar apenas algumas colunas:
SELECT nome, preco
FROM produtos;

-- Ou buscar um produto específico:
SELECT *
FROM produtos
WHERE id = 2;

-- USANDO O UPDATE PARA ATUALIZAR DADOS:
USE loja_virtual;
GO

UPDATE produtos
SET preco = 350.00
WHERE id = 1;

-- UPDATE produtos	Define qual tabela será alterada.
-- SET preco = 350.00	Define o novo valor do preço.
-- WHERE id = 1	Define qual registro será atualizado.

-- O WHERE funciona como um filtro. Ele evita que você altere registros que não pretendia modificar. Sem ele todos os registros da tabela seriam atualizados.

-- USANDO O DELETE
DELETE FROM produtos
WHERE id = 3;

-- - DELETE FROM produtos: indica de qual tabela remover.
-- - WHERE id = 3: identifica o registro que será excluído.

-- mas uma vez cuidado com o WHERE, pós sem ele todos os registros da tabela serão excluidos.