-- - Banco de dados: local organizado onde as informações são armazenadas.
-- - SQL: linguagem utilizada para consultar e manipular dados.
-- - PostgreSQL: sistema gerenciador de banco de dados que interpreta SQL e administra essas informações.

-- COMANDOS SQL:

-- Operação	 SQL	  Função
-- Create	INSERT	Cadastrar
-- Read	    SELECT	Consultar
-- Update	UPDATE	Atualizar
-- Delete	DELETE	Excluir

-- Exemplo de cadastro:
INSERT INTO produtos (nome, preco, estoque)
VALUES ('Teclado', 300.00, 10);

-- Consulta os produtos:
SELECT * FROM produtos;

-- Atualizar um preço:
UPDATE produtos
SET preco = 350.00
WHERE id = 1;

-- Excluir um produto:
DELETE FROM produtos
WHERE id = 1;