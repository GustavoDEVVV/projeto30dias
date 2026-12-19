-- WHERE, ORDER BY e LIKE

-- EXEMPLOS DE USO:
SELECT * FROM produtos WHERE preco > 100; --Busca somente os produtos com preço acima de R$ 100
SELECT * FROM produtos WHERE preco > 100 AND estoque > 5; --Busca somente os produtos com preço acima de R$ 100 e com 5 unidades no estoque 

-- OPERADORES IMPORTANTES:
=	Igual
!=	Diferente
>	Maior
<	Menor
>=	Maior ou igual
<=	Menor ou igual

-- ORDER BY

-- imagine que sua loja tenha 100 produtos e você queira visualizar todos organizados do mais caro para o mais barato.

SELECT *
FROM produtos
ORDER BY preco DESC;

-- - ORDER BY preco: organiza pelo preço.
-- - DESC: ordem decrescente, do maior para o menor.
-- - ASC: ordem crescente, do menor para o maior.

-- LIKE

-- Imagine que você tenha centenas de produtos e queira encontrar todos os nomes que começam com a letra T:

SELECT * FROM produtos
WHERE nome LIKE 'T%';

-- O % representa qualquer sequência de caracteres.
-- 'T%'	Começa com T
-- '%e'	Termina com e
-- '%ook%'	"Contém ""ook"""

-- ATEBNÇÃO
-- - 'book%' → começa com book.
-- - '%book' → termina com book.
-- - '%book%' → contém book em qualquer posição.