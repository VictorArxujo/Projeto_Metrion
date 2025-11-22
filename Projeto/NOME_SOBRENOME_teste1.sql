-- 1. Qual foi o cliente que gerou a maior quantidade de energia entre os dias 01 e 10 de janeiro de 2024?
SELECT TOP 1
    c.nome_cliente,
    SUM(r.geracao_energia_kWh) AS total_geracao
FROM tb_registro_geracao r
JOIN tb_gerador g ON r.id_gerador = g.id_gerador
JOIN tb_cliente c ON g.id_cliente = c.id_cliente
WHERE r.data_registro BETWEEN '2024-01-01' AND '2024-01-10'
GROUP BY c.nome_cliente
ORDER BY total_geracao DESC;

-- 2. Qual gerador do cliente "Libero Corp." que mais contribuiu para a geração de energia em janeiro?
SELECT TOP 1
    g.nome_gerador,
    SUM(r.geracao_energia_kWh) AS total_geracao
FROM tb_registro_geracao r
JOIN tb_gerador g ON r.id_gerador = g.id_gerador
JOIN tb_cliente c ON g.id_cliente = c.id_cliente
WHERE c.nome_cliente = 'Libero Corp.'
  AND MONTH(r.data_registro) = 1
  AND YEAR(r.data_registro) = 2024
GROUP BY g.nome_gerador
ORDER BY total_geracao DESC;

-- 3. Há algum gerador que não gerou energia em janeiro de 2024?
SELECT 
    g.nome_gerador
FROM tb_gerador g
LEFT JOIN tb_registro_geracao r ON g.id_gerador = r.id_gerador 
    AND MONTH(r.data_registro) = 1 
    AND YEAR(r.data_registro) = 2024
WHERE r.id_registro IS NULL;

-- 4. Qual é a geração média diária para cada gerador de clientes que estão no estado do Paraná (PR)?
SELECT 
    g.nome_gerador,
    AVG(r.geracao_energia_kWh) AS media_diaria
FROM tb_registro_geracao r
JOIN tb_gerador g ON r.id_gerador = g.id_gerador
JOIN tb_cliente c ON g.id_cliente = c.id_cliente
JOIN tb_uf u ON c.id_uf = u.id_uf
WHERE u.uf = 'PR'
GROUP BY g.nome_gerador;

-- 5. Considerando a geração total de energia para todos os clientes, qual foi o dia de pico de geração?
SELECT TOP 1
    r.data_registro,
    SUM(r.geracao_energia_kWh) AS total_geracao_dia
FROM tb_registro_geracao r
GROUP BY r.data_registro
ORDER BY total_geracao_dia DESC;
