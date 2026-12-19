Esses operadores permitem criar filtros mais específicos.

-- AND:

-- Estoque maior que 5 E preço acima de 100
SELECT *
FROM produtos
WHERE estoque > 5 AND preco > 100;

-- OR:

-- Produtos com preço abaixo de 100 OU estoque acima de 10
SELECT *
FROM produtos
WHERE preco < 100 OR estoque > 10;

-- BETWEEN:

-- para consultar valores dentro de um intervalo:
SELECT *
FROM produtos
WHERE preco BETWEEN 100 AND 1000;

-- O BETWEEN inclui os dois limites. Nesse exemplo, produtos de R$ 100 e R$ 1.000 também entram.