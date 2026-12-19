-- - PRIMARY KEY: identifica exclusivamente um registro dentro de uma tabela.
-- - FOREIGN KEY: cria uma referência para uma chave de outra tabela.

--TABELA CLIENTES
CREATE TABLE clientes (
    id INT IDENTITY(1,1) PRIMARY KEY,
    nome NVARCHAR(100) NOT NULL,
    email NVARCHAR(150) NOT NULL
);

--TABELA PEDIDOS
CREATE TABLE pedidos (
    id INT IDENTITY(1,1) PRIMARY KEY,
    cliente_id INT NOT NULL,
    valor DECIMAL(10,2) NOT NULL,

    FOREIGN KEY (cliente_id)
    REFERENCES clientes(id)
);

-- PRIMEIROS CLIENTES
INSERT INTO clientes (nome, email)
VALUES
    ('Gustavo', 'gustavo@email.com'),
    ('Mariana', 'mariana@email.com'),
    ('Pedro', 'pedro@email.com');

SELECT * FROM clientes;

--CADASTRO DE PEDIDOS
INSERT INTO pedidos (cliente_id, valor)
VALUES
    (1, 250.00),
    (1, 120.00),
    (2, 300.00),
    (3, 450.00);

SELECT * FROM pedidos;

-- O JOIN permite combinar informações de duas ou mais tabelas por meio de uma relação entre elas.

SELECT *
FROM pedidos
INNER JOIN clientes
ON pedidos.cliente_id = clientes.id;

-- - SELECT *: seleciona todas as colunas.
-- - FROM pedidos: começa pela tabela de pedidos.
-- - INNER JOIN clientes: combina com a tabela de clientes.
-- - ON: define a condição de relacionamento.
-- - pedidos.cliente_id = clientes.id: conecta os registros correspondentes.