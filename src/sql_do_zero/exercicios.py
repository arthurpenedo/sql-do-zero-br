"""Os 200 exercícios. Cada um tem enunciado, dica e a consulta de gabarito.

Tabelas: `vagas(id, titulo, empresa, cidade, uf, modelo, nivel, publicada, fonte, url)`
e `vaga_skill(id, skill)` (`id` aponta para `vagas.id`).
`ordenado=True` quer dizer que a ordem das linhas também conta na correção.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Exercicio:
    numero: int
    nivel: str
    titulo: str
    enunciado: str
    dica: str
    gabarito: str
    ordenado: bool = False


EXERCICIOS: list[Exercicio] = [
    Exercicio(1, "básico", "Contar as vagas",
              "Quantas vagas existem na tabela `vagas`? Devolva uma coluna.",
              "COUNT(*)",
              "SELECT COUNT(*) FROM vagas"),
    Exercicio(2, "básico", "Vagas de estágio",
              "Liste `titulo` e `empresa` das vagas com `nivel` igual a 'estágio'.",
              "WHERE nivel = '...'",
              "SELECT titulo, empresa FROM vagas WHERE nivel = 'estágio'"),
    Exercicio(3, "básico", "Vagas remotas em ordem",
              "Liste `titulo` das vagas remotas, em ordem alfabética.",
              "ORDER BY titulo",
              "SELECT titulo FROM vagas WHERE modelo = 'remoto' ORDER BY titulo", True),
    Exercicio(4, "básico", "Empresas diferentes",
              "Quantas empresas diferentes têm vaga?",
              "COUNT(DISTINCT ...)",
              "SELECT COUNT(DISTINCT empresa) FROM vagas"),
    Exercicio(5, "básico", "Vagas com IA no título",
              "Liste `titulo` das vagas cujo título contém 'IA' ou 'Inteligência Artificial' "
              "(ignore maiúsculas e minúsculas só na segunda forma; 'IA' com letras maiúsculas).",
              "LIKE e ILIKE; cuidado: 'IA' também aparece dentro de outras palavras, "
              "então use ' IA ' com espaços ou compare com a palavra inteira.",
              "SELECT titulo FROM vagas WHERE titulo LIKE '% IA %' OR titulo LIKE '% IA' "
              "OR titulo ILIKE '%inteligência artificial%'"),
    Exercicio(6, "agrupar", "Vagas por nível",
              "Conte as vagas por `nivel`, da maior contagem para a menor. Colunas: `nivel`, `total`.",
              "GROUP BY e ORDER BY ... DESC",
              "SELECT nivel, COUNT(*) AS total FROM vagas GROUP BY nivel ORDER BY total DESC, nivel",
              True),
    Exercicio(7, "agrupar", "Vagas por modelo",
              "Conte as vagas por `modelo` (remoto, híbrido, presencial). Colunas: `modelo`, `total`.",
              "GROUP BY",
              "SELECT modelo, COUNT(*) AS total FROM vagas GROUP BY modelo"),
    Exercicio(8, "agrupar", "Empresas que mais contratam",
              "Liste as 5 empresas com mais vagas. Colunas: `empresa`, `total`. "
              "Desempate por nome da empresa.",
              "ORDER BY total DESC, empresa e LIMIT 5",
              "SELECT empresa, COUNT(*) AS total FROM vagas GROUP BY empresa "
              "ORDER BY total DESC, empresa LIMIT 5", True),
    Exercicio(9, "agrupar", "Empresas com 3 vagas ou mais",
              "Liste as empresas com 3 vagas ou mais. Colunas: `empresa`, `total`.",
              "HAVING filtra depois do GROUP BY",
              "SELECT empresa, COUNT(*) AS total FROM vagas GROUP BY empresa HAVING COUNT(*) >= 3"),
    Exercicio(10, "agrupar", "Vagas por dia",
              "Conte as vagas por data de `publicada`, da data mais recente para a mais antiga. "
              "Colunas: `publicada`, `total`.",
              "GROUP BY publicada",
              "SELECT publicada, COUNT(*) AS total FROM vagas GROUP BY publicada "
              "ORDER BY publicada DESC", True),
    Exercicio(11, "junção", "Skills da vaga 1",
              "Liste as skills da vaga de `id` 1, em ordem alfabética. Coluna: `skill`.",
              "tabela vaga_skill",
              "SELECT skill FROM vaga_skill WHERE id = 1 ORDER BY skill", True),
    Exercicio(12, "junção", "Vagas que pedem SQL",
              "Liste `titulo` e `empresa` das vagas que pedem a skill 'SQL'.",
              "JOIN vagas v ON v.id = s.id",
              "SELECT v.titulo, v.empresa FROM vagas v JOIN vaga_skill s ON s.id = v.id "
              "WHERE s.skill = 'SQL'"),
    Exercicio(13, "junção", "Skills mais pedidas",
              "As 10 skills mais pedidas. Colunas: `skill`, `total`. Desempate por nome da skill.",
              "GROUP BY skill",
              "SELECT skill, COUNT(*) AS total FROM vaga_skill GROUP BY skill "
              "ORDER BY total DESC, skill LIMIT 10", True),
    Exercicio(14, "junção", "SQL no nível júnior",
              "Quantas vagas de nível 'júnior/trainee' pedem SQL? Devolva uma coluna.",
              "JOIN e dois filtros no WHERE",
              "SELECT COUNT(*) FROM vagas v JOIN vaga_skill s ON s.id = v.id "
              "WHERE v.nivel = 'júnior/trainee' AND s.skill = 'SQL'"),
    Exercicio(15, "junção", "Vagas sem nenhuma skill",
              "Liste o `id` das vagas que não têm nenhuma skill registrada.",
              "LEFT JOIN ... WHERE s.id IS NULL (ou NOT EXISTS)",
              "SELECT v.id FROM vagas v LEFT JOIN vaga_skill s ON s.id = v.id WHERE s.id IS NULL"),
    Exercicio(16, "avançado", "Quantidade de skills por vaga",
              "Para cada vaga que tem skills, devolva `id` e `qtd` de skills, das vagas com "
              "mais skills para as com menos (desempate por `id`). Só as 5 primeiras.",
              "GROUP BY id, LIMIT",
              "SELECT id, COUNT(*) AS qtd FROM vaga_skill GROUP BY id ORDER BY qtd DESC, id LIMIT 5",
              True),
    Exercicio(17, "avançado", "Percentual de vagas remotas",
              "Qual o percentual de vagas remotas, com 1 casa decimal? Uma coluna chamada `pct`.",
              "AVG(CASE WHEN ... THEN 1.0 ELSE 0 END) e ROUND",
              "SELECT ROUND(100.0 * AVG(CASE WHEN modelo = 'remoto' THEN 1 ELSE 0 END), 1) AS pct "
              "FROM vagas"),
    Exercicio(18, "avançado", "Quem pede SQL e Python juntos",
              "Quantas vagas pedem SQL **e** Python ao mesmo tempo? Uma coluna.",
              "duas vezes o JOIN, ou GROUP BY id HAVING com SUM(CASE ...)",
              "SELECT COUNT(*) FROM (SELECT id FROM vaga_skill WHERE skill IN ('SQL', 'Python') "
              "GROUP BY id HAVING COUNT(DISTINCT skill) = 2)"),
    Exercicio(19, "avançado", "Skill mais pedida em cada nível",
              "Para cada `nivel`, qual é a skill mais pedida? Colunas: `nivel`, `skill`, `total`. "
              "Se empatar, fica a primeira em ordem alfabética.",
              "ROW_NUMBER() OVER (PARTITION BY nivel ORDER BY total DESC, skill)",
              "WITH c AS (SELECT v.nivel, s.skill, COUNT(*) AS total FROM vagas v "
              "JOIN vaga_skill s ON s.id = v.id GROUP BY v.nivel, s.skill), "
              "r AS (SELECT *, ROW_NUMBER() OVER (PARTITION BY nivel ORDER BY total DESC, skill) AS pos "
              "FROM c) SELECT nivel, skill, total FROM r WHERE pos = 1"),
    Exercicio(20, "avançado", "Acumulado por dia",
              "Vagas publicadas por dia e o acumulado até o dia. Colunas: `publicada`, `total`, "
              "`acumulado`, em ordem de data.",
              "SUM(total) OVER (ORDER BY publicada)",
              "WITH d AS (SELECT publicada, COUNT(*) AS total FROM vagas GROUP BY publicada) "
              "SELECT publicada, total, CAST(SUM(total) OVER (ORDER BY publicada) AS BIGINT) AS acumulado "
              "FROM d ORDER BY publicada", True),
    Exercicio(21, "datas", "Última semana",
              "Quantas vagas foram publicadas nos 7 dias que terminam na data mais recente da tabela "
              "(inclusive)? Uma coluna.",
              "MAX(publicada) - INTERVAL 6 DAY",
              "SELECT COUNT(*) FROM vagas WHERE publicada >= (SELECT MAX(publicada) FROM vagas) - INTERVAL 6 DAY"),
    Exercicio(22, "datas", "Vagas por mês",
              "Quantas vagas por mês? Colunas: `mes` (texto AAAA-MM) e `total`, em ordem de mês.",
              "strftime(publicada, '%Y-%m')",
              "SELECT strftime(publicada, '%Y-%m') AS mes, COUNT(*) AS total FROM vagas "
              "GROUP BY mes ORDER BY mes", True),
    Exercicio(23, "datas", "Dia da semana mais cheio",
              "Em qual dia da semana (nome em inglês, como `dayname` devolve) saem mais vagas? "
              "Colunas: `dia` e `total`. Uma linha; se empatar, o primeiro em ordem alfabética.",
              "dayname(publicada), ORDER BY total DESC, dia LIMIT 1",
              "SELECT dayname(publicada) AS dia, COUNT(*) AS total FROM vagas "
              "GROUP BY dia ORDER BY total DESC, dia LIMIT 1", True),
    Exercicio(24, "datas", "Vagas do primeiro dia",
              "Liste `titulo` das vagas publicadas na data mais antiga da tabela, em ordem alfabética.",
              "subconsulta com MIN(publicada)",
              "SELECT titulo FROM vagas WHERE publicada = (SELECT MIN(publicada) FROM vagas) "
              "ORDER BY titulo", True),
    Exercicio(25, "subconsultas", "Empresas acima da média",
              "Quais empresas têm mais vagas que a média de vagas por empresa? Colunas: `empresa`, "
              "`total`; mais vagas primeiro, empate por nome.",
              "HAVING COUNT(*) > (SELECT AVG(n) FROM (...))",
              "SELECT empresa, COUNT(*) AS total FROM vagas GROUP BY empresa "
              "HAVING COUNT(*) > (SELECT AVG(n) FROM (SELECT COUNT(*) AS n FROM vagas GROUP BY empresa)) "
              "ORDER BY total DESC, empresa", True),
    Exercicio(26, "subconsultas", "Vagas sem skill",
              "Quantas vagas não têm nenhuma linha em `vaga_skill`? Uma coluna.",
              "NOT IN (SELECT id FROM vaga_skill)",
              "SELECT COUNT(*) FROM vagas WHERE id NOT IN (SELECT id FROM vaga_skill)"),
    Exercicio(27, "subconsultas", "Mais skills que a média",
              "Liste `titulo` e `empresa` das vagas com mais skills que a média de skills por vaga "
              "(considere só vagas que têm skill).",
              "subconsulta correlacionada e outra com COUNT(*) / COUNT(DISTINCT id)",
              "SELECT titulo, empresa FROM vagas v WHERE (SELECT COUNT(*) FROM vaga_skill s WHERE s.id = v.id) "
              "> (SELECT COUNT(*) * 1.0 / COUNT(DISTINCT id) FROM vaga_skill)"),
    Exercicio(28, "subconsultas", "Top 3 skills das vagas remotas",
              "As 3 skills mais pedidas nas vagas remotas. Colunas: `skill`, `total`; maior primeiro, "
              "empate por nome.",
              "WHERE id IN (SELECT id FROM vagas WHERE ...)",
              "SELECT skill, COUNT(*) AS total FROM vaga_skill "
              "WHERE id IN (SELECT id FROM vagas WHERE modelo = 'remoto') "
              "GROUP BY skill ORDER BY total DESC, skill LIMIT 3", True),
    Exercicio(29, "subconsultas", "SQL sem Python",
              "Quantas vagas pedem SQL mas **não** pedem Python? Uma coluna.",
              "EXISTS e NOT EXISTS",
              "SELECT COUNT(*) FROM vagas v WHERE EXISTS (SELECT 1 FROM vaga_skill s "
              "WHERE s.id = v.id AND s.skill = 'SQL') AND NOT EXISTS (SELECT 1 FROM vaga_skill s "
              "WHERE s.id = v.id AND s.skill = 'Python')"),
    Exercicio(30, "datas", "Média móvel de 3 dias",
              "Vagas por dia e a média das últimas 3 datas (a atual e as 2 anteriores), com 1 casa "
              "decimal. Colunas: `publicada`, `total`, `media3`, em ordem de data.",
              "AVG(total) OVER (ORDER BY publicada ROWS BETWEEN 2 PRECEDING AND CURRENT ROW)",
              "WITH d AS (SELECT publicada, COUNT(*) AS total FROM vagas GROUP BY publicada) "
              "SELECT publicada, total, ROUND(AVG(total) OVER (ORDER BY publicada "
              "ROWS BETWEEN 2 PRECEDING AND CURRENT ROW), 1) AS media3 FROM d ORDER BY publicada", True),
    Exercicio(31, "agrupar", "Vagas por nível",
              "Quantas vagas há em cada `nivel`? Colunas: `nivel`, `total`; mais vagas primeiro, empate por nível.",
              "GROUP BY nivel",
              "SELECT nivel, COUNT(*) AS total FROM vagas GROUP BY nivel ORDER BY total DESC, nivel", True),
    Exercicio(32, "agrupar", "Skills de vagas júnior",
              "As 5 skills mais pedidas nas vagas de nível 'júnior/trainee'. Colunas: `skill`, `total`; "
              "maior primeiro, empate por nome.",
              "JOIN entre vagas e vaga_skill, filtrando nivel",
              "SELECT s.skill, COUNT(*) AS total FROM vaga_skill s JOIN vagas v ON v.id = s.id "
              "WHERE v.nivel = 'júnior/trainee' GROUP BY s.skill ORDER BY total DESC, s.skill LIMIT 5", True),
    Exercicio(33, "junção", "Vagas sem nenhuma skill",
              "Liste `titulo` das vagas que não têm linha em `vaga_skill`, em ordem alfabética. Use LEFT JOIN.",
              "LEFT JOIN ... WHERE s.id IS NULL",
              "SELECT v.titulo FROM vagas v LEFT JOIN vaga_skill s ON s.id = v.id "
              "WHERE s.id IS NULL ORDER BY v.titulo", True),
    Exercicio(34, "avançado", "Percentual de remotas",
              "Qual a porcentagem de vagas remotas, com 1 casa decimal? Uma coluna chamada `pct`.",
              "AVG(CASE WHEN ... THEN 1.0 ELSE 0 END) * 100",
              "SELECT ROUND(AVG(CASE WHEN modelo = 'remoto' THEN 1.0 ELSE 0 END) * 100, 1) AS pct FROM vagas"),
    Exercicio(35, "avançado", "Ranking de empresas",
              "Posição de cada empresa por número de vagas (empates com a mesma posição, sem pular números). "
              "Colunas: `empresa`, `total`, `posicao`; ordem por posição e nome. Só as 10 primeiras linhas.",
              "DENSE_RANK() OVER (ORDER BY COUNT(*) DESC)",
              "SELECT empresa, COUNT(*) AS total, DENSE_RANK() OVER (ORDER BY COUNT(*) DESC) AS posicao "
              "FROM vagas GROUP BY empresa ORDER BY posicao, empresa LIMIT 10", True),
    Exercicio(36, "avançado", "Skill mais pedida por modelo",
              "Para cada `modelo` (remoto, híbrido, presencial), a skill mais pedida. Colunas: `modelo`, "
              "`skill`, `total`; ordem por modelo. Empate: vence a skill de menor nome.",
              "ROW_NUMBER() OVER (PARTITION BY modelo ORDER BY total DESC, skill)",
              "WITH c AS (SELECT v.modelo, s.skill, COUNT(*) AS total FROM vagas v JOIN vaga_skill s "
              "ON s.id = v.id GROUP BY v.modelo, s.skill), r AS (SELECT *, ROW_NUMBER() OVER "
              "(PARTITION BY modelo ORDER BY total DESC, skill) AS n FROM c) "
              "SELECT modelo, skill, total FROM r WHERE n = 1 ORDER BY modelo", True),
    Exercicio(37, "datas", "Vagas por semana",
              "Quantas vagas por semana (`strftime(publicada, '%Y-%W')`)? Colunas: `semana`, `total`, "
              "em ordem de semana.",
              "strftime(publicada, '%Y-%W')",
              "SELECT strftime(publicada, '%Y-%W') AS semana, COUNT(*) AS total "
              "FROM vagas GROUP BY semana ORDER BY semana", True),
    Exercicio(38, "datas", "Acumulado de vagas",
              "Vagas por dia e o total acumulado até aquele dia. Colunas: `publicada`, `total`, `acumulado`, "
              "em ordem de data.",
              "SUM(total) OVER (ORDER BY publicada)",
              "WITH d AS (SELECT publicada, COUNT(*) AS total FROM vagas GROUP BY publicada) "
              "SELECT publicada, total, CAST(SUM(total) OVER (ORDER BY publicada) AS INTEGER) AS acumulado "
              "FROM d ORDER BY publicada", True),
    Exercicio(39, "subconsultas", "Empresas só com vaga sênior",
              "Liste `empresa` das empresas em que TODAS as vagas são de nível 'sênior+', em ordem alfabética.",
              "GROUP BY empresa HAVING MIN(nivel) = MAX(nivel) ou NOT EXISTS",
              "SELECT empresa FROM vagas GROUP BY empresa "
              "HAVING SUM(CASE WHEN nivel = 'sênior+' THEN 0 ELSE 1 END) = 0 ORDER BY empresa", True),
    Exercicio(40, "subconsultas", "Pedem Python e SQL juntos",
              "Quantas vagas pedem Python **e** SQL ao mesmo tempo? Uma coluna.",
              "INTERSECT ou dois EXISTS",
              "SELECT COUNT(*) FROM (SELECT id FROM vaga_skill WHERE skill = 'Python' "
              "INTERSECT SELECT id FROM vaga_skill WHERE skill = 'SQL')"),
    Exercicio(41, "nulos", "Vagas sem cidade",
              "Quantas vagas têm `cidade` vazia (NULL)? Uma coluna.",
              "IS NULL (não use = NULL)",
              "SELECT COUNT(*) FROM vagas WHERE cidade IS NULL"),
    Exercicio(42, "nulos", "Cidade ou 'Remoto'",
              "Liste `empresa` e o local da vaga: a `cidade`, ou 'Remoto' quando não houver cidade. "
              "Colunas: `empresa`, `local`; só vagas com id até 12, em ordem de id.",
              "COALESCE(cidade, 'Remoto')",
              "SELECT empresa, COALESCE(cidade, 'Remoto') AS local FROM vagas WHERE id <= 12 ORDER BY id", True),
    Exercicio(43, "nulos", "Vagas sem nenhuma skill",
              "Liste `id` das vagas que não têm nenhuma linha em `vaga_skill`, em ordem de id.",
              "LEFT JOIN ... WHERE s.id IS NULL (ou NOT EXISTS)",
              "SELECT v.id FROM vagas v LEFT JOIN vaga_skill s ON s.id = v.id "
              "WHERE s.id IS NULL ORDER BY v.id", True),
    Exercicio(44, "subconsultas", "Mesma empresa, mesma cidade",
              "Quantos pares diferentes de vagas (a, b com a.id < b.id) são da mesma empresa e da mesma "
              "cidade? Uma coluna. (NULL não é igual a NULL: vagas sem cidade não formam par.)",
              "JOIN da tabela com ela mesma",
              "SELECT COUNT(*) FROM vagas a JOIN vagas b ON a.empresa = b.empresa AND a.cidade = b.cidade "
              "AND a.id < b.id"),
    Exercicio(45, "agrupar", "Skills por vaga",
              "Quantas skills a vaga média tem? Considere só vagas com ao menos uma skill; arredonde a "
              "1 casa. Coluna: `media`.",
              "COUNT(*) / COUNT(DISTINCT id)",
              "SELECT ROUND(COUNT(*) * 1.0 / COUNT(DISTINCT id), 1) AS media FROM vaga_skill"),
    Exercicio(46, "datas", "Vagas de outubro",
              "Quantas vagas foram publicadas em outubro de 2026? Uma coluna.",
              "intervalo: >= '2026-10-01' e < '2026-11-01'",
              "SELECT COUNT(*) FROM vagas WHERE publicada >= '2026-10-01' AND publicada < '2026-11-01'"),
    Exercicio(47, "datas", "A vaga mais recente",
              "Qual é a data da vaga publicada mais recentemente? Coluna: `ultima`.",
              "MAX funciona com datas",
              "SELECT MAX(publicada) AS ultima FROM vagas"),
    Exercicio(48, "datas", "Vagas por mês",
              "Quantas vagas foram publicadas em cada mês? Colunas: `mes` (texto AAAA-MM) e `total`; "
              "em ordem de mês.",
              "strftime(CAST(publicada AS DATE), '%Y-%m')",
              "SELECT strftime(CAST(publicada AS DATE), '%Y-%m') AS mes, COUNT(*) AS total "
              "FROM vagas GROUP BY mes ORDER BY mes", True),
    Exercicio(49, "união", "Empresas em São Paulo ou remotas",
              "Quantas empresas diferentes têm vaga na cidade de 'São Paulo' ou no modelo 'remoto'? "
              "Uma coluna.",
              "UNION tira as repetidas",
              "SELECT COUNT(*) FROM (SELECT empresa FROM vagas WHERE cidade = 'São Paulo' "
              "UNION SELECT empresa FROM vagas WHERE modelo = 'remoto')"),
    Exercicio(50, "união", "UNION ou UNION ALL?",
              "Com as mesmas duas listas do exercício 49, quantas linhas a mais o UNION ALL devolve do que "
              "o UNION? Coluna: `repetidas`.",
              "UNION ALL mantém as repetidas",
              "SELECT (SELECT COUNT(*) FROM (SELECT empresa FROM vagas WHERE cidade = 'São Paulo' "
              "UNION ALL SELECT empresa FROM vagas WHERE modelo = 'remoto')) - "
              "(SELECT COUNT(*) FROM (SELECT empresa FROM vagas WHERE cidade = 'São Paulo' "
              "UNION SELECT empresa FROM vagas WHERE modelo = 'remoto')) AS repetidas"),
    Exercicio(51, "janelas", "Ranking de empresas",
              "Conte as vagas por empresa e numere as empresas da que tem mais vagas para a que tem menos, "
              "desempate por nome. Colunas: `empresa`, `total`, `posicao`; só as 5 primeiras posições.",
              "ROW_NUMBER() OVER (ORDER BY total DESC, empresa)",
              "SELECT empresa, total, posicao FROM (SELECT empresa, COUNT(*) AS total, "
              "ROW_NUMBER() OVER (ORDER BY COUNT(*) DESC, empresa) AS posicao FROM vagas GROUP BY empresa) "
              "WHERE posicao <= 5 ORDER BY posicao", True),
    Exercicio(52, "janelas", "Vaga mais recente de cada empresa",
              "Para cada empresa com 3 vagas ou mais, devolva o `titulo` da vaga publicada mais recentemente "
              "(desempate por menor `id`). Colunas: `empresa`, `titulo`; ordem por empresa.",
              "ROW_NUMBER() OVER (PARTITION BY empresa ORDER BY publicada DESC, id)",
              "SELECT empresa, titulo FROM (SELECT empresa, titulo, "
              "ROW_NUMBER() OVER (PARTITION BY empresa ORDER BY publicada DESC, id) AS r, "
              "COUNT(*) OVER (PARTITION BY empresa) AS n FROM vagas) WHERE r = 1 AND n >= 3 "
              "ORDER BY empresa", True),
    Exercicio(53, "janelas", "Total acumulado por dia",
              "Quantas vagas foram publicadas por dia e quanto isso soma até aquele dia? "
              "Colunas: `dia`, `total`, `acumulado`; em ordem de dia.",
              "SUM(COUNT(*)) OVER (ORDER BY publicada)",
              "SELECT publicada AS dia, COUNT(*) AS total, "
              "SUM(COUNT(*)) OVER (ORDER BY publicada) AS acumulado "
              "FROM vagas GROUP BY publicada ORDER BY publicada", True),
    Exercicio(54, "janelas", "Skills por posição empatada",
              "Conte as vagas de cada skill e dê a `posicao` com RANK (empates dividem a mesma posição). "
              "Colunas: `skill`, `total`, `posicao`; só posição 3 ou melhor; ordem por posição e skill.",
              "RANK() OVER (ORDER BY COUNT(*) DESC)",
              "SELECT skill, total, posicao FROM (SELECT skill, COUNT(*) AS total, "
              "RANK() OVER (ORDER BY COUNT(*) DESC) AS posicao FROM vaga_skill GROUP BY skill) "
              "WHERE posicao <= 3 ORDER BY posicao, skill", True),
    Exercicio(55, "janelas", "Comparar com a vaga anterior",
              "Para as vagas publicadas em '2026-10-19', devolva `id` e `anterior`: o `id` da vaga logo antes "
              "(menor `id`) entre as mesmas vagas, ou NULL na primeira. Ordem por `id`.",
              "LAG(id) OVER (ORDER BY id), e o filtro vem antes da janela",
              "SELECT id, LAG(id) OVER (ORDER BY id) AS anterior FROM vagas "
              "WHERE publicada = '2026-10-19' ORDER BY id", True),
    Exercicio(56, "correlacionada", "Vagas com mais skills que a média",
              "Liste `id` das vagas que têm mais skills do que a média de skills por vaga (considere só "
              "vagas com ao menos uma skill). Ordem por `id`.",
              "subconsulta com AVG sobre uma contagem",
              "SELECT id FROM vaga_skill GROUP BY id HAVING COUNT(*) > "
              "(SELECT AVG(n) FROM (SELECT COUNT(*) AS n FROM vaga_skill GROUP BY id)) ORDER BY id", True),
    Exercicio(57, "correlacionada", "Vagas mais novas que a média da empresa",
              "Liste `id` das vagas publicadas depois da data média de publicação da própria "
              "empresa. Use `CAST(publicada AS DATE)` e compare com `AVG(epoch(...))`. Ordem por `id`.",
              "subconsulta correlacionada: WHERE v2.empresa = v.empresa",
              "SELECT v.id FROM vagas v WHERE epoch(CAST(v.publicada AS DATE)) > "
              "(SELECT AVG(epoch(CAST(v2.publicada AS DATE))) FROM vagas v2 WHERE v2.empresa = v.empresa) "
              "ORDER BY v.id", True),
    Exercicio(58, "correlacionada", "Vagas que pedem Python",
              "Quantas vagas têm a skill 'Python'? Resolva com EXISTS, não com JOIN. Uma coluna.",
              "WHERE EXISTS (SELECT 1 FROM vaga_skill s WHERE s.id = v.id AND ...)",
              "SELECT COUNT(*) FROM vagas v WHERE EXISTS "
              "(SELECT 1 FROM vaga_skill s WHERE s.id = v.id AND s.skill = 'Python')"),
    Exercicio(59, "correlacionada", "Vagas sem SQL nem Python",
              "Quantas vagas NÃO têm a skill 'SQL' nem a skill 'Python'? Resolva com NOT EXISTS. Uma coluna.",
              "NOT EXISTS com skill IN ('SQL', 'Python')",
              "SELECT COUNT(*) FROM vagas v WHERE NOT EXISTS "
              "(SELECT 1 FROM vaga_skill s WHERE s.id = v.id AND s.skill IN ('SQL', 'Python'))"),
    Exercicio(60, "correlacionada", "A primeira vaga de cada empresa",
              "Liste `id` da vaga de menor `id` de cada empresa, sem usar janela: use uma subconsulta "
              "correlacionada com MIN. Ordem por `id`.",
              "WHERE id = (SELECT MIN(id) FROM vagas v2 WHERE v2.empresa = v.empresa)",
              "SELECT v.id FROM vagas v WHERE v.id = "
              "(SELECT MIN(v2.id) FROM vagas v2 WHERE v2.empresa = v.empresa) ORDER BY v.id", True),
    Exercicio(61, "agregação filtrada", "Remotas e híbridas numa linha",
              "Numa única consulta, devolva duas colunas: quantas vagas são `remoto` e quantas são `híbrido`.",
              "COUNT(*) FILTER (WHERE ...)",
              "SELECT COUNT(*) FILTER (WHERE modelo = 'remoto'), "
              "COUNT(*) FILTER (WHERE modelo = 'híbrido') FROM vagas"),
    Exercicio(62, "agregação filtrada", "Empresas com 3 ou mais vagas",
              "Liste `empresa` e a quantidade de vagas das empresas com 3 ou mais vagas. "
              "Ordem: mais vagas primeiro, depois `empresa`.",
              "GROUP BY empresa HAVING COUNT(*) >= 3",
              "SELECT empresa, COUNT(*) FROM vagas GROUP BY empresa HAVING COUNT(*) >= 3 "
              "ORDER BY 2 DESC, empresa", True),
    Exercicio(63, "agregação filtrada", "Remotas por nível",
              "Para cada `nivel`, devolva o nível e quantas vagas remotas ele tem, usando FILTER. "
              "Ordem por `nivel`.",
              "COUNT(*) FILTER (WHERE modelo = 'remoto') com GROUP BY nivel",
              "SELECT nivel, COUNT(*) FILTER (WHERE modelo = 'remoto') FROM vagas GROUP BY nivel "
              "ORDER BY nivel", True),
    Exercicio(64, "agregação filtrada", "Skills raras",
              "Liste as `skill` que aparecem em no máximo 5 vagas. Ordem alfabética.",
              "GROUP BY skill HAVING COUNT(*) <= 5",
              "SELECT skill FROM vaga_skill GROUP BY skill HAVING COUNT(*) <= 5 ORDER BY skill", True),
    Exercicio(65, "agregação filtrada", "Estados sem vaga remota",
              "Liste os `uf` (ignore nulos) que têm vagas presenciais mas nenhuma vaga remota. "
              "Ordem alfabética.",
              "HAVING COUNT(*) FILTER (WHERE ...) = 0 e COUNT(*) FILTER (WHERE ...) > 0",
              "SELECT uf FROM vagas WHERE uf IS NOT NULL GROUP BY uf "
              "HAVING COUNT(*) FILTER (WHERE modelo = 'remoto') = 0 "
              "AND COUNT(*) FILTER (WHERE modelo = 'presencial') > 0 ORDER BY uf", True),
    Exercicio(66, "agregação filtrada", "Empresas que misturam modelos",
              "Liste `empresa` das empresas que publicaram vagas em 2 ou mais `modelo` diferentes. "
              "Ordem alfabética.",
              "HAVING COUNT(DISTINCT modelo) >= 2",
              "SELECT empresa FROM vagas GROUP BY empresa HAVING COUNT(DISTINCT modelo) >= 2 "
              "ORDER BY empresa", True),
    Exercicio(67, "agregação filtrada", "Skill mais comum por nível",
              "Para o nível `estágio`, liste `skill` e quantas vagas de estágio pedem a skill, só as que "
              "aparecem em 2 ou mais vagas. Ordem: mais vagas primeiro, depois `skill`.",
              "JOIN vagas com vaga_skill, WHERE nivel = 'estágio', HAVING COUNT(*) >= 2",
              "SELECT s.skill, COUNT(*) FROM vagas v JOIN vaga_skill s ON s.id = v.id "
              "WHERE v.nivel = 'estágio' GROUP BY s.skill HAVING COUNT(*) >= 2 "
              "ORDER BY 2 DESC, s.skill", True),
    Exercicio(68, "agregação filtrada", "Média de skills por modelo",
              "Para cada `modelo`, devolva o modelo e a média de skills por vaga, arredondada para 2 casas "
              "(considere só vagas com ao menos uma skill). Ordem por `modelo`.",
              "contar skills por vaga numa subconsulta e fazer AVG por modelo",
              "SELECT modelo, ROUND(AVG(n), 2) FROM (SELECT v.modelo, COUNT(*) AS n FROM vagas v "
              "JOIN vaga_skill s ON s.id = v.id GROUP BY v.id, v.modelo) GROUP BY modelo ORDER BY modelo",
              True),
    Exercicio(69, "agregação filtrada", "Dias com mais de 10 vagas",
              "Liste `publicada` (como data, `CAST(publicada AS DATE)`) e a quantidade de vagas nos dias "
              "com mais de 10 vagas publicadas. Ordem por data.",
              "GROUP BY CAST(publicada AS DATE) HAVING COUNT(*) > 10",
              "SELECT CAST(publicada AS DATE) AS dia, COUNT(*) FROM vagas "
              "GROUP BY dia HAVING COUNT(*) > 10 ORDER BY dia", True),
    Exercicio(70, "agregação filtrada", "Júnior ou estágio por empresa",
              "Para cada empresa com ao menos 1 vaga `estágio` ou `júnior/trainee`, devolva `empresa` e "
              "quantas vagas de entrada ela tem (use FILTER com IN). Ordem: mais vagas primeiro, "
              "depois `empresa`.",
              "FILTER (WHERE nivel IN (...)) e HAVING sobre o mesmo filtro",
              "SELECT empresa, COUNT(*) FILTER (WHERE nivel IN ('estágio', 'júnior/trainee')) "
              "FROM vagas GROUP BY empresa "
              "HAVING COUNT(*) FILTER (WHERE nivel IN ('estágio', 'júnior/trainee')) >= 1 "
              "ORDER BY 2 DESC, empresa", True),
    Exercicio(71, "cte", "Empresas acima da média",
              "Liste `empresa` e quantas vagas ela tem, só das empresas com mais vagas que a média "
              "por empresa. Use WITH. Ordem: mais vagas primeiro, depois `empresa`.",
              "WITH por_empresa AS (...) e compare com (SELECT AVG(n) FROM por_empresa)",
              "WITH por_empresa AS (SELECT empresa, COUNT(*) AS n FROM vagas GROUP BY empresa) "
              "SELECT empresa, n FROM por_empresa WHERE n > (SELECT AVG(n) FROM por_empresa) "
              "ORDER BY n DESC, empresa", True),
    Exercicio(72, "cte", "Skills das vagas remotas",
              "Use um WITH com os `id` das vagas remotas e liste as 5 `skill` mais pedidas nelas, com "
              "a contagem. Ordem: mais vagas primeiro, depois `skill`.",
              "WITH remotas AS (SELECT id ...) JOIN vaga_skill, LIMIT 5",
              "WITH remotas AS (SELECT id FROM vagas WHERE modelo = 'remoto') "
              "SELECT s.skill, COUNT(*) FROM vaga_skill s JOIN remotas r ON r.id = s.id "
              "GROUP BY s.skill ORDER BY 2 DESC, s.skill LIMIT 5", True),
    Exercicio(73, "cte", "Duas CTEs: total e remotas por nível",
              "Com duas CTEs, devolva `nivel`, o total de vagas do nível e quantas delas são remotas "
              "(0 se nenhuma). Ordem por `nivel`.",
              "uma CTE com o total, outra com as remotas, LEFT JOIN e COALESCE",
              "WITH total AS (SELECT nivel, COUNT(*) AS n FROM vagas GROUP BY nivel), "
              "rem AS (SELECT nivel, COUNT(*) AS n FROM vagas WHERE modelo = 'remoto' GROUP BY nivel) "
              "SELECT t.nivel, t.n, COALESCE(r.n, 0) FROM total t LEFT JOIN rem r ON r.nivel = t.nivel "
              "ORDER BY t.nivel", True),
    Exercicio(74, "cte", "Empresa líder de cada nível",
              "Para cada `nivel`, devolva a empresa com mais vagas nele e a quantidade (em empate, a "
              "primeira em ordem alfabética). Ordem por `nivel`.",
              "CTE que conta por nivel e empresa, outra com ROW_NUMBER() OVER (PARTITION BY nivel ...)",
              "WITH c AS (SELECT nivel, empresa, COUNT(*) AS n FROM vagas GROUP BY nivel, empresa), "
              "r AS (SELECT nivel, empresa, n, ROW_NUMBER() OVER (PARTITION BY nivel "
              "ORDER BY n DESC, empresa) AS rn FROM c) "
              "SELECT nivel, empresa, n FROM r WHERE rn = 1 ORDER BY nivel", True),
    Exercicio(75, "cte", "Dias acima da média",
              "Liste os dias (`CAST(publicada AS DATE)`) com mais vagas que a média diária, com a "
              "quantidade. Ordem por data.",
              "WITH d AS (SELECT CAST(publicada AS DATE) AS dia, COUNT(*) AS n ...)",
              "WITH d AS (SELECT CAST(publicada AS DATE) AS dia, COUNT(*) AS n FROM vagas GROUP BY dia) "
              "SELECT dia, n FROM d WHERE n > (SELECT AVG(n) FROM d) ORDER BY dia", True),
    Exercicio(76, "rollup", "Vagas por modelo com total",
              "Devolva `modelo` e a quantidade de vagas, mais uma linha final com o total geral "
              "(`modelo` NULL). Use GROUP BY ROLLUP. Ordem: modelos em ordem alfabética, total por último.",
              "GROUP BY ROLLUP(modelo) e ORDER BY GROUPING(modelo), modelo",
              "SELECT modelo, COUNT(*) FROM vagas GROUP BY ROLLUP(modelo) "
              "ORDER BY GROUPING(modelo), modelo", True),
    Exercicio(77, "rollup", "Nível e modelo com subtotais",
              "Devolva `nivel`, `modelo` e a quantidade, com subtotal por nível e total geral "
              "(GROUP BY ROLLUP(nivel, modelo)). Ordem: GROUPING(nivel), nivel, GROUPING(modelo), modelo.",
              "ROLLUP(nivel, modelo) gera os subtotais por nivel e o total",
              "SELECT nivel, modelo, COUNT(*) FROM vagas GROUP BY ROLLUP(nivel, modelo) "
              "ORDER BY GROUPING(nivel), nivel, GROUPING(modelo), modelo", True),
    Exercicio(78, "rollup", "Rótulo TOTAL",
              "Como o 76, mas troque o NULL do total geral pelo texto 'TOTAL' na coluna `modelo`. "
              "Ordem: modelos em ordem alfabética, 'TOTAL' por último.",
              "COALESCE(modelo, 'TOTAL') e ORDER BY GROUPING(modelo), modelo",
              "SELECT COALESCE(modelo, 'TOTAL') AS modelo, COUNT(*) FROM vagas GROUP BY ROLLUP(modelo) "
              "ORDER BY GROUPING(modelo), modelo", True),
    Exercicio(79, "cte", "Sequência com WITH RECURSIVE",
              "Gere os números de 1 a 5 com `WITH RECURSIVE` e devolva cada número e o seu quadrado. "
              "Ordem pelo número.",
              "WITH RECURSIVE n(i) AS (SELECT 1 UNION ALL SELECT i + 1 FROM n WHERE i < 5)",
              "WITH RECURSIVE n(i) AS (SELECT 1 UNION ALL SELECT i + 1 FROM n WHERE i < 5) "
              "SELECT i, i * i FROM n ORDER BY i", True),
    Exercicio(80, "rollup", "Remotas por estado com total",
              "Use um WITH com as vagas remotas que têm `uf` e devolva `uf`, a quantidade e uma linha "
              "final com o total (ROLLUP). Ordem: estados com mais vagas primeiro, depois `uf`, total por último.",
              "WITH rem AS (...) SELECT uf, COUNT(*) FROM rem GROUP BY ROLLUP(uf)",
              "WITH rem AS (SELECT uf FROM vagas WHERE modelo = 'remoto' AND uf IS NOT NULL) "
              "SELECT uf, COUNT(*) FROM rem GROUP BY ROLLUP(uf) "
              "ORDER BY GROUPING(uf), 2 DESC, uf", True),
    Exercicio(81, "derivadas", "Média de vagas por empresa",
              "Qual a média de vagas por empresa? Use uma subconsulta no FROM que conta por empresa. "
              "Uma coluna, arredondada para 2 casas.",
              "SELECT ROUND(AVG(n), 2) FROM (SELECT COUNT(*) AS n ... GROUP BY empresa) t",
              "SELECT ROUND(AVG(n), 2) FROM (SELECT COUNT(*) AS n FROM vagas GROUP BY empresa) t"),
    Exercicio(82, "derivadas", "Recorde de vagas de uma empresa",
              "Quantas vagas tem a empresa que mais contrata? Use uma subconsulta no FROM. Uma coluna.",
              "MAX(n) sobre uma tabela derivada que conta por empresa",
              "SELECT MAX(n) FROM (SELECT COUNT(*) AS n FROM vagas GROUP BY empresa) t"),
    Exercicio(83, "derivadas", "Empresas por tamanho",
              "Quantas empresas têm 1 vaga, 2 vagas, 3 vagas...? Colunas: `vagas` e `empresas`. "
              "Ordem por `vagas`.",
              "agrupe duas vezes: primeiro por empresa (no FROM), depois pelo número de vagas",
              "SELECT n AS vagas, COUNT(*) AS empresas FROM "
              "(SELECT empresa, COUNT(*) AS n FROM vagas GROUP BY empresa) t GROUP BY n ORDER BY n", True),
    Exercicio(84, "derivadas", "Skills por vaga, em média",
              "Em média, quantas skills cada vaga pede (considere só vagas que aparecem em `vaga_skill`)? "
              "Uma coluna, arredondada para 2 casas.",
              "conte por id numa subconsulta no FROM e tire a média",
              "SELECT ROUND(AVG(k), 2) FROM (SELECT COUNT(*) AS k FROM vaga_skill GROUP BY id) t"),
    Exercicio(85, "derivadas", "Vagas com 5 skills ou mais",
              "Quantas vagas pedem 5 skills ou mais? Use uma subconsulta no FROM com HAVING. Uma coluna.",
              "SELECT COUNT(*) FROM (SELECT id FROM vaga_skill GROUP BY id HAVING COUNT(*) >= 5) t",
              "SELECT COUNT(*) FROM (SELECT id FROM vaga_skill GROUP BY id HAVING COUNT(*) >= 5) t"),
    Exercicio(86, "derivadas", "Vagas que pedem SQL (IN)",
              "Liste `titulo` e `empresa` das vagas que pedem a skill 'SQL', usando IN com subconsulta "
              "(sem JOIN). Ordem: `empresa`, depois `titulo`.",
              "WHERE id IN (SELECT id FROM vaga_skill WHERE skill = '...')",
              "SELECT titulo, empresa FROM vagas WHERE id IN (SELECT id FROM vaga_skill WHERE skill = 'SQL') "
              "ORDER BY empresa, titulo", True),
    Exercicio(87, "derivadas", "Empresas sem vaga remota (NOT IN)",
              "Quantas empresas diferentes não têm nenhuma vaga remota? Use NOT IN com subconsulta. "
              "Uma coluna.",
              "NOT IN quebra se a subconsulta devolver NULL: filtre IS NOT NULL dentro dela",
              "SELECT COUNT(DISTINCT empresa) FROM vagas WHERE empresa NOT IN "
              "(SELECT empresa FROM vagas WHERE modelo = 'remoto' AND empresa IS NOT NULL)"),
    Exercicio(88, "derivadas", "Empresas líderes (>= ALL)",
              "Liste a(s) `empresa`(s) com o maior número de vagas, usando `>= ALL` com subconsulta "
              "no HAVING. Ordem por `empresa`.",
              "HAVING COUNT(*) >= ALL (SELECT COUNT(*) FROM vagas GROUP BY empresa)",
              "SELECT empresa FROM vagas GROUP BY empresa "
              "HAVING COUNT(*) >= ALL (SELECT COUNT(*) FROM vagas GROUP BY empresa) ORDER BY empresa", True),
    Exercicio(89, "derivadas", "Vagas de quem contrata estagiário",
              "Quantas vagas pertencem a empresas que têm pelo menos uma vaga de `estágio`? Use IN. "
              "Uma coluna.",
              "WHERE empresa IN (SELECT empresa FROM vagas WHERE nivel = '...')",
              "SELECT COUNT(*) FROM vagas WHERE empresa IN (SELECT empresa FROM vagas WHERE nivel = 'estágio')"),
    Exercicio(90, "derivadas", "Skills acima da média de pedidos",
              "Liste `skill` e em quantas vagas aparece, só das skills pedidas em mais vagas que a média "
              "por skill. Ordem: mais vagas primeiro, depois `skill`.",
              "tabela derivada no FROM e, no WHERE, uma subconsulta que também calcula a média",
              "SELECT skill, n FROM (SELECT skill, COUNT(*) AS n FROM vaga_skill GROUP BY skill) t "
              "WHERE n > (SELECT AVG(c) FROM (SELECT COUNT(*) AS c FROM vaga_skill GROUP BY skill) u) "
              "ORDER BY n DESC, skill", True),
    Exercicio(91, "case", "Vagas de entrada ou não",
              "Separe as vagas em dois grupos com CASE WHEN: 'entrada' (`nivel` 'estágio' ou 'júnior/trainee') "
              "e 'outras'. Devolva o grupo e quantas vagas tem em cada, em ordem de grupo.",
              "CASE WHEN nivel IN (...) THEN 'entrada' ELSE 'outras' END, e GROUP BY pelo mesmo CASE (ou posição 1)",
              "SELECT CASE WHEN nivel IN ('estágio', 'júnior/trainee') THEN 'entrada' ELSE 'outras' END AS grupo, "
              "COUNT(*) FROM vagas GROUP BY 1 ORDER BY 1", True),
    Exercicio(92, "case", "Modelos lado a lado",
              "Em UMA linha e três colunas, devolva quantas vagas são remotas, híbridas e presenciais "
              "(nessa ordem), somando CASE WHEN.",
              "SUM(CASE WHEN modelo = '...' THEN 1 ELSE 0 END), uma vez por modelo",
              "SELECT SUM(CASE WHEN modelo = 'remoto' THEN 1 ELSE 0 END), "
              "SUM(CASE WHEN modelo = 'híbrido' THEN 1 ELSE 0 END), "
              "SUM(CASE WHEN modelo = 'presencial' THEN 1 ELSE 0 END) FROM vagas"),
    Exercicio(93, "case", "Vagas por região",
              "Classifique cada vaga pela `uf`: 'SP' se for 'São Paulo', 'sem estado' se for NULL e "
              "'outros estados' nos demais. Devolva a região e o total, mais vagas primeiro e depois a região.",
              "teste IS NULL antes de comparar; NULL = 'x' nunca é verdadeiro",
              "SELECT CASE WHEN uf IS NULL THEN 'sem estado' WHEN uf = 'São Paulo' THEN 'SP' "
              "ELSE 'outros estados' END AS regiao, COUNT(*) AS total FROM vagas "
              "GROUP BY 1 ORDER BY total DESC, regiao", True),
    Exercicio(94, "case", "Percentual de vagas remotas",
              "Qual a porcentagem de vagas remotas sobre o total? Uma coluna, arredondada para 1 casa.",
              "100.0 * SUM(CASE ...) / COUNT(*); o 100.0 evita divisão inteira",
              "SELECT ROUND(100.0 * SUM(CASE WHEN modelo = 'remoto' THEN 1 ELSE 0 END) / COUNT(*), 1) FROM vagas"),
    Exercicio(95, "case", "Ordem do nível, não alfabética",
              "Liste `titulo` e `nivel` das vagas de 'estágio' e 'júnior/trainee', estágio primeiro, "
              "depois júnior/trainee e, dentro de cada um, por `titulo`.",
              "ORDER BY aceita CASE: dê 1 para estágio e 2 para júnior/trainee",
              "SELECT titulo, nivel FROM vagas WHERE nivel IN ('estágio', 'júnior/trainee') "
              "ORDER BY CASE nivel WHEN 'estágio' THEN 1 ELSE 2 END, titulo", True),
    Exercicio(96, "case", "Faixas de skills por vaga",
              "Conte as skills de cada vaga e classifique em 'poucas' (até 2), 'médias' (3 ou 4) e "
              "'muitas' (5 ou mais). Devolva a faixa e quantas vagas caem nela, em ordem de faixa.",
              "subconsulta no FROM com COUNT(*) por id, e o CASE na consulta de fora",
              "SELECT CASE WHEN k <= 2 THEN 'poucas' WHEN k <= 4 THEN 'médias' ELSE 'muitas' END AS faixa, "
              "COUNT(*) FROM (SELECT id, COUNT(*) AS k FROM vaga_skill GROUP BY id) t GROUP BY 1 ORDER BY 1", True),
    Exercicio(97, "case", "Cidade que falta",
              "Das vagas híbridas, liste `titulo` e a cidade, trocando a cidade NULL por 'não informada'. "
              "Ordem: `titulo`, depois a cidade.",
              "CASE WHEN cidade IS NULL THEN '...' ELSE cidade END",
              "SELECT titulo, CASE WHEN cidade IS NULL THEN 'não informada' ELSE cidade END AS local "
              "FROM vagas WHERE modelo = 'híbrido' ORDER BY titulo, local", True),
    Exercicio(98, "case", "Vagas que pedem SQL e Python",
              "Quantas vagas pedem as duas skills, 'SQL' e 'Python'? Agrupe `vaga_skill` por `id`, filtre no "
              "HAVING com SUM(CASE ...) e conte o resultado. Uma coluna.",
              "uma SUM(CASE WHEN skill = '...' THEN 1 ELSE 0 END) > 0 para cada skill, ligadas por AND",
              "SELECT COUNT(*) FROM (SELECT id FROM vaga_skill GROUP BY id "
              "HAVING SUM(CASE WHEN skill = 'SQL' THEN 1 ELSE 0 END) > 0 "
              "AND SUM(CASE WHEN skill = 'Python' THEN 1 ELSE 0 END) > 0) t"),
    Exercicio(99, "case", "Prioridade de candidatura",
              "Dê prioridade a cada vaga: 'alta' se for de entrada ('estágio' ou 'júnior/trainee') e remota, "
              "'média' se for de entrada e não remota, 'baixa' nas demais. Devolva a prioridade e o total, "
              "na ordem alta, média, baixa.",
              "o primeiro WHEN verdadeiro vale; ordene com outro CASE (ou MIN) em vez de ordem alfabética",
              "SELECT CASE WHEN nivel IN ('estágio', 'júnior/trainee') AND modelo = 'remoto' THEN 'alta' "
              "WHEN nivel IN ('estágio', 'júnior/trainee') THEN 'média' ELSE 'baixa' END AS prioridade, "
              "COUNT(*) FROM vagas GROUP BY 1 "
              "ORDER BY CASE prioridade WHEN 'alta' THEN 1 WHEN 'média' THEN 2 ELSE 3 END", True),
    Exercicio(100, "case", "Remotas primeiro",
              "Liste `titulo` e `modelo` das 5 primeiras vagas quando as remotas vêm antes das outras e, "
              "dentro de cada grupo, por `titulo` e `empresa`.",
              "ORDER BY CASE WHEN modelo = 'remoto' THEN 0 ELSE 1 END, titulo, empresa, depois LIMIT 5",
              "SELECT titulo, modelo FROM vagas "
              "ORDER BY CASE WHEN modelo = 'remoto' THEN 0 ELSE 1 END, titulo, empresa LIMIT 5", True),
    Exercicio(101, "junções", "Pares de skills juntas",
              "Quais pares de skills aparecem juntos na mesma vaga? Liste os 5 pares mais frequentes. "
              "Colunas: `a`, `b`, `total`, com `a` antes de `b` em ordem alfabética. "
              "Desempate por `a` e depois `b`.",
              "junte vaga_skill com ela mesma pelo `id` e use s1.skill < s2.skill para não repetir o par",
              "SELECT s1.skill AS a, s2.skill AS b, COUNT(*) AS total FROM vaga_skill s1 "
              "JOIN vaga_skill s2 ON s1.id = s2.id AND s1.skill < s2.skill "
              "GROUP BY a, b ORDER BY total DESC, a, b LIMIT 5", True),
    Exercicio(102, "junções", "Vagas com SQL e Python (junção dupla)",
              "Liste `titulo` das vagas que pedem 'SQL' e também 'Python', usando duas junções com "
              "`vaga_skill` (uma por skill). Ordem alfabética.",
              "JOIN vaga_skill a ON a.id = v.id AND a.skill = 'SQL' e outro JOIN com 'Python'",
              "SELECT v.titulo FROM vagas v "
              "JOIN vaga_skill a ON a.id = v.id AND a.skill = 'SQL' "
              "JOIN vaga_skill b ON b.id = v.id AND b.skill = 'Python' ORDER BY v.titulo", True),
    Exercicio(103, "junções", "Empresas com vaga remota e presencial",
              "Liste as `empresa` que têm ao mesmo tempo uma vaga remota e uma presencial. "
              "Cada empresa uma vez, em ordem alfabética.",
              "auto-junção: vagas r JOIN vagas p ON r.empresa = p.empresa, com um modelo em cada lado",
              "SELECT DISTINCT r.empresa FROM vagas r "
              "JOIN vagas p ON p.empresa = r.empresa AND r.modelo = 'remoto' AND p.modelo = 'presencial' "
              "ORDER BY r.empresa", True),
    Exercicio(104, "junções", "Skill mais pedida em vagas remotas",
              "Quais são as 3 skills mais pedidas em vagas remotas? Colunas: `skill`, `total`. "
              "Desempate por `skill`.",
              "JOIN entre vagas e vaga_skill, filtre modelo = 'remoto'",
              "SELECT s.skill, COUNT(*) AS total FROM vagas v JOIN vaga_skill s ON s.id = v.id "
              "WHERE v.modelo = 'remoto' GROUP BY s.skill ORDER BY total DESC, s.skill LIMIT 3", True),
    Exercicio(105, "junções", "Vagas sem nenhuma skill",
              "Quantas vagas não têm nenhuma linha em `vaga_skill`? Use LEFT JOIN. Uma coluna.",
              "LEFT JOIN ... WHERE s.id IS NULL",
              "SELECT COUNT(*) FROM vagas v LEFT JOIN vaga_skill s ON s.id = v.id WHERE s.id IS NULL"),
    Exercicio(106, "junções", "Skills por vaga, média por nível",
              "Para cada `nivel`, qual é a média de skills por vaga (só vagas que têm skill), com 1 casa "
              "decimal? Colunas: `nivel`, `media`. Ordem por `media` decrescente e `nivel`.",
              "primeiro conte skills por vaga numa subconsulta, depois junte com vagas e use AVG",
              "SELECT v.nivel, ROUND(AVG(c.n), 1) AS media FROM vagas v "
              "JOIN (SELECT id, COUNT(*) AS n FROM vaga_skill GROUP BY id) c ON c.id = v.id "
              "GROUP BY v.nivel ORDER BY media DESC, v.nivel", True),
    Exercicio(107, "junções", "Empresas e skills distintas",
              "Quantas skills distintas cada empresa pede nas suas vagas? Liste as 5 empresas com mais "
              "skills distintas. Colunas: `empresa`, `skills`. Desempate por `empresa`.",
              "COUNT(DISTINCT s.skill) depois do JOIN, GROUP BY empresa",
              "SELECT v.empresa, COUNT(DISTINCT s.skill) AS skills FROM vagas v "
              "JOIN vaga_skill s ON s.id = v.id GROUP BY v.empresa ORDER BY skills DESC, v.empresa LIMIT 5",
              True),
    Exercicio(108, "junções", "Skills de estágio e de júnior",
              "Liste as skills pedidas ao mesmo tempo em alguma vaga de 'estágio' e em alguma vaga de "
              "'júnior/trainee'. Ordem alfabética.",
              "GROUP BY skill HAVING com SUM(CASE ...) > 0 para cada nível (ou INTERSECT)",
              "SELECT s.skill FROM vaga_skill s JOIN vagas v ON v.id = s.id GROUP BY s.skill "
              "HAVING SUM(CASE WHEN v.nivel = 'estágio' THEN 1 ELSE 0 END) > 0 "
              "AND SUM(CASE WHEN v.nivel = 'júnior/trainee' THEN 1 ELSE 0 END) > 0 "
              "ORDER BY s.skill", True),
    Exercicio(109, "junções", "Mais de uma vaga no mesmo dia",
              "Liste as empresas que publicaram mais de uma vaga no mesmo dia, com a data. "
              "Colunas: `empresa`, `publicada`, `total`. Ordem: `total` decrescente, `empresa`, `publicada`; "
              "só as 5 primeiras linhas.",
              "GROUP BY empresa, publicada HAVING COUNT(*) > 1",
              "SELECT empresa, publicada, COUNT(*) AS total FROM vagas GROUP BY empresa, publicada "
              "HAVING COUNT(*) > 1 ORDER BY total DESC, empresa, publicada LIMIT 5", True),
    Exercicio(110, "junções", "Vagas da mesma empresa e cidade",
              "Liste pares de vagas (`a`, `b`: os `id`) da mesma empresa e mesma cidade, com `a` menor que "
              "`b`. Ordem por `a` e `b`; só as 5 primeiras linhas. Ignore cidades NULL.",
              "auto-junção em empresa e cidade, v1.id < v2.id evita par repetido",
              "SELECT v1.id AS a, v2.id AS b FROM vagas v1 JOIN vagas v2 "
              "ON v1.empresa = v2.empresa AND v1.cidade = v2.cidade AND v1.id < v2.id "
              "ORDER BY a, b LIMIT 5", True),
    Exercicio(111, "texto", "Python no título, sem ligar para maiúsculas",
              "Liste o `id` das vagas cujo `titulo` contém 'python' (maiúscula ou minúscula). "
              "Ordem por `id`; só as 4 primeiras linhas.",
              "ILIKE '%python%' ignora maiúsculas; LIKE não",
              "SELECT id FROM vagas WHERE titulo ILIKE '%python%' ORDER BY id LIMIT 4", True),
    Exercicio(112, "texto", "Títulos que começam com Engenheir ou Analista",
              "Quantas vagas têm `titulo` começando com 'Engenheir' ou 'Analista'? Uma coluna.",
              "regexp_matches(titulo, '^(Engenheir|Analista)'); o ^ prende no começo do texto",
              "SELECT COUNT(*) FROM vagas WHERE regexp_matches(titulo, '^(Engenheir|Analista)')"),
    Exercicio(113, "texto", "Marca de gênero no título",
              "Quantas vagas têm '(a)' ou '(o)' no `titulo`, como em 'Engenheiro(a)'? Uma coluna.",
              "os parênteses são especiais na regexp: escape com \\\\( e \\\\), ou use LIKE '%(a)%'",
              "SELECT COUNT(*) FROM vagas WHERE titulo LIKE '%(a)%' OR titulo LIKE '%(o)%'"),
    Exercicio(114, "texto", "Primeira palavra do título",
              "Quais são as 5 primeiras palavras de `titulo` mais comuns (a palavra antes do primeiro espaço)? "
              "Colunas: `palavra`, `total`. Ordem: `total` decrescente e `palavra`.",
              "split_part(titulo, ' ', 1) pega a primeira palavra; depois GROUP BY",
              "SELECT split_part(titulo, ' ', 1) AS palavra, COUNT(*) AS total FROM vagas "
              "GROUP BY palavra ORDER BY total DESC, palavra LIMIT 5", True),
    Exercicio(115, "texto", "Títulos com barra vertical, por nível",
              "Entre as vagas com '|' no `titulo`, quantas há em cada `nivel`? "
              "Colunas: `nivel`, `total`. Ordem: `total` decrescente e `nivel`.",
              "LIKE '%|%' no WHERE e GROUP BY nivel",
              "SELECT nivel, COUNT(*) AS total FROM vagas WHERE titulo LIKE '%|%' "
              "GROUP BY nivel ORDER BY total DESC, nivel", True),
    Exercicio(116, "texto", "Os títulos mais longos",
              "Liste as 3 vagas de `titulo` mais longo. Colunas: `id`, `tamanho` (número de caracteres). "
              "Ordem: `tamanho` decrescente e `id`.",
              "length(titulo) conta caracteres",
              "SELECT id, length(titulo) AS tamanho FROM vagas ORDER BY tamanho DESC, id LIMIT 3", True),
    Exercicio(117, "texto", "Skills de cada vaga numa linha só",
              "Para as vagas com `id` de 1 a 3, junte as skills numa única coluna de texto separada por ', ' "
              "e em ordem alfabética. Colunas: `id`, `skills`. Ordem por `id`.",
              "string_agg(skill, ', ' ORDER BY skill) com GROUP BY id",
              "SELECT v.id, string_agg(s.skill, ', ' ORDER BY s.skill) AS skills FROM vagas v "
              "JOIN vaga_skill s ON s.id = v.id WHERE v.id <= 3 GROUP BY v.id ORDER BY v.id", True),
    Exercicio(118, "texto", "Empresas com mais de um nível",
              "Liste as 5 primeiras empresas (em ordem alfabética) que têm vagas em mais de um `nivel`, "
              "com os níveis distintos numa coluna de texto separada por ', ' e em ordem alfabética. "
              "Colunas: `empresa`, `niveis`.",
              "string_agg(DISTINCT nivel, ', ' ORDER BY nivel) e HAVING COUNT(DISTINCT nivel) > 1",
              "SELECT empresa, string_agg(DISTINCT nivel, ', ' ORDER BY nivel) AS niveis FROM vagas "
              "GROUP BY empresa HAVING COUNT(DISTINCT nivel) > 1 ORDER BY empresa LIMIT 5", True),
    Exercicio(119, "texto", "Empresas grandes e as cidades onde contratam",
              "Para as empresas com 4 ou mais vagas, mostre quantas vagas e as cidades distintas numa coluna "
              "de texto ', ' em ordem alfabética (string_agg ignora NULL; se todas forem NULL o resultado é NULL). "
              "Colunas: `empresa`, `vagas`, `cidades`. Ordem: `vagas` decrescente e `empresa`; só 5 linhas.",
              "string_agg(DISTINCT cidade, ', ' ORDER BY cidade) com HAVING COUNT(*) >= 4",
              "SELECT empresa, COUNT(*) AS vagas, string_agg(DISTINCT cidade, ', ' ORDER BY cidade) AS cidades "
              "FROM vagas GROUP BY empresa HAVING COUNT(*) >= 4 ORDER BY vagas DESC, empresa LIMIT 5", True),
    Exercicio(120, "texto", "Títulos todos em maiúsculas",
              "Liste `id` e `titulo` das vagas cujo `titulo` está todo em maiúsculas. Ordem por `id`; "
              "só as 5 primeiras linhas.",
              "titulo = upper(titulo)",
              "SELECT id, titulo FROM vagas WHERE titulo = upper(titulo) ORDER BY id LIMIT 5", True),
    Exercicio(121, "datas", "Vagas por semana",
              "Conte as vagas por semana de `publicada` (a segunda-feira que abre a semana). "
              "Colunas: `semana` (tipo DATE), `total`. Ordem por `semana`.",
              "date_trunc('week', publicada) devolve a segunda-feira; use ::DATE para tirar a hora",
              "SELECT date_trunc('week', publicada)::DATE AS semana, COUNT(*) AS total FROM vagas "
              "GROUP BY semana ORDER BY semana", True),
    Exercicio(122, "datas", "Janela de coleta em dias",
              "Quantos dias separam a primeira da última data de `publicada`? Coluna: `dias`.",
              "date_diff('day', MIN(publicada), MAX(publicada))",
              "SELECT date_diff('day', MIN(publicada), MAX(publicada)) AS dias FROM vagas", True),
    Exercicio(123, "datas", "Vagas por mês",
              "Conte as vagas por mês de `publicada`, no formato AAAA-MM. Colunas: `mes`, `total`. "
              "Ordem por `mes`.",
              "strftime(publicada, '%Y-%m')",
              "SELECT strftime(publicada, '%Y-%m') AS mes, COUNT(*) AS total FROM vagas "
              "GROUP BY mes ORDER BY mes", True),
    Exercicio(124, "datas", "Dia da semana com mais vagas",
              "Conte as vagas por dia da semana de `publicada` (nome em inglês, como o DuckDB devolve). "
              "Colunas: `dia`, `total`. Ordem: `total` decrescente e `dia`.",
              "dayname(publicada)",
              "SELECT dayname(publicada) AS dia, COUNT(*) AS total FROM vagas "
              "GROUP BY dia ORDER BY total DESC, dia", True),
    Exercicio(125, "datas", "Estágios da última semana",
              "Liste `id` e `titulo` das vagas de nível `estágio` publicadas nos 7 dias que terminam em "
              "2026-10-19 (inclusive o dia 19). Ordem por `id`.",
              "publicada >= DATE '2026-10-19' - INTERVAL 7 DAY",
              "SELECT id, titulo FROM vagas WHERE publicada >= DATE '2026-10-19' - INTERVAL 7 DAY "
              "AND nivel = 'estágio' ORDER BY id", True),
    Exercicio(126, "datas", "Prazo de 30 dias",
              "Para as 3 primeiras vagas por `id`, calcule a data 30 dias depois de `publicada`. "
              "Colunas: `id`, `vence` (tipo DATE). Ordem por `id`.",
              "publicada + INTERVAL 30 DAY devolve data e hora; use ::DATE",
              "SELECT id, (publicada + INTERVAL 30 DAY)::DATE AS vence FROM vagas ORDER BY id LIMIT 3", True),
    Exercicio(127, "datas", "Publicações em fim de semana",
              "Liste as datas de `publicada` que caem em sábado ou domingo e quantas vagas cada uma tem. "
              "Colunas: `publicada`, `total`. Ordem por `publicada`.",
              "dayofweek(publicada): 0 é domingo e 6 é sábado",
              "SELECT publicada, COUNT(*) AS total FROM vagas WHERE dayofweek(publicada) IN (0, 6) "
              "GROUP BY publicada ORDER BY publicada", True),
    Exercicio(128, "datas", "Empresas que publicam há mais tempo",
              "Entre as empresas com vagas em mais de uma data, mostre as 5 com maior intervalo em dias "
              "entre a primeira e a última `publicada`. Colunas: `empresa`, `dias`. "
              "Ordem: `dias` decrescente e `empresa`.",
              "date_diff('day', MIN(publicada), MAX(publicada)) com HAVING COUNT(DISTINCT publicada) > 1",
              "SELECT empresa, date_diff('day', MIN(publicada), MAX(publicada)) AS dias FROM vagas "
              "GROUP BY empresa HAVING COUNT(DISTINCT publicada) > 1 ORDER BY dias DESC, empresa LIMIT 5", True),
    Exercicio(129, "datas", "Acumulado por dia",
              "Para as 5 primeiras datas de `publicada`, mostre o total do dia e o total acumulado "
              "desde o começo. Colunas: `publicada`, `total`, `acumulado`. Ordem por `publicada`.",
              "SUM(COUNT(*)) OVER (ORDER BY publicada) sobre o GROUP BY",
              "SELECT publicada, COUNT(*) AS total, SUM(COUNT(*)) OVER (ORDER BY publicada) AS acumulado "
              "FROM vagas GROUP BY publicada ORDER BY publicada LIMIT 5", True),
    Exercicio(130, "datas", "Variação em relação ao dia anterior",
              "Para as 5 primeiras datas de `publicada`, mostre o total do dia e a diferença para o dia "
              "anterior (NULL no primeiro). Colunas: `publicada`, `total`, `variacao`. Ordem por `publicada`.",
              "LAG(total) OVER (ORDER BY publicada) sobre uma subconsulta no FROM",
              "SELECT publicada, total, total - LAG(total) OVER (ORDER BY publicada) AS variacao FROM "
              "(SELECT publicada, COUNT(*) AS total FROM vagas GROUP BY publicada) "
              "ORDER BY publicada LIMIT 5", True),
    Exercicio(131, "ranking", "Quartis de empresas por volume",
              "Para as empresas com mais vagas, mostre o quartil (1 a 4) de cada uma pelo total de vagas, "
              "do maior para o menor. Colunas: `empresa`, `total`, `quartil`. Só as 8 primeiras linhas. "
              "Ordem: `total` decrescente e `empresa`.",
              "NTILE(4) OVER (ORDER BY total DESC) sobre uma subconsulta no FROM",
              "SELECT empresa, total, NTILE(4) OVER (ORDER BY total DESC, empresa) AS quartil FROM "
              "(SELECT empresa, COUNT(*) AS total FROM vagas GROUP BY empresa) "
              "ORDER BY total DESC, empresa LIMIT 8", True),
    Exercicio(132, "ranking", "Posição sem buracos",
              "Rankeie as cidades pelo total de vagas com DENSE_RANK (empates dividem a posição e não "
              "pulam números). Colunas: `cidade`, `total`, `posicao`. Só as 8 primeiras linhas. "
              "Ordem: `posicao` e `cidade`.",
              "DENSE_RANK() OVER (ORDER BY total DESC)",
              "SELECT cidade, total, DENSE_RANK() OVER (ORDER BY total DESC) AS posicao FROM "
              "(SELECT cidade, COUNT(*) AS total FROM vagas WHERE cidade IS NOT NULL GROUP BY cidade) "
              "ORDER BY posicao, cidade LIMIT 8", True),
    Exercicio(133, "ranking", "Percentil de cada empresa",
              "Mostre o `PERCENT_RANK` (arredondado a 2 casas) das 6 empresas com mais vagas, entre todas "
              "as empresas. Colunas: `empresa`, `total`, `pct`. Ordem: `total` decrescente e `empresa`.",
              "ROUND(PERCENT_RANK() OVER (ORDER BY total), 2)",
              "SELECT empresa, total, ROUND(PERCENT_RANK() OVER (ORDER BY total), 2) AS pct FROM "
              "(SELECT empresa, COUNT(*) AS total FROM vagas GROUP BY empresa) "
              "ORDER BY total DESC, empresa LIMIT 6", True),
    Exercicio(134, "ranking", "Maior empresa de cada estado",
              "Para cada `uf` (sem nulos), a empresa com mais vagas e o total. Em empate, a primeira em "
              "ordem alfabética. Colunas: `uf`, `empresa`, `total`. Ordem por `uf`.",
              "ROW_NUMBER() OVER (PARTITION BY uf ORDER BY total DESC, empresa) e filtrar rn = 1",
              "SELECT uf, empresa, total FROM (SELECT uf, empresa, COUNT(*) AS total, "
              "ROW_NUMBER() OVER (PARTITION BY uf ORDER BY COUNT(*) DESC, empresa) AS rn FROM vagas "
              "WHERE uf IS NOT NULL GROUP BY uf, empresa) WHERE rn = 1 ORDER BY uf", True),
    Exercicio(135, "ranking", "Distância para a maior empresa",
              "Para as 5 empresas com mais vagas, mostre quantas vagas faltam para alcançar a primeira. "
              "Colunas: `empresa`, `total`, `falta`. Ordem: `total` decrescente e `empresa`.",
              "FIRST_VALUE(total) OVER (ORDER BY total DESC, empresa) - total",
              "SELECT empresa, total, FIRST_VALUE(total) OVER (ORDER BY total DESC, empresa) - total AS falta "
              "FROM (SELECT empresa, COUNT(*) AS total FROM vagas GROUP BY empresa) "
              "ORDER BY total DESC, empresa LIMIT 5", True),
    Exercicio(136, "ranking", "Próxima data com vagas",
              "Para as 5 primeiras datas de `publicada`, mostre também a data seguinte que tem vagas "
              "(NULL na última). Colunas: `publicada`, `proxima`. Ordem por `publicada`.",
              "LEAD(publicada) OVER (ORDER BY publicada) sobre as datas distintas",
              "SELECT publicada, LEAD(publicada) OVER (ORDER BY publicada) AS proxima FROM "
              "(SELECT DISTINCT publicada FROM vagas) ORDER BY publicada LIMIT 5", True),
    Exercicio(137, "ranking", "Média móvel de 3 dias",
              "Para as 5 primeiras datas de `publicada`, mostre o total do dia e a média das vagas "
              "do dia e dos 2 dias anteriores (arredondada a 1 casa). Colunas: `publicada`, `total`, `media3`. "
              "Ordem por `publicada`.",
              "AVG(total) OVER (ORDER BY publicada ROWS BETWEEN 2 PRECEDING AND CURRENT ROW)",
              "SELECT publicada, total, ROUND(AVG(total) OVER (ORDER BY publicada "
              "ROWS BETWEEN 2 PRECEDING AND CURRENT ROW), 1) AS media3 FROM "
              "(SELECT publicada, COUNT(*) AS total FROM vagas GROUP BY publicada) "
              "ORDER BY publicada LIMIT 5", True),
    Exercicio(138, "ranking", "Vagas por nível em colunas",
              "Numa única linha, conte as vagas de cada nível em colunas: `estagio`, `junior`, `outros` "
              "(`nivel` 'estágio', 'júnior' e o resto, incluindo nulo).",
              "SUM(CASE WHEN ... THEN 1 ELSE 0 END) por coluna: o PIVOT feito à mão",
              "SELECT SUM(CASE WHEN nivel = 'estágio' THEN 1 ELSE 0 END) AS estagio, "
              "SUM(CASE WHEN nivel = 'júnior' THEN 1 ELSE 0 END) AS junior, "
              "SUM(CASE WHEN nivel IS NULL OR nivel NOT IN ('estágio', 'júnior') THEN 1 ELSE 0 END) AS outros "
              "FROM vagas"),
    Exercicio(139, "ranking", "Fração acumulada das empresas",
              "Para as 5 empresas com mais vagas, mostre `CUME_DIST` (arredondado a 2 casas) ordenando "
              "do menor para o maior total. Colunas: `empresa`, `total`, `cume`. "
              "Ordem: `total` decrescente e `empresa`.",
              "ROUND(CUME_DIST() OVER (ORDER BY total), 2)",
              "SELECT empresa, total, ROUND(CUME_DIST() OVER (ORDER BY total), 2) AS cume FROM "
              "(SELECT empresa, COUNT(*) AS total FROM vagas GROUP BY empresa) "
              "ORDER BY total DESC, empresa LIMIT 5", True),
    Exercicio(140, "ranking", "Duas vagas mais recentes por modelo",
              "Para cada `modelo` (sem nulos), as 2 vagas mais recentes: `modelo`, `id`, `publicada`. "
              "Desempate por `id` crescente. Ordem: `modelo`, `publicada` decrescente e `id`.",
              "ROW_NUMBER() OVER (PARTITION BY modelo ORDER BY publicada DESC, id) e filtrar rn <= 2",
              "SELECT modelo, id, publicada FROM (SELECT modelo, id, publicada, "
              "ROW_NUMBER() OVER (PARTITION BY modelo ORDER BY publicada DESC, id) AS rn FROM vagas "
              "WHERE modelo IS NOT NULL) WHERE rn <= 2 ORDER BY modelo, publicada DESC, id", True),
    Exercicio(141, "duckdb", "QUALIFY: maior empresa de cada estado",
              "Refaça o exercício 134 sem subconsulta: para cada `uf` (sem nulos), a empresa com mais vagas "
              "e o total, filtrando a janela direto com QUALIFY. Em empate, a primeira em ordem alfabética. "
              "Colunas: `uf`, `empresa`, `total`. Ordem por `uf`.",
              "QUALIFY filtra pelo resultado da função de janela, como o HAVING faz com agregados",
              "SELECT uf, empresa, COUNT(*) AS total FROM vagas WHERE uf IS NOT NULL GROUP BY uf, empresa "
              "QUALIFY ROW_NUMBER() OVER (PARTITION BY uf ORDER BY COUNT(*) DESC, empresa) = 1 ORDER BY uf", True),
    Exercicio(142, "duckdb", "QUALIFY: vaga mais recente de cada empresa",
              "Para cada empresa com mais de uma vaga, a vaga mais recente (desempate por `id` menor): "
              "`empresa`, `id`, `publicada`. Use QUALIFY. Ordem por `empresa`.",
              "COUNT(*) OVER (PARTITION BY empresa) > 1 e ROW_NUMBER() no mesmo QUALIFY",
              "SELECT empresa, id, publicada FROM vagas QUALIFY COUNT(*) OVER (PARTITION BY empresa) > 1 "
              "AND ROW_NUMBER() OVER (PARTITION BY empresa ORDER BY publicada DESC, id) = 1 ORDER BY empresa",
              True),
    Exercicio(143, "duckdb", "GROUPING SETS: três totais numa consulta",
              "Numa só consulta, traga o total de vagas por `modelo`, por `nivel` e o total geral. "
              "Colunas: `modelo`, `nivel`, `total` (a coluna que não agrupa fica NULL). "
              "Ordem: `modelo`, `nivel` (NULL por último, como no ASC padrão do DuckDB).",
              "GROUP BY GROUPING SETS ((modelo), (nivel), ())",
              "SELECT modelo, nivel, COUNT(*) AS total FROM vagas "
              "GROUP BY GROUPING SETS ((modelo), (nivel), ()) ORDER BY modelo, nivel", True),
    Exercicio(144, "duckdb", "CUBE: todas as combinações",
              "Conte as vagas por `modelo` e `nivel` com todos os subtotais (CUBE), só onde `nivel` é "
              "'estágio' ou 'júnior/trainee' ou está nulo por causa do subtotal. "
              "Colunas: `modelo`, `nivel`, `total`. Ordem: `modelo`, `nivel`.",
              "GROUP BY CUBE (modelo, nivel) e HAVING para filtrar os grupos",
              "SELECT modelo, nivel, COUNT(*) AS total FROM vagas GROUP BY CUBE (modelo, nivel) "
              "HAVING nivel IN ('estágio', 'júnior/trainee') OR nivel IS NULL ORDER BY modelo, nivel", True),
    Exercicio(145, "duckdb", "PIVOT nativo",
              "Numa única linha, conte as vagas por `modelo` em colunas (uma coluna por modelo), "
              "usando o comando PIVOT do DuckDB.",
              "PIVOT vagas ON modelo USING COUNT(*)",
              "PIVOT vagas ON modelo USING COUNT(*)"),
    Exercicio(146, "duckdb", "PIVOT com linhas e colunas",
              "Para cada `nivel`, conte as vagas de cada `modelo` em colunas, com PIVOT. Ordem por `nivel`.",
              "PIVOT (SELECT nivel, modelo FROM vagas) ON modelo USING COUNT(*) GROUP BY nivel",
              "PIVOT (SELECT nivel, modelo FROM vagas) ON modelo USING COUNT(*) GROUP BY nivel "
              "ORDER BY nivel", True),
    Exercicio(147, "duckdb", "UNPIVOT: colunas viram linhas",
              "Parta de uma linha com as colunas `presencial`, `hibrido` e `remoto` (contagens por modelo) "
              "e use UNPIVOT para devolver 3 linhas: `modelo` e `total`. Ordem: `total` decrescente.",
              "UNPIVOT (SELECT ...) ON presencial, hibrido, remoto INTO NAME modelo VALUE total",
              "SELECT * FROM (UNPIVOT (SELECT COUNT(*) FILTER (WHERE modelo = 'presencial') AS presencial, "
              "COUNT(*) FILTER (WHERE modelo = 'híbrido') AS hibrido, "
              "COUNT(*) FILTER (WHERE modelo = 'remoto') AS remoto FROM vagas) "
              "ON presencial, hibrido, remoto INTO NAME modelo VALUE total) ORDER BY total DESC", True),
    Exercicio(148, "duckdb", "SELECT * EXCLUDE",
              "Mostre as 3 primeiras vagas (por `id`) com todas as colunas, menos `url`, `fonte` e `titulo`.",
              "SELECT * EXCLUDE (coluna, coluna)",
              "SELECT * EXCLUDE (url, fonte, titulo) FROM vagas ORDER BY id LIMIT 3", True),
    Exercicio(149, "duckdb", "GROUP BY ALL e ORDER BY ALL",
              "Conte as vagas por `uf` e `modelo` (sem UF nula), sem repetir as colunas no GROUP BY nem no "
              "ORDER BY. Colunas: `uf`, `modelo`, `total`. Só as 6 primeiras linhas em ordem de `uf` e `modelo`.",
              "GROUP BY ALL agrupa por todas as colunas que não são agregadas; ORDER BY ALL ordena por todas",
              "SELECT uf, modelo, COUNT(*) AS total FROM vagas WHERE uf IS NOT NULL "
              "GROUP BY ALL ORDER BY uf, modelo LIMIT 6", True),
    Exercicio(150, "duckdb", "Lista de skills por empresa",
              "Para cada empresa, a primeira vaga (menor `id`) com a lista de skills dela em ordem "
              "alfabética, só para as 5 primeiras empresas em ordem alfabética. Colunas: `empresa`, `id`, "
              "`skills` (uma lista, via `list`).",
              "list(skill ORDER BY skill) com GROUP BY e MIN(id) na vaga de cada empresa",
              "WITH primeira AS (SELECT empresa, MIN(id) AS id FROM vagas GROUP BY empresa) "
              "SELECT p.empresa, p.id, list(s.skill ORDER BY s.skill) AS skills FROM primeira p "
              "JOIN vaga_skill s ON s.id = p.id GROUP BY p.empresa, p.id ORDER BY p.empresa LIMIT 5", True),
    Exercicio(151, "duckdb", "LATERAL: vaga mais recente das 3 primeiras empresas",
              "Para as 3 primeiras empresas em ordem alfabética, mostre o `id` da vaga mais recente "
              "(maior `publicada`; desempate pelo menor `id`), usando LATERAL. Colunas: `empresa`, `id`.",
              "FROM (empresas) e, LATERAL (SELECT ... WHERE vagas.empresa = e.empresa ORDER BY ... LIMIT 1) v",
              "SELECT e.empresa, v.id FROM (SELECT DISTINCT empresa FROM vagas ORDER BY empresa LIMIT 3) e, "
              "LATERAL (SELECT id FROM vagas WHERE vagas.empresa = e.empresa "
              "ORDER BY publicada DESC, id LIMIT 1) v ORDER BY e.empresa", True),
    Exercicio(152, "duckdb", "UNNEST de uma lista fixa",
              "Transforme a lista ['Python', 'SQL', 'Git'] em linhas com UNNEST e conte quantas linhas de "
              "`vaga_skill` existem para cada uma. Colunas: `skill`, `total`. Ordem por `skill`.",
              "SELECT UNNEST([...]) AS s e JOIN com vaga_skill",
              "SELECT s AS skill, COUNT(*) AS total FROM (SELECT UNNEST(['Python', 'SQL', 'Git']) AS s) "
              "JOIN vaga_skill ON skill = s GROUP BY s ORDER BY s", True),
    Exercicio(153, "duckdb", "list_filter com lambda",
              "Para as vagas de `id` 1 a 5, devolva a lista (em ordem alfabética) das skills que começam com "
              "'A'. Colunas: `id`, `skills_a`. Ordem por `id`.",
              "list_filter(list(skill ORDER BY skill), x -> x LIKE 'A%')",
              "SELECT id, list_filter(list(skill ORDER BY skill), x -> x LIKE 'A%') AS skills_a "
              "FROM vaga_skill WHERE id <= 5 GROUP BY id ORDER BY id", True),
    Exercicio(154, "duckdb", "list_aggregate sobre uma lista",
              "Para as vagas de `id` 1 a 5, ache o tamanho (`length`) do nome de skill mais longo, usando "
              "`list_aggregate` com 'max' sobre a lista de tamanhos. Colunas: `id`, `maior`. Ordem por `id`.",
              "list_aggregate(list(length(skill)), 'max')",
              "SELECT id, list_aggregate(list(length(skill)), 'max') AS maior FROM vaga_skill "
              "WHERE id <= 5 GROUP BY id ORDER BY id", True),
    Exercicio(155, "duckdb", "COLUMNS com expressão regular",
              "Com uma só consulta, conte os valores distintos de `uf`, `modelo` e `nivel` (uma coluna para "
              "cada), escolhendo as colunas por expressão regular.",
              "COUNT(DISTINCT COLUMNS('^(uf|modelo|nivel)$'))",
              "SELECT COUNT(DISTINCT COLUMNS('^(uf|modelo|nivel)$')) FROM vagas"),
    Exercicio(156, "duckdb", "ASOF JOIN: última vaga até a data",
              "Para as datas 2026-09-25, 2026-10-05 e 2026-10-19, ache o menor `id` entre as vagas publicadas "
              "no dia mais recente que seja anterior ou igual à data. Use ASOF JOIN sobre uma tabela de "
              "(`publicada`, MIN(`id`)). Colunas: `dia`, `id`. Ordem por `dia`.",
              "ASOF JOIN (...) v ON d.dia >= v.publicada; agrupe as vagas por dia antes, senão há empate",
              "SELECT d.dia, v.id FROM (VALUES (DATE '2026-09-25'), (DATE '2026-10-05'), (DATE '2026-10-19')) "
              "d(dia) ASOF JOIN (SELECT publicada, MIN(id) AS id FROM vagas GROUP BY publicada) v "
              "ON d.dia >= v.publicada ORDER BY d.dia", True),
    Exercicio(157, "duckdb", "arg_min: título da primeira vaga",
              "Para as 5 primeiras empresas em ordem alfabética, mostre o título da vaga de menor `id`, "
              "usando `arg_min`. Colunas: `empresa`, `primeira`.",
              "arg_min(titulo, id) com GROUP BY empresa",
              "SELECT empresa, arg_min(titulo, id) AS primeira FROM vagas GROUP BY empresa "
              "ORDER BY empresa LIMIT 5", True),
    Exercicio(158, "duckdb", "EXCLUDE junto com REPLACE",
              "Mostre as 3 primeiras vagas (por `id`) sem as colunas `url`, `fonte`, `titulo` e `cidade`, "
              "e com `modelo` em maiúsculas (`upper`) na própria coluna.",
              "SELECT * EXCLUDE (...) REPLACE (upper(modelo) AS modelo)",
              "SELECT * EXCLUDE (url, fonte, titulo, cidade) REPLACE (upper(modelo) AS modelo) "
              "FROM vagas ORDER BY id LIMIT 3", True),
    Exercicio(159, "duckdb", "generate_series: dias sem vaga",
              "Entre 2026-09-21 e 2026-10-19, liste os dias em que nenhuma vaga foi publicada, usando "
              "`generate_series` com INTERVAL 1 DAY e LEFT JOIN. Coluna: `dia` (tipo data). Ordem por `dia`.",
              "generate_series(DATE '...', DATE '...', INTERVAL 1 DAY) g(dia); converta com ::DATE",
              "SELECT g.dia::DATE AS dia FROM generate_series(DATE '2026-09-21', DATE '2026-10-19', "
              "INTERVAL 1 DAY) g(dia) LEFT JOIN vagas v ON v.publicada = g.dia::DATE "
              "WHERE v.id IS NULL ORDER BY dia", True),
    Exercicio(160, "duckdb", "Struct num resumo por empresa",
              "Para as 3 empresas com mais vagas (desempate por nome), devolva `empresa` e um struct "
              "`resumo` com os campos `vagas` (total) e `remotas` (total de vagas remotas).",
              "{'vagas': COUNT(*), 'remotas': COUNT(*) FILTER (WHERE modelo = 'remoto')}",
              "SELECT empresa, {'vagas': COUNT(*), 'remotas': COUNT(*) FILTER (WHERE modelo = 'remoto')} "
              "AS resumo FROM vagas GROUP BY empresa ORDER BY COUNT(*) DESC, empresa LIMIT 3", True),
    Exercicio(161, "duckdb", "histogram: chaves do mapa",
              "Use `histogram(modelo)` para montar o mapa de total de vagas por `modelo` e devolva quantas "
              "chaves ele tem, com `cardinality`. Coluna: `chaves`.",
              "SELECT cardinality(histogram(modelo)) AS chaves FROM vagas",
              "SELECT cardinality(histogram(modelo)) AS chaves FROM vagas"),
    Exercicio(162, "duckdb", "map: valor por chave",
              "Monte o mapa de total de vagas por `modelo` com `histogram` e devolva o total da chave "
              "'remoto' com `element_at`. Coluna: `remotas`.",
              "element_at(histogram(modelo), 'remoto')[1]",
              "SELECT element_at(histogram(modelo), 'remoto')[1] AS remotas FROM vagas"),
    Exercicio(163, "duckdb", "struct aninhado",
              "Para a vaga de `id` 1, devolva um struct `vaga` com `titulo` e, dentro dele, o struct `local` "
              "com `cidade` e `uf`.",
              "{'titulo': titulo, 'local': {'cidade': cidade, 'uf': uf}}",
              "SELECT {'titulo': titulo, 'local': {'cidade': cidade, 'uf': uf}} AS vaga FROM vagas WHERE id = 1"),
    Exercicio(164, "duckdb", "unnest de struct",
              "Com o struct `{'a': id, 'b': nivel}` da vaga 3, abra os campos em colunas usando `unnest`. "
              "Colunas: `a` e `b`.",
              "SELECT unnest({'a': id, 'b': nivel}) FROM vagas WHERE id = 3",
              "SELECT unnest({'a': id, 'b': nivel}) FROM vagas WHERE id = 3"),
    Exercicio(165, "duckdb", "regexp_extract_all",
              "Para as vagas de `id` 1 a 5, extraia do `titulo` todas as palavras em MAIÚSCULAS com 2 letras "
              "ou mais (`[A-Z]{2,}`), como lista. Colunas: `id`, `siglas`. Ordem por `id`.",
              "regexp_extract_all(titulo, '[A-Z]{2,}')",
              "SELECT id, regexp_extract_all(titulo, '[A-Z]{2,}') AS siglas FROM vagas WHERE id <= 5 "
              "ORDER BY id", True),
    Exercicio(166, "duckdb", "Amostra com semente",
              "Escolha uma amostra de 5 linhas de `vagas` com `USING SAMPLE reservoir(5 ROWS) REPEATABLE (42)` "
              "e devolva só a contagem. Coluna: `total`.",
              "SELECT COUNT(*) FROM (SELECT * FROM vagas USING SAMPLE reservoir(5 ROWS) REPEATABLE (42))",
              "SELECT COUNT(*) AS total FROM (SELECT * FROM vagas USING SAMPLE reservoir(5 ROWS) "
              "REPEATABLE (42))"),
    Exercicio(167, "duckdb", "list_sort e list_distinct",
              "Para as vagas de `id` 1 a 3, devolva as skills como lista sem repetição e em ordem alfabética, "
              "usando `list_sort` e `list_distinct`. Colunas: `id`, `skills`. Ordem por `id`.",
              "list_sort(list_distinct(list(skill)))",
              "SELECT id, list_sort(list_distinct(list(skill))) AS skills FROM vaga_skill WHERE id <= 3 "
              "GROUP BY id ORDER BY id", True),
    Exercicio(168, "duckdb", "Sintaxe FROM primeiro",
              "Escreva com o `FROM` na frente (`FROM vagas SELECT ...`): as 3 UFs com mais vagas `remoto` "
              "(UF não nula, desempate por `uf`). Colunas: `uf`, `total`.",
              "FROM vagas SELECT uf, COUNT(*) AS total WHERE ... GROUP BY uf",
              "FROM vagas SELECT uf, COUNT(*) AS total WHERE modelo = 'remoto' AND uf IS NOT NULL "
              "GROUP BY uf ORDER BY total DESC, uf LIMIT 3", True),
    Exercicio(169, "duckdb", "list_transform com lambda",
              "Para as vagas de `id` 1 a 3, devolva as skills em maiúsculas e em ordem, usando "
              "`list_transform` com lambda. Colunas: `id`, `skills`. Ordem por `id`.",
              "list_transform(list(skill ORDER BY skill), x -> upper(x))",
              "SELECT id, list_transform(list(skill ORDER BY skill), x -> upper(x)) AS skills "
              "FROM vaga_skill WHERE id <= 3 GROUP BY id ORDER BY id", True),
    Exercicio(170, "duckdb", "Mediana de skills por nível",
              "Para cada `nivel`, calcule o menor, a mediana (`median`) e o maior número de skills por vaga "
              "(linhas de `vaga_skill` por `id`). Colunas: `nivel`, `menor`, `mediana`, `maior`. "
              "Ordem por `nivel`.",
              "subconsulta com COUNT(*) por id e depois median(n)",
              "SELECT v.nivel, MIN(c.n) AS menor, median(c.n) AS mediana, MAX(c.n) AS maior FROM vagas v "
              "JOIN (SELECT id, COUNT(*) AS n FROM vaga_skill GROUP BY id) c ON c.id = v.id "
              "GROUP BY v.nivel ORDER BY v.nivel", True),
    Exercicio(171, "duckdb", "list_zip",
              "Para as vagas de `id` 1 a 3, junte duas listas em pares com `list_zip`: as skills em ordem "
              "(`list(skill ORDER BY skill)`) e as mesmas skills em maiúsculas. Devolva o tamanho da lista "
              "de pares. Colunas: `id`, `pares`. Ordem por `id`.",
              "len(list_zip(a, b))",
              "SELECT id, len(list_zip(list(skill ORDER BY skill), "
              "list_transform(list(skill ORDER BY skill), x -> upper(x)))) AS pares "
              "FROM vaga_skill WHERE id <= 3 GROUP BY id ORDER BY id", True),
    Exercicio(172, "duckdb", "map_keys",
              "Monte um mapa `map(['a','b'], [nivel, modelo])` para a vaga de `id` 1 e devolva só as chaves "
              "com `map_keys`. Coluna: `chaves`.",
              "map_keys(map([...], [...]))",
              "SELECT map_keys(map(['a', 'b'], [nivel, modelo])) AS chaves FROM vagas WHERE id = 1"),
    Exercicio(173, "duckdb", "string_split com UNNEST",
              "Quebre o `titulo` das vagas de `id` 1 a 3 em palavras com `string_split(titulo, ' ')` e "
              "`UNNEST`, e conte quantas palavras cada vaga tem. Colunas: `id`, `palavras`. Ordem por `id`.",
              "SELECT id, COUNT(*) FROM (SELECT id, unnest(string_split(titulo, ' ')) ...) GROUP BY id",
              "SELECT id, COUNT(*) AS palavras FROM (SELECT id, unnest(string_split(titulo, ' ')) AS p "
              "FROM vagas WHERE id <= 3) GROUP BY id ORDER BY id", True),
    Exercicio(174, "duckdb", "regexp_replace com grupos",
              "Troque no `titulo` das vagas de `id` 1 a 3 a primeira palavra pelo texto 'X' mantendo o resto: "
              "`regexp_replace(titulo, '^(\\S+)(.*)$', 'X\\2')`. Colunas: `id`, `novo`. Ordem por `id`.",
              "regexp_replace(titulo, '^(\\S+)(.*)$', 'X\\2')",
              "SELECT id, regexp_replace(titulo, '^(\\S+)(.*)$', 'X\\2') AS novo FROM vagas WHERE id <= 3 "
              "ORDER BY id", True),
    Exercicio(175, "duckdb", "struct_pack",
              "Para as vagas de `id` 1 a 3, empacote `nivel` e `modelo` num struct com "
              "`struct_pack(nivel := nivel, modelo := modelo)` e devolva só o campo `modelo` do struct. "
              "Colunas: `id`, `modelo`. Ordem por `id`.",
              "struct_pack(...).modelo",
              "SELECT id, struct_pack(nivel := nivel, modelo := modelo).modelo AS modelo FROM vagas "
              "WHERE id <= 3 ORDER BY id", True),
    Exercicio(176, "duckdb", "list_contains",
              "Quantas vagas pedem a skill 'Python'? Use `list_contains` sobre `list(skill)` agrupado por "
              "`id` e conte as vagas verdadeiras. Coluna: `total`.",
              "COUNT(*) sobre (SELECT list_contains(list(skill), 'Python') AS tem ... GROUP BY id)",
              "SELECT COUNT(*) AS total FROM (SELECT list_contains(list(skill), 'Python') AS tem "
              "FROM vaga_skill GROUP BY id) WHERE tem"),
    Exercicio(177, "duckdb", "fatia de lista",
              "Para as vagas de `id` 1 a 3, pegue as 2 primeiras skills em ordem alfabética com "
              "`list(skill ORDER BY skill)[1:2]`. Colunas: `id`, `duas`. Ordem por `id`.",
              "list(skill ORDER BY skill)[1:2]",
              "SELECT id, list(skill ORDER BY skill)[1:2] AS duas FROM vaga_skill WHERE id <= 3 "
              "GROUP BY id ORDER BY id", True),
    Exercicio(178, "duckdb", "list_reduce",
              "Para as vagas de `id` 1 a 3, junte as skills em ordem num texto só com "
              "`list_reduce(list(skill ORDER BY skill), (a, b) -> a || '+' || b)`. "
              "Colunas: `id`, `junto`. Ordem por `id`.",
              "list_reduce(lista, (a, b) -> a || '+' || b)",
              "SELECT id, list_reduce(list(skill ORDER BY skill), (a, b) -> a || '+' || b) AS junto "
              "FROM vaga_skill WHERE id <= 3 GROUP BY id ORDER BY id", True),
    Exercicio(179, "duckdb", "bool_or e bool_and",
              "Por `modelo`, diga se alguma vaga é de estágio (`bool_or`) e se todas têm UF informada "
              "(`bool_and`). Colunas: `modelo`, `tem_estagio`, `todas_com_uf`. Ordem por `modelo`.",
              "bool_or(nivel = 'estágio'), bool_and(uf IS NOT NULL)",
              "SELECT modelo, bool_or(nivel = 'estágio') AS tem_estagio, bool_and(uf IS NOT NULL) "
              "AS todas_com_uf FROM vagas GROUP BY modelo ORDER BY modelo", True),
    Exercicio(180, "duckdb", "count com FILTER",
              "Em uma só consulta, conte o total de vagas e quantas são `remoto` usando "
              "`COUNT(*) FILTER (WHERE ...)`. Colunas: `total`, `remotas`.",
              "COUNT(*) FILTER (WHERE modelo = 'remoto')",
              "SELECT COUNT(*) AS total, COUNT(*) FILTER (WHERE modelo = 'remoto') AS remotas FROM vagas"),
    Exercicio(181, "duckdb", "map_entries",
              "Conte as vagas por `modelo` com `histogram(modelo)` e abra o mapa em linhas com "
              "`unnest(map_entries(...))`. Colunas: `modelo`, `total`. Ordem por `modelo`.",
              "unnest(map_entries(histogram(modelo)))",
              "SELECT e.key AS modelo, e.value AS total FROM "
              "(SELECT unnest(map_entries(histogram(modelo))) AS e FROM vagas) ORDER BY modelo", True),
    Exercicio(182, "duckdb", "struct_extract",
              "Para as vagas de `id` 1 a 3, monte `struct_pack(n := nivel, m := modelo)` e tire o "
              "campo `m` com `struct_extract`. Colunas: `id`, `modelo`. Ordem por `id`.",
              "struct_extract(struct_pack(...), 'm')",
              "SELECT id, struct_extract(struct_pack(n := nivel, m := modelo), 'm') AS modelo "
              "FROM vagas WHERE id <= 3 ORDER BY id", True),
    Exercicio(183, "duckdb", "list_aggregate com string_agg",
              "Para as vagas de `id` 1 a 3, junte as skills em ordem com "
              "`list_aggregate(lista, 'string_agg', ', ')`. Colunas: `id`, `skills`. Ordem por `id`.",
              "list_aggregate(list(skill ORDER BY skill), 'string_agg', ', ')",
              "SELECT id, list_aggregate(list(skill ORDER BY skill), 'string_agg', ', ') AS skills "
              "FROM vaga_skill WHERE id <= 3 GROUP BY id ORDER BY id", True),
    Exercicio(184, "duckdb", "lista com FILTER",
              "Por `modelo`, liste os níveis distintos, menos 'não informado', já em ordem, com "
              "`list_sort(list(DISTINCT nivel) FILTER (WHERE ...))`. Colunas: `modelo`, `niveis`. "
              "Ordem por `modelo`.",
              "list(DISTINCT nivel) FILTER (WHERE nivel <> 'não informado')",
              "SELECT modelo, list_sort(list(DISTINCT nivel) FILTER (WHERE nivel <> 'não informado')) "
              "AS niveis FROM vagas GROUP BY modelo ORDER BY modelo", True),
    Exercicio(185, "duckdb", "date_part",
              "Conte as vagas por mês de publicação com `date_part('month', publicada)`. "
              "Colunas: `mes`, `total`. Ordem por `mes`.",
              "date_part('month', CAST(publicada AS DATE))",
              "SELECT date_part('month', CAST(publicada AS DATE)) AS mes, COUNT(*) AS total "
              "FROM vagas GROUP BY mes ORDER BY mes", True),
    Exercicio(186, "duckdb", "list_distinct e len",
              "Em uma consulta só, diga quantos `modelo` diferentes existem usando "
              "`len(list_distinct(list(modelo)))`. Uma coluna: `modelos`.",
              "len(list_distinct(list(modelo)))",
              "SELECT len(list_distinct(list(modelo))) AS modelos FROM vagas"),
    Exercicio(187, "duckdb", "list_position",
              "Para as vagas de `id` 1 a 3, ache a posição da skill 'SQL' na lista ordenada de skills "
              "com `list_position`. Colunas: `id`, `pos`. Ordem por `id`.",
              "list_position(list(skill ORDER BY skill), 'SQL')",
              "SELECT id, list_position(list(skill ORDER BY skill), 'SQL') AS pos "
              "FROM vaga_skill WHERE id <= 3 GROUP BY id ORDER BY id", True),
    Exercicio(188, "duckdb", "list_has_any",
              "Das vagas de `id` 1 a 10, diga se a lista de skills tem alguma de ['SQL', 'Python'] "
              "com `list_has_any`. Colunas: `id`, `tem`. Ordem por `id`.",
              "list_has_any(list(skill), ['SQL', 'Python'])",
              "SELECT id, list_has_any(list(skill), ['SQL', 'Python']) AS tem "
              "FROM vaga_skill WHERE id <= 10 GROUP BY id ORDER BY id", True),
    Exercicio(189, "duckdb", "greatest",
              "Para as vagas de `id` 1 a 5, devolva o maior entre o tamanho do `titulo` e o da `empresa` "
              "com `greatest(length(...), length(...))`. Colunas: `id`, `maior`. Ordem por `id`.",
              "greatest(length(titulo), length(empresa))",
              "SELECT id, greatest(length(titulo), length(empresa)) AS maior "
              "FROM vagas WHERE id <= 5 ORDER BY id", True),
    Exercicio(190, "duckdb", "regexp_split_to_array",
              "Para as vagas de `id` 1 a 5, conte as palavras do `titulo` com "
              "`len(regexp_split_to_array(titulo, '\\s+'))`. Colunas: `id`, `palavras`. Ordem por `id`.",
              "len(regexp_split_to_array(titulo, '\\s+'))",
              "SELECT id, len(regexp_split_to_array(titulo, '\\s+')) AS palavras "
              "FROM vagas WHERE id <= 5 ORDER BY id", True),
    Exercicio(191, "duckdb", "list_aggregate com median",
              "Por `modelo`, ache a mediana do tamanho do `titulo` com "
              "`list_aggregate(list(length(titulo)), 'median')`. Colunas: `modelo`, `mediana`. "
              "Ordem por `modelo`.",
              "list_aggregate(list(length(titulo)), 'median')",
              "SELECT modelo, list_aggregate(list(length(titulo)), 'median') AS mediana "
              "FROM vagas GROUP BY modelo ORDER BY modelo", True),
    Exercicio(192, "duckdb", "map_from_entries",
              "Conte as vagas por `modelo`, monte um mapa com `map_from_entries` (lista de "
              "`struct_pack(k := ..., v := ...)`) e pegue o valor de 'remoto' com `element_at(...)[1]`. "
              "Uma coluna: `remotas`.",
              "element_at(map_from_entries(list(struct_pack(k := modelo, v := n))), 'remoto')[1]",
              "SELECT element_at(map_from_entries(list(struct_pack(k := modelo, v := n))), 'remoto')[1] "
              "AS remotas FROM (SELECT modelo, COUNT(*) AS n FROM vagas GROUP BY modelo)"),
    Exercicio(193, "duckdb", "epoch",
              "Para as vagas de `id` 1 a 3, devolva a data de publicação em segundos desde 1970 com "
              "`CAST(epoch(CAST(publicada AS DATE)) AS BIGINT)`. Colunas: `id`, `segundos`. Ordem por `id`.",
              "CAST(epoch(CAST(publicada AS DATE)) AS BIGINT)",
              "SELECT id, CAST(epoch(CAST(publicada AS DATE)) AS BIGINT) AS segundos "
              "FROM vagas WHERE id <= 3 ORDER BY id", True),
    Exercicio(194, "duckdb", "unnest recursive",
              "Achate a lista de listas `[[1, 2], [3]]` com `unnest(..., recursive := true)` e some os "
              "números. Uma coluna: `soma`.",
              "unnest([[1, 2], [3]], recursive := true)",
              "SELECT SUM(n) AS soma FROM (SELECT unnest([[1, 2], [3]], recursive := true) AS n)"),
    Exercicio(195, "duckdb", "array_to_string",
              "Para as vagas de `id` 1 a 3, junte as skills em ordem, separadas por `|`, com "
              "`array_to_string(list(skill ORDER BY skill), '|')`. Colunas: `id`, `skills`. Ordem por `id`.",
              "array_to_string(list(skill ORDER BY skill), '|')",
              "SELECT id, array_to_string(list(skill ORDER BY skill), '|') AS skills "
              "FROM vaga_skill WHERE id <= 3 GROUP BY id ORDER BY id", True),
    Exercicio(196, "duckdb", "list_intersect",
              "Das vagas de `id` 1 a 10, conte quantas skills estão em ['SQL', 'Python', 'Excel'] com "
              "`len(list_intersect(list(skill), [...]))`. Colunas: `id`, `comuns`. Ordem por `id`.",
              "len(list_intersect(list(skill), ['SQL', 'Python', 'Excel']))",
              "SELECT id, len(list_intersect(list(skill), ['SQL', 'Python', 'Excel'])) AS comuns "
              "FROM vaga_skill WHERE id <= 10 GROUP BY id ORDER BY id", True),
    Exercicio(197, "duckdb", "list_unique",
              "Para as vagas de `id` 1 a 5, conte as skills diferentes com `list_unique(list(skill))`. "
              "Colunas: `id`, `skills`. Ordem por `id`.",
              "list_unique(list(skill))",
              "SELECT id, list_unique(list(skill)) AS skills FROM vaga_skill WHERE id <= 5 "
              "GROUP BY id ORDER BY id", True),
    Exercicio(198, "duckdb", "strpos",
              "Para as vagas de `id` 1 a 5, ache a posição do primeiro espaço no `titulo` com "
              "`strpos(titulo, ' ')`. Colunas: `id`, `pos`. Ordem por `id`.",
              "strpos(titulo, ' ')",
              "SELECT id, strpos(titulo, ' ') AS pos FROM vagas WHERE id <= 5 ORDER BY id", True),
    Exercicio(199, "duckdb", "list_concat",
              "Para as vagas de `id` 1 a 3, acrescente o item 'fim' à lista de skills com "
              "`list_concat(list(skill), ['fim'])` e devolva o tamanho com `len`. "
              "Colunas: `id`, `itens`. Ordem por `id`.",
              "len(list_concat(list(skill), ['fim']))",
              "SELECT id, len(list_concat(list(skill), ['fim'])) AS itens FROM vaga_skill "
              "WHERE id <= 3 GROUP BY id ORDER BY id", True),
    Exercicio(200, "duckdb", "list_min e list_max",
              "Para as vagas de `id` 1 a 3, ache a primeira e a última skill em ordem alfabética com "
              "`list_min(list(skill))` e `list_max(list(skill))`. Colunas: `id`, `primeira`, `ultima`. "
              "Ordem por `id`.",
              "list_min(list(skill)), list_max(list(skill))",
              "SELECT id, list_min(list(skill)) AS primeira, list_max(list(skill)) AS ultima "
              "FROM vaga_skill WHERE id <= 3 GROUP BY id ORDER BY id", True),
    Exercicio(201, "duckdb", "list_aggregate mode",
              "Para cada `modelo`, ache o tamanho de título mais comum com "
              "`list_aggregate(list(length(titulo)), 'mode')`. Colunas: `modelo`, `moda`. Ordem por `modelo`.",
              "list_aggregate(list(length(titulo)), 'mode')",
              "SELECT modelo, list_aggregate(list(length(titulo)), 'mode') AS moda "
              "FROM vagas GROUP BY modelo ORDER BY modelo", True),
    Exercicio(202, "duckdb", "map_concat",
              "Junte os mapas `map {'a': 1}` e `map {'b': 2}` com `map_concat` e pegue o valor de 'b' com "
              "`map_extract(...)[1]`. Uma coluna: `b`.",
              "map_concat(map {'a': 1}, map {'b': 2})",
              "SELECT map_extract(map_concat(map {'a': 1}, map {'b': 2}), 'b')[1] AS b"),
    Exercicio(203, "duckdb", "string_agg com DISTINCT",
              "Para as vagas de `id` 1 a 3, junte as skills sem repetir, em ordem, separadas por vírgula, com "
              "`string_agg(DISTINCT skill, ',' ORDER BY skill)`. Colunas: `id`, `skills`. Ordem por `id`.",
              "string_agg(DISTINCT skill, ',' ORDER BY skill)",
              "SELECT id, string_agg(DISTINCT skill, ',' ORDER BY skill) AS skills FROM vaga_skill "
              "WHERE id <= 3 GROUP BY id ORDER BY id", True),
    Exercicio(204, "duckdb", "list_reverse_sort",
              "Para as vagas de `id` 1 a 3, ache a última skill em ordem alfabética com "
              "`list_reverse_sort(list(skill))[1]`. Colunas: `id`, `ultima`. Ordem por `id`.",
              "list_reverse_sort(list(skill))[1]",
              "SELECT id, list_reverse_sort(list(skill))[1] AS ultima FROM vaga_skill "
              "WHERE id <= 3 GROUP BY id ORDER BY id", True),
    Exercicio(205, "duckdb", "array_slice",
              "Para as vagas de `id` 1 a 3, pegue as duas primeiras skills em ordem alfabética com "
              "`array_slice(list(skill ORDER BY skill), 1, 2)` e devolva o tamanho com `len`. "
              "Colunas: `id`, `itens`. Ordem por `id`.",
              "array_slice(list(skill ORDER BY skill), 1, 2)",
              "SELECT id, len(array_slice(list(skill ORDER BY skill), 1, 2)) AS itens FROM vaga_skill "
              "WHERE id <= 3 GROUP BY id ORDER BY id", True),
    Exercicio(206, "duckdb", "QUALIFY",
              "Para as vagas de `id` 1 a 5, devolva só a primeira skill em ordem alfabética de cada vaga com "
              "`QUALIFY row_number() OVER (PARTITION BY id ORDER BY skill) = 1`. "
              "Colunas: `id`, `skill`. Ordem por `id`.",
              "QUALIFY row_number() OVER (PARTITION BY id ORDER BY skill) = 1",
              "SELECT id, skill FROM vaga_skill WHERE id <= 5 "
              "QUALIFY row_number() OVER (PARTITION BY id ORDER BY skill) = 1 ORDER BY id", True),
    Exercicio(207, "duckdb", "list_aggregate sum",
              "Some a lista `[1, 2, 3, 4]` com `list_aggregate(..., 'sum')`. Uma coluna: `soma`.",
              "list_aggregate([1, 2, 3, 4], 'sum')",
              "SELECT list_aggregate([1, 2, 3, 4], 'sum') AS soma"),
    Exercicio(208, "duckdb", "list_aggregate count",
              "Para as vagas de `id` 1 a 3, conte as skills com `list_aggregate(list(skill), 'count')`. "
              "Colunas: `id`, `n`. Ordem por `id`.",
              "list_aggregate(list(skill), 'count')",
              "SELECT id, list_aggregate(list(skill), 'count') AS n FROM vaga_skill "
              "WHERE id <= 3 GROUP BY id ORDER BY id", True),
    Exercicio(209, "duckdb", "list_distinct",
              "Conte quantas skills diferentes existem em `vaga_skill` com `len(list_distinct(list(skill)))`. "
              "Uma coluna: `n`.",
              "len(list_distinct(list(skill)))",
              "SELECT len(list_distinct(list(skill))) AS n FROM vaga_skill"),
    Exercicio(210, "duckdb", "list_aggregate last",
              "Para as vagas de `id` 1 a 3, ache a última skill em ordem alfabética com "
              "`list_aggregate(list(skill ORDER BY skill), 'last')`. Colunas: `id`, `ultima`. Ordem por `id`.",
              "list_aggregate(list(skill ORDER BY skill), 'last')",
              "SELECT id, list_aggregate(list(skill ORDER BY skill), 'last') AS ultima FROM vaga_skill "
              "WHERE id <= 3 GROUP BY id ORDER BY id", True),
    Exercicio(211, "duckdb", "max_by",
              "Entre as vagas de `id` 1 a 5, devolva o título da de maior `id` com `max_by(titulo, id)`. "
              "Uma coluna: `titulo`.",
              "max_by(titulo, id)",
              "SELECT max_by(titulo, id) AS titulo FROM vagas WHERE id <= 5"),
    Exercicio(212, "duckdb", "min_by",
              "Entre as vagas de `id` 1 a 5, devolva o título da de menor `id` com `min_by(titulo, id)`. "
              "Uma coluna: `titulo`.",
              "min_by(titulo, id)",
              "SELECT min_by(titulo, id) AS titulo FROM vagas WHERE id <= 5"),
    Exercicio(213, "duckdb", "map_values",
              "Some os valores do mapa `map(['a','b','c'], [10,20,30])` com `map_values` e "
              "`list_aggregate(..., 'sum')`. Uma coluna: `soma`.",
              "list_aggregate(map_values(map(...)), 'sum')",
              "SELECT list_aggregate(map_values(map(['a','b','c'], [10,20,30])), 'sum') AS soma"),
    Exercicio(214, "duckdb", "list_slice com passo",
              "Pegue de 2 em 2 os itens de `[1,2,3,4,5,6]` com `list_slice(lista, 1, 6, 2)`. "
              "Uma coluna: `itens`.",
              "list_slice([1,2,3,4,5,6], 1, 6, 2)",
              "SELECT list_slice([1,2,3,4,5,6], 1, 6, 2) AS itens"),
    Exercicio(215, "duckdb", "string_agg com FILTER",
              "Para as vagas de `id` 1 a 3, junte com vírgula só as skills que começam com `P` usando "
              "`string_agg(skill, ', ' ORDER BY skill) FILTER (WHERE skill LIKE 'P%')`. "
              "Colunas: `id`, `skills_p`. Ordem por `id`.",
              "string_agg(skill, ', ' ORDER BY skill) FILTER (WHERE skill LIKE 'P%')",
              "SELECT id, string_agg(skill, ', ' ORDER BY skill) FILTER (WHERE skill LIKE 'P%') AS skills_p "
              "FROM vaga_skill WHERE id <= 3 GROUP BY id ORDER BY id", True),
    Exercicio(216, "duckdb", "QUALIFY com rank",
              "Para as vagas de `id` 1 a 5, devolva só a última skill em ordem alfabética de cada vaga com "
              "`QUALIFY rank() OVER (PARTITION BY id ORDER BY skill DESC) = 1`. "
              "Colunas: `id`, `skill`. Ordem por `id`.",
              "QUALIFY rank() OVER (PARTITION BY id ORDER BY skill DESC) = 1",
              "SELECT id, skill FROM vaga_skill WHERE id <= 5 "
              "QUALIFY rank() OVER (PARTITION BY id ORDER BY skill DESC) = 1 ORDER BY id", True),
    Exercicio(217, "duckdb", "max_by com GROUP BY",
              "Para cada `modelo`, devolva o título da vaga de maior `id` com `max_by(titulo, id)`. "
              "Colunas: `modelo`, `titulo`. Ordem por `modelo`.",
              "max_by(titulo, id) ... GROUP BY modelo",
              "SELECT modelo, max_by(titulo, id) AS titulo FROM vagas GROUP BY modelo ORDER BY modelo", True),
    Exercicio(218, "duckdb", "map_keys",
              "Junte com `-` as chaves do mapa `map(['x','y','z'], [1,2,3])` usando `map_keys` e "
              "`array_to_string`. Uma coluna: `chaves`.",
              "array_to_string(map_keys(map(...)), '-')",
              "SELECT array_to_string(map_keys(map(['x','y','z'], [1,2,3])), '-') AS chaves"),
    Exercicio(219, "duckdb", "list_aggregate min",
              "Ache o menor valor de `[3, 1, 2]` com `list_aggregate(..., 'min')`. Uma coluna: `menor`.",
              "list_aggregate([3, 1, 2], 'min')",
              "SELECT list_aggregate([3, 1, 2], 'min') AS menor"),
    Exercicio(220, "duckdb", "list_aggregate first",
              "Para as vagas de `id` 1 a 3, ache a primeira skill em ordem alfabética com "
              "`list_aggregate(list(skill ORDER BY skill), 'first')`. Colunas: `id`, `primeira`. Ordem por `id`.",
              "list_aggregate(list(skill ORDER BY skill), 'first')",
              "SELECT id, list_aggregate(list(skill ORDER BY skill), 'first') AS primeira FROM vaga_skill "
              "WHERE id <= 3 GROUP BY id ORDER BY id", True),
    Exercicio(221, "duckdb", "list_aggregate bool_and",
              "Descubra se todos os itens de `[true, true, false]` são verdadeiros com "
              "`list_aggregate(..., 'bool_and')`. Uma coluna: `todos`.",
              "list_aggregate([true, true, false], 'bool_and')",
              "SELECT list_aggregate([true, true, false], 'bool_and') AS todos"),
    Exercicio(222, "duckdb", "list_aggregate bool_or",
              "Descubra se algum item de `[false, false, true]` é verdadeiro com "
              "`list_aggregate(..., 'bool_or')`. Uma coluna: `algum`.",
              "list_aggregate([false, false, true], 'bool_or')",
              "SELECT list_aggregate([false, false, true], 'bool_or') AS algum"),
    Exercicio(223, "duckdb", "map_extract",
              "Pegue o valor da chave `'b'` do mapa `map(['a','b'], [1,2])` com `map_extract` "
              "(ele devolve uma lista; pegue o primeiro item com `[1]`). Uma coluna: `valor`.",
              "map_extract(map(...), 'b')[1]",
              "SELECT map_extract(map(['a','b'], [1,2]), 'b')[1] AS valor"),
    Exercicio(224, "duckdb", "list_filter com lambda",
              "Fique só com os pares de `[1,2,3,4,5,6]` usando `list_filter(lista, x -> x % 2 = 0)`. "
              "Uma coluna: `pares`.",
              "list_filter([1,2,3,4,5,6], x -> x % 2 = 0)",
              "SELECT list_filter([1,2,3,4,5,6], x -> x % 2 = 0) AS pares"),
    Exercicio(225, "duckdb", "struct_pack e struct_extract",
              "Monte um registro com `struct_pack(a := 1, b := 'x')` e extraia o campo `b` com "
              "`struct_extract`. Uma coluna: `b`.",
              "struct_extract(struct_pack(a := 1, b := 'x'), 'b')",
              "SELECT struct_extract(struct_pack(a := 1, b := 'x'), 'b') AS b"),
    Exercicio(226, "duckdb", "string_split_regex",
              "Separe `'a1b22c333d'` nos números com `string_split_regex(texto, '[0-9]+')`. "
              "Uma coluna: `partes`.",
              "string_split_regex('a1b22c333d', '[0-9]+')",
              "SELECT string_split_regex('a1b22c333d', '[0-9]+') AS partes"),
    Exercicio(227, "duckdb", "bool_or dentro de list_aggregate",
              "Para as vagas de `id` 1 a 3, diga se a vaga pede Python com "
              "`list_aggregate(list(skill = 'Python'), 'bool_or')`. Colunas: `id`, `tem_python`. Ordem por `id`.",
              "list_aggregate(list(skill = 'Python'), 'bool_or')",
              "SELECT id, list_aggregate(list(skill = 'Python'), 'bool_or') AS tem_python FROM vaga_skill "
              "WHERE id <= 3 GROUP BY id ORDER BY id", True),
    Exercicio(228, "duckdb", "list_filter sobre list",
              "Para as vagas de `id` 1 a 3, conte as skills que começam com `P` usando "
              "`len(list_filter(list(skill), s -> s LIKE 'P%'))`. Colunas: `id`, `n`. Ordem por `id`.",
              "len(list_filter(list(skill), s -> s LIKE 'P%'))",
              "SELECT id, len(list_filter(list(skill), s -> s LIKE 'P%')) AS n FROM vaga_skill "
              "WHERE id <= 3 GROUP BY id ORDER BY id", True),
    Exercicio(229, "duckdb", "struct_pack com colunas",
              "Para as vagas de `id` 1 a 3, monte `struct_pack(id := id, modelo := modelo)` e leia o campo "
              "`modelo` com `.modelo`. Colunas: `id`, `m`. Ordem por `id`.",
              "struct_pack(id := id, modelo := modelo).modelo",
              "SELECT id, struct_pack(id := id, modelo := modelo).modelo AS m FROM vagas "
              "WHERE id <= 3 ORDER BY id", True),
    Exercicio(230, "duckdb", "bool_and com GROUP BY",
              "Para as vagas de `id` 1 a 3, diga se NENHUMA skill é Python com "
              "`bool_and(skill <> 'Python')`. Colunas: `id`, `sem_python`. Ordem por `id`.",
              "bool_and(skill <> 'Python') ... GROUP BY id",
              "SELECT id, bool_and(skill <> 'Python') AS sem_python FROM vaga_skill "
              "WHERE id <= 3 GROUP BY id ORDER BY id", True),
    Exercicio(231, "duckdb", "list_distinct",
              "Conte os valores diferentes de `[1,2,2,3,3,3]` com `len(list_distinct(lista))`. "
              "Uma coluna: `n`.",
              "len(list_distinct([1,2,2,3,3,3]))",
              "SELECT len(list_distinct([1,2,2,3,3,3])) AS n"),
    Exercicio(232, "duckdb", "list_has_any",
              "Diga se `[1,2,3]` tem algum valor de `[3,4]` com `list_has_any`. Uma coluna: `tem`.",
              "list_has_any([1,2,3], [3,4])",
              "SELECT list_has_any([1,2,3], [3,4]) AS tem"),
    Exercicio(233, "duckdb", "list_has_all",
              "Diga se `[1,2,3]` tem todos os valores de `[1,3]` com `list_has_all`. Uma coluna: `tem`.",
              "list_has_all([1,2,3], [1,3])",
              "SELECT list_has_all([1,2,3], [1,3]) AS tem"),
    Exercicio(234, "duckdb", "array_to_string",
              "Junte `['a','b','c']` num texto separado por hífen com `array_to_string(lista, '-')`. "
              "Uma coluna: `texto`.",
              "array_to_string(['a','b','c'], '-')",
              "SELECT array_to_string(['a','b','c'], '-') AS texto"),
    Exercicio(235, "duckdb", "list_position",
              "Ache a posição de `'c'` em `['a','b','c']` com `list_position` (começa em 1). "
              "Uma coluna: `pos`.",
              "list_position(['a','b','c'], 'c')",
              "SELECT list_position(['a','b','c'], 'c') AS pos"),
    Exercicio(236, "duckdb", "map_entries",
              "Conte os pares de `map(['a','b'], [1,2])` com `len(map_entries(mapa))`. Uma coluna: `n`.",
              "len(map_entries(map(['a','b'], [1,2])))",
              "SELECT len(map_entries(map(['a','b'], [1,2]))) AS n"),
    Exercicio(237, "duckdb", "list_concat",
              "Junte `[1,2]` e `[3]` numa lista só com `list_concat`. Uma coluna: `lista`.",
              "list_concat([1,2], [3])",
              "SELECT list_concat([1,2], [3]) AS lista"),
    Exercicio(238, "duckdb", "list_has_any com GROUP BY",
              "Para as vagas de `id` 1 a 3, diga se a vaga pede Python ou SQL com "
              "`list_has_any(list(skill), ['Python','SQL'])`. Colunas: `id`, `pede`. Ordem por `id`.",
              "list_has_any(list(skill), ['Python','SQL'])",
              "SELECT id, list_has_any(list(skill), ['Python','SQL']) AS pede FROM vaga_skill "
              "WHERE id <= 3 GROUP BY id ORDER BY id", True),
    Exercicio(239, "duckdb", "array_to_string com ORDER BY",
              "Para as vagas de `id` 1 a 3, junte as skills em ordem alfabética com "
              "`array_to_string(list(skill ORDER BY skill), ', ')`. Colunas: `id`, `skills`. Ordem por `id`.",
              "array_to_string(list(skill ORDER BY skill), ', ')",
              "SELECT id, array_to_string(list(skill ORDER BY skill), ', ') AS skills FROM vaga_skill "
              "WHERE id <= 3 GROUP BY id ORDER BY id", True),
    Exercicio(240, "duckdb", "list_distinct por vaga",
              "Para as vagas de `id` 1 a 3, conte as skills diferentes com "
              "`len(list_distinct(list(skill)))`. Colunas: `id`, `n`. Ordem por `id`.",
              "len(list_distinct(list(skill)))",
              "SELECT id, len(list_distinct(list(skill))) AS n FROM vaga_skill "
              "WHERE id <= 3 GROUP BY id ORDER BY id", True),
    Exercicio(241, "duckdb", "list_zip",
              "Emparelhe `[1,2,3]` com `['a','b','c']` usando `list_zip` e conte os pares com `len`. "
              "Uma coluna: `n`.",
              "len(list_zip([1,2,3], ['a','b','c']))",
              "SELECT len(list_zip([1,2,3], ['a','b','c'])) AS n"),
    Exercicio(242, "duckdb", "list_zip e índice",
              "Emparelhe `[1,2]` com `['a','b']` com `list_zip` e pegue o segundo valor do segundo par "
              "(`[2][2]`). Uma coluna: `x`.",
              "list_zip([1,2], ['a','b'])[2][2]",
              "SELECT list_zip([1,2], ['a','b'])[2][2] AS x"),
    Exercicio(243, "duckdb", "list_reduce soma",
              "Some `[1,2,3,4]` com `list_reduce` e a lambda `(a, b) -> a + b`. Uma coluna: `soma`.",
              "list_reduce([1,2,3,4], (a, b) -> a + b)",
              "SELECT list_reduce([1,2,3,4], (a, b) -> a + b) AS soma"),
    Exercicio(244, "duckdb", "list_reduce texto",
              "Junte `['a','b','c']` num texto só com `list_reduce` e `a || b`. Uma coluna: `txt`.",
              "list_reduce(['a','b','c'], (a, b) -> a || b)",
              "SELECT list_reduce(['a','b','c'], (a, b) -> a || b) AS txt"),
    Exercicio(245, "duckdb", "list_transform com índice",
              "Multiplique cada item de `[10,20,30]` pela posição dele (`(x, i) -> x * i`) com "
              "`list_transform` e some tudo com `list_sum`. Uma coluna: `total`.",
              "list_transform(lista, (x, i) -> x * i)",
              "SELECT list_sum(list_transform([10,20,30], (x, i) -> x * i)) AS total"),
    Exercicio(246, "duckdb", "map_from_entries",
              "Monte um mapa com `map_from_entries([('a',1),('b',2)])` e pegue o valor da chave `'b'` "
              "com `map_extract(...)[1]`. Uma coluna: `v`.",
              "map_extract(map_from_entries([('a',1),('b',2)]), 'b')[1]",
              "SELECT map_extract(map_from_entries([('a',1),('b',2)]), 'b')[1] AS v"),
    Exercicio(247, "duckdb", "struct_update",
              "Troque o campo `a` de `{'a':1,'b':2}` por 9 com `struct_update(..., a := 9)` e leia o campo "
              "`.a`. Uma coluna: `a`.",
              "struct_update({'a':1,'b':2}, a := 9).a",
              "SELECT struct_update({'a':1,'b':2}, a := 9).a AS a"),
    Exercicio(248, "duckdb", "struct_insert",
              "Acrescente o campo `b` com valor 2 em `{'a':1}` com `struct_insert(..., b := 2)` e leia "
              "o campo `.b`. Uma coluna: `b`.",
              "struct_insert({'a':1}, b := 2).b",
              "SELECT struct_insert({'a':1}, b := 2).b AS b"),
    Exercicio(249, "duckdb", "list_resize",
              "Estique `[1,2]` para 4 itens preenchendo com 5 (`list_resize(lista, 4, 5)`) e some com "
              "`list_sum`. Uma coluna: `total`.",
              "list_sum(list_resize([1,2], 4, 5))",
              "SELECT list_sum(list_resize([1,2], 4, 5)) AS total"),
    Exercicio(250, "duckdb", "list_reduce com GROUP BY",
              "Para as vagas de `id` 1 a 3, some o tamanho dos nomes das skills com "
              "`list_reduce(list(length(skill)), (a, b) -> a + b)`. Colunas: `id`, `total`. Ordem por `id`.",
              "list_reduce(list(length(skill)), (a, b) -> a + b)",
              "SELECT id, list_reduce(list(length(skill)), (a, b) -> a + b) AS total FROM vaga_skill "
              "WHERE id <= 3 GROUP BY id ORDER BY id", True),
    Exercicio(251, "duckdb", "list_sort com NULLS LAST",
              "Ordene `[3, NULL, 1, 2]` de forma crescente deixando o `NULL` por último "
              "(`list_sort(lista, 'ASC', 'NULLS LAST')`) e pegue o último item com `[-1]`. "
              "Uma coluna: `ultimo` (deve vir vazia/NULL).",
              "list_sort([3, NULL, 1, 2], 'ASC', 'NULLS LAST')[-1]",
              "SELECT list_sort([3, NULL, 1, 2], 'ASC', 'NULLS LAST')[-1] AS ultimo"),
    Exercicio(252, "duckdb", "list_sort com NULLS FIRST",
              "Ordene `[3, NULL, 1, 2]` de forma decrescente com `NULL` primeiro "
              "(`list_sort(lista, 'DESC', 'NULLS FIRST')`) e pegue o segundo item. Uma coluna: `segundo`.",
              "list_sort([3, NULL, 1, 2], 'DESC', 'NULLS FIRST')[2]",
              "SELECT list_sort([3, NULL, 1, 2], 'DESC', 'NULLS FIRST')[2] AS segundo"),
    Exercicio(253, "duckdb", "list_aggregate com histogram",
              "Conte quantas vezes cada valor aparece em `['a','b','a']` com "
              "`list_aggregate(lista, 'histogram')` e leia a contagem do `'a'` com `map_extract(...)[1]`. "
              "Uma coluna: `qtd`.",
              "map_extract(list_aggregate(['a','b','a'], 'histogram'), 'a')[1]",
              "SELECT map_extract(list_aggregate(['a','b','a'], 'histogram'), 'a')[1] AS qtd"),
    Exercicio(254, "duckdb", "unnest de struct",
              "Abra o struct `{'a':1,'b':2}` em colunas com `unnest`. Colunas: `a`, `b`.",
              "SELECT unnest({'a':1,'b':2})",
              "SELECT unnest({'a':1,'b':2})"),
    Exercicio(255, "duckdb", "map_keys com filtro",
              "Das chaves de `MAP {'x':1,'yy':2,'z':3}`, fique só com as de 1 letra "
              "(`list_filter(map_keys(...), k -> length(k) = 1)`) e conte com `len`. Uma coluna: `qtd`.",
              "len(list_filter(map_keys(MAP {'x':1,'yy':2,'z':3}), k -> length(k) = 1))",
              "SELECT len(list_filter(map_keys(MAP {'x':1,'yy':2,'z':3}), k -> length(k) = 1)) AS qtd"),
    Exercicio(256, "duckdb", "list_bool_and",
              "Diga se todos os itens de `[true, true, false]` são verdadeiros com `list_bool_and`. "
              "Uma coluna: `todos`.",
              "list_bool_and([true, true, false])",
              "SELECT list_bool_and([true, true, false]) AS todos"),
    Exercicio(257, "duckdb", "list_bool_or",
              "Diga se algum item de `[false, false, true]` é verdadeiro com `list_bool_or`. "
              "Uma coluna: `algum`.",
              "list_bool_or([false, false, true])",
              "SELECT list_bool_or([false, false, true]) AS algum"),
    Exercicio(258, "duckdb", "list_aggregate com string_agg",
              "Junte `['a','b','c']` com `-` usando `list_aggregate(lista, 'string_agg', '-')`. "
              "Uma coluna: `txt`.",
              "list_aggregate(['a','b','c'], 'string_agg', '-')",
              "SELECT list_aggregate(['a','b','c'], 'string_agg', '-') AS txt"),
    Exercicio(259, "duckdb", "list_position",
              "Ache a posição do `'c'` em `['a','b','c']` com `list_position`. Uma coluna: `pos`.",
              "list_position(['a','b','c'], 'c')",
              "SELECT list_position(['a','b','c'], 'c') AS pos"),
    Exercicio(260, "duckdb", "list_aggregate com max por vaga",
              "Para as vagas de `id` 1 a 3, ache o maior tamanho de nome de skill com "
              "`list_aggregate(list(length(skill)), 'max')`. Colunas: `id`, `maior`. Ordem por `id`.",
              "list_aggregate(list(length(skill)), 'max')",
              "SELECT id, list_aggregate(list(length(skill)), 'max') AS maior FROM vaga_skill "
              "WHERE id <= 3 GROUP BY id ORDER BY id", True),
    Exercicio(261, "duckdb", "flatten",
              "Achate `[[1,2],[3]]` numa lista só com `flatten` e conte os itens com `len`. Uma coluna: `n`.",
              "len(flatten([[1,2],[3]]))",
              "SELECT len(flatten([[1,2],[3]])) AS n"),
    Exercicio(262, "duckdb", "flatten e soma",
              "Achate `[[1,2],[3,4]]` com `flatten` e some com `list_sum`. Uma coluna: `total`.",
              "list_sum(flatten([[1,2],[3,4]]))",
              "SELECT list_sum(flatten([[1,2],[3,4]])) AS total"),
    Exercicio(263, "duckdb", "list_aggregate com count",
              "Conte os itens não nulos de `[1, NULL, 3]` com `list_aggregate(lista, 'count')`. "
              "Uma coluna: `n`.",
              "list_aggregate([1, NULL, 3], 'count')",
              "SELECT list_aggregate([1, NULL, 3], 'count') AS n"),
    Exercicio(264, "duckdb", "list_aggregate com last",
              "Pegue o último item de `['a','b']` com `list_aggregate(lista, 'last')`. Uma coluna: `ult`.",
              "list_aggregate(['a','b'], 'last')",
              "SELECT list_aggregate(['a','b'], 'last') AS ult"),
    Exercicio(265, "duckdb", "list_aggregate com product",
              "Multiplique os itens de `[2,3,4]` com `list_aggregate(lista, 'product')`. Uma coluna: `prod`.",
              "list_aggregate([2,3,4], 'product')",
              "SELECT list_aggregate([2,3,4], 'product') AS prod"),
    Exercicio(266, "duckdb", "flatten com list_distinct",
              "Achate `[[1,2],[2,3]]`, tire os repetidos com `list_distinct` e conte com `len`. "
              "Uma coluna: `n`.",
              "len(list_distinct(flatten([[1,2],[2,3]])))",
              "SELECT len(list_distinct(flatten([[1,2],[2,3]]))) AS n"),
    Exercicio(267, "duckdb", "list_aggregate com first",
              "Pegue o primeiro item de `['x','y']` com `list_aggregate(lista, 'first')`. Uma coluna: `prim`.",
              "list_aggregate(['x','y'], 'first')",
              "SELECT list_aggregate(['x','y'], 'first') AS prim"),
    Exercicio(268, "duckdb", "list_aggregate com stddev_pop",
              "Calcule o desvio padrão populacional de `[2,4,4,4,5,5,7,9]` com "
              "`list_aggregate(lista, 'stddev_pop')`. Uma coluna: `dp`.",
              "list_aggregate([2,4,4,4,5,5,7,9], 'stddev_pop')",
              "SELECT list_aggregate([2,4,4,4,5,5,7,9], 'stddev_pop') AS dp"),
    Exercicio(269, "duckdb", "list_aggregate com count por vaga",
              "Para as vagas de `id` 1 a 3, conte as skills com "
              "`list_aggregate(list(skill), 'count')`. Colunas: `id`, `n`. Ordem por `id`.",
              "list_aggregate(list(skill), 'count')",
              "SELECT id, list_aggregate(list(skill), 'count') AS n FROM vaga_skill "
              "WHERE id <= 3 GROUP BY id ORDER BY id", True),
    Exercicio(270, "duckdb", "list_aggregate com min por vaga",
              "Para as vagas de `id` 1 a 3, ache o menor tamanho de nome de skill com "
              "`list_aggregate(list(length(skill)), 'min')`. Colunas: `id`, `menor`. Ordem por `id`.",
              "list_aggregate(list(length(skill)), 'min')",
              "SELECT id, list_aggregate(list(length(skill)), 'min') AS menor FROM vaga_skill "
              "WHERE id <= 3 GROUP BY id ORDER BY id", True),
    Exercicio(271, "duckdb", "list_aggregate com bit_and",
              "Faça o E bit a bit dos itens de `[12, 10]` com `list_aggregate(lista, 'bit_and')`. "
              "Uma coluna: `r`.",
              "list_aggregate([12, 10], 'bit_and')",
              "SELECT list_aggregate([12, 10], 'bit_and') AS r"),
    Exercicio(272, "duckdb", "list_aggregate com bit_or",
              "Faça o OU bit a bit dos itens de `[1, 2, 4]` com `list_aggregate(lista, 'bit_or')`. "
              "Uma coluna: `r`.",
              "list_aggregate([1, 2, 4], 'bit_or')",
              "SELECT list_aggregate([1, 2, 4], 'bit_or') AS r"),
    Exercicio(273, "duckdb", "list_has_all com map_keys",
              "Confira se as chaves do mapa `MAP {'a': 1, 'b': 2}` contêm `['a', 'b']` com "
              "`list_has_all(map_keys(mapa), lista)`. Uma coluna: `tem`.",
              "list_has_all(map_keys(MAP {'a': 1, 'b': 2}), ['a', 'b'])",
              "SELECT list_has_all(map_keys(MAP {'a': 1, 'b': 2}), ['a', 'b']) AS tem"),
    Exercicio(274, "duckdb", "struct_extract",
              "Pegue o campo `y` de `{'x': 5, 'y': 7}` com `struct_extract`. Uma coluna: `y`.",
              "struct_extract({'x': 5, 'y': 7}, 'y')",
              "SELECT struct_extract({'x': 5, 'y': 7}, 'y') AS y"),
    Exercicio(275, "duckdb", "list_apply com índice",
              "Multiplique cada item de `[10, 20, 30]` pela posição dele (começa em 1) com "
              "`list_apply(lista, (x, i) -> ...)`. Uma coluna: `r`.",
              "list_apply([10, 20, 30], (x, i) -> x * i)",
              "SELECT list_apply([10, 20, 30], (x, i) -> x * i) AS r"),
    Exercicio(276, "duckdb", "map_values com filtro",
              "Nos valores do mapa `MAP {'a': 1, 'b': 5}`, conte os maiores que 2 com `map_values`, "
              "`list_filter` e `len`. Uma coluna: `n`.",
              "len(list_filter(map_values(MAP {'a': 1, 'b': 5}), x -> x > 2))",
              "SELECT len(list_filter(map_values(MAP {'a': 1, 'b': 5}), x -> x > 2)) AS n"),
    Exercicio(277, "duckdb", "list_aggregate com bit_xor",
              "Faça o OU exclusivo bit a bit dos itens de `[5, 3]` com `list_aggregate(lista, 'bit_xor')`. "
              "Uma coluna: `r`.",
              "list_aggregate([5, 3], 'bit_xor')",
              "SELECT list_aggregate([5, 3], 'bit_xor') AS r"),
    Exercicio(278, "duckdb", "list_aggregate com avg",
              "Calcule a média de `[1, 2, 3, 4]` com `list_aggregate(lista, 'avg')`. Uma coluna: `media`.",
              "list_aggregate([1, 2, 3, 4], 'avg')",
              "SELECT list_aggregate([1, 2, 3, 4], 'avg') AS media"),
    Exercicio(279, "duckdb", "list_aggregate com max por vaga",
              "Para as vagas de `id` 1 a 3, ache a maior skill (ordem alfabética) com "
              "`list_aggregate(list(skill), 'max')`. Colunas: `id`, `maior`. Ordem por `id`.",
              "list_aggregate(list(skill), 'max')",
              "SELECT id, list_aggregate(list(skill), 'max') AS maior FROM vaga_skill "
              "WHERE id <= 3 GROUP BY id ORDER BY id", True),
    Exercicio(280, "duckdb", "list_aggregate com bit_or por vaga",
              "Para as vagas de `id` 1 a 3, faça o OU bit a bit dos tamanhos dos nomes de skill com "
              "`list_aggregate(list(length(skill)), 'bit_or')`. Colunas: `id`, `r`. Ordem por `id`.",
              "list_aggregate(list(length(skill)), 'bit_or')",
              "SELECT id, list_aggregate(list(length(skill)), 'bit_or') AS r FROM vaga_skill "
              "WHERE id <= 3 GROUP BY id ORDER BY id", True),
    Exercicio(281, "duckdb", "list_aggregate com bit_and",
              "Faça o E bit a bit dos itens de `[12, 10, 14]` com `list_aggregate(lista, 'bit_and')`. "
              "Uma coluna: `r`.",
              "list_aggregate([12, 10, 14], 'bit_and')",
              "SELECT list_aggregate([12, 10, 14], 'bit_and') AS r"),
    Exercicio(282, "duckdb", "map_keys com list_sort",
              "Liste as chaves do mapa `MAP {'b': 2, 'a': 1, 'c': 3}` em ordem alfabética, juntando "
              "`map_keys` e `list_sort`. Uma coluna: `chaves`.",
              "list_sort(map_keys(mapa))",
              "SELECT list_sort(map_keys(MAP {'b': 2, 'a': 1, 'c': 3})) AS chaves"),
    Exercicio(283, "duckdb", "Primeira chave do mapa por vaga",
              "Para as vagas de `id` 1 a 3, monte um mapa `skill -> tamanho do nome` com "
              "`map(list(skill), list(length(skill)))` e pegue a primeira chave em ordem alfabética "
              "(`list_sort`, `map_keys` e `list_extract`). Colunas: `id`, `primeira`. Ordem por `id`.",
              "list_extract(list_sort(map_keys(map(...))), 1)",
              "SELECT id, list_extract(list_sort(map_keys(map(list(skill), list(length(skill))))), 1) "
              "AS primeira FROM vaga_skill WHERE id <= 3 GROUP BY id ORDER BY id", True),
    Exercicio(284, "duckdb", "struct_pack com struct_extract",
              "Monte uma struct com `nome := 'Ana'` e `idade := 30` usando `struct_pack` e extraia a "
              "idade com `struct_extract`. Uma coluna: `idade`.",
              "struct_extract(struct_pack(nome := 'Ana', idade := 30), 'idade')",
              "SELECT struct_extract(struct_pack(nome := 'Ana', idade := 30), 'idade') AS idade"),
    Exercicio(285, "duckdb", "struct_pack com struct_extract por vaga",
              "Para as vagas de `id` 1 a 3, empacote `n := count(*)` e `maior := max(skill)` em uma "
              "struct com `struct_pack` e extraia só o `n` com `struct_extract`. "
              "Colunas: `id`, `n`. Ordem por `id`.",
              "struct_extract(struct_pack(n := count(*), maior := max(skill)), 'n')",
              "SELECT id, struct_extract(struct_pack(n := count(*), maior := max(skill)), 'n') AS n "
              "FROM vaga_skill WHERE id <= 3 GROUP BY id ORDER BY id", True),
    Exercicio(286, "duckdb", "list_apply com list_sum",
              "Eleve ao quadrado cada item de `[1, 2, 3]` com `list_apply` e some o resultado com "
              "`list_sum`. Uma coluna: `soma`.",
              "list_sum(list_apply([1, 2, 3], x -> x * x))",
              "SELECT list_sum(list_apply([1, 2, 3], x -> x * x)) AS soma"),
    Exercicio(287, "duckdb", "list_apply com list_sum por vaga",
              "Para as vagas de `id` 1 a 3, some o tamanho dos nomes de skill com "
              "`list_sum(list_apply(list(skill), s -> length(s)))`. Colunas: `id`, `soma`. "
              "Ordem por `id`.",
              "list_sum(list_apply(list(skill), s -> length(s)))",
              "SELECT id, list_sum(list_apply(list(skill), s -> length(s))) AS soma FROM vaga_skill "
              "WHERE id <= 3 GROUP BY id ORDER BY id", True),
    Exercicio(288, "duckdb", "list_has_all com list_distinct",
              "Diga se a lista `[1, 2, 2, 3]`, sem repetidos (`list_distinct`), contém todos os itens "
              "de `[1, 3]` (`list_has_all`). Uma coluna: `tem`.",
              "list_has_all(list_distinct([1, 2, 2, 3]), [1, 3])",
              "SELECT list_has_all(list_distinct([1, 2, 2, 3]), [1, 3]) AS tem"),
    Exercicio(289, "duckdb", "list_has_all com list_distinct por vaga",
              "Para as vagas de `id` 1 a 5, diga se a vaga pede `Python` e `SQL` ao mesmo tempo com "
              "`list_has_all(list_distinct(list(skill)), ['Python', 'SQL'])`. Colunas: `id`, `tem`. "
              "Ordem por `id`.",
              "list_has_all(list_distinct(list(skill)), ['Python', 'SQL'])",
              "SELECT id, list_has_all(list_distinct(list(skill)), ['Python', 'SQL']) AS tem "
              "FROM vaga_skill WHERE id <= 5 GROUP BY id ORDER BY id", True),
    Exercicio(290, "duckdb", "list_aggregate com median",
              "Ache a mediana de `[1, 2, 3, 10]` com `list_aggregate(lista, 'median')`. "
              "Uma coluna: `mediana`.",
              "list_aggregate([1, 2, 3, 10], 'median')",
              "SELECT list_aggregate([1, 2, 3, 10], 'median') AS mediana"),
    Exercicio(291, "duckdb", "list_aggregate com mode",
              "Ache o valor que mais aparece em `[1, 2, 2, 3, 3, 3]` com `list_aggregate(lista, 'mode')`. "
              "Uma coluna: `moda`.",
              "list_aggregate([1, 2, 2, 3, 3, 3], 'mode')",
              "SELECT list_aggregate([1, 2, 2, 3, 3, 3], 'mode') AS moda"),
    Exercicio(292, "duckdb", "list_aggregate com mode por vaga",
              "Para as vagas de `id` 1 a 3, ache o tamanho de skill mais comum com "
              "`list_aggregate(list(length(skill)), 'mode')`. Colunas: `id`, `moda`. Ordem por `id`.",
              "list_aggregate(list(length(skill)), 'mode')",
              "SELECT id, list_aggregate(list(length(skill)), 'mode') AS moda FROM vaga_skill "
              "WHERE id <= 3 GROUP BY id ORDER BY id", True),
    Exercicio(293, "duckdb", "list_aggregate com var_pop",
              "Calcule a variância populacional de `[2, 4, 4, 4, 5, 5, 7, 9]` com "
              "`list_aggregate(lista, 'var_pop')`. Uma coluna: `variancia`.",
              "list_aggregate([2, 4, 4, 4, 5, 5, 7, 9], 'var_pop')",
              "SELECT list_aggregate([2, 4, 4, 4, 5, 5, 7, 9], 'var_pop') AS variancia"),
    Exercicio(294, "duckdb", "list_filter",
              "Deixe só os números pares de `[1, 2, 3, 4, 5, 6]` com `list_filter(lista, x -> x % 2 = 0)`. "
              "Uma coluna: `pares`.",
              "list_filter([1, 2, 3, 4, 5, 6], x -> x % 2 = 0)",
              "SELECT list_filter([1, 2, 3, 4, 5, 6], x -> x % 2 = 0) AS pares"),
    Exercicio(295, "duckdb", "list_filter por vaga",
              "Para as vagas de `id` 1 a 3, conte as skills com nome de mais de 6 letras com "
              "`len(list_filter(list(skill), s -> length(s) > 6))`. Colunas: `id`, `longas`. "
              "Ordem por `id`.",
              "len(list_filter(list(skill), s -> length(s) > 6))",
              "SELECT id, len(list_filter(list(skill), s -> length(s) > 6)) AS longas FROM vaga_skill "
              "WHERE id <= 3 GROUP BY id ORDER BY id", True),
    Exercicio(296, "duckdb", "list_aggregate com sum",
              "Some `[5, 8, 1]` com `list_aggregate(lista, 'sum')`. Uma coluna: `soma`.",
              "list_aggregate([5, 8, 1], 'sum')",
              "SELECT list_aggregate([5, 8, 1], 'sum') AS soma"),
    Exercicio(297, "duckdb", "list_aggregate com sum por vaga",
              "Para as vagas de `id` 1 a 3, some o tamanho dos nomes de skill com "
              "`list_aggregate(list(length(skill)), 'sum')`. Colunas: `id`, `soma`. Ordem por `id`.",
              "list_aggregate(list(length(skill)), 'sum')",
              "SELECT id, list_aggregate(list(length(skill)), 'sum') AS soma FROM vaga_skill "
              "WHERE id <= 3 GROUP BY id ORDER BY id", True),
    Exercicio(298, "duckdb", "list_aggregate com min de texto",
              "Ache a primeira palavra em ordem alfabética de `['b', 'a', 'c']` com "
              "`list_aggregate(lista, 'min')`. Uma coluna: `menor`.",
              "list_aggregate(['b', 'a', 'c'], 'min')",
              "SELECT list_aggregate(['b', 'a', 'c'], 'min') AS menor"),
    Exercicio(299, "duckdb", "list_filter com list_sum",
              "Some só os números maiores que 3 de `[1, 2, 3, 4, 5, 6]` com "
              "`list_sum(list_filter(lista, x -> x > 3))`. Uma coluna: `soma`.",
              "list_sum(list_filter([1, 2, 3, 4, 5, 6], x -> x > 3))",
              "SELECT list_sum(list_filter([1, 2, 3, 4, 5, 6], x -> x > 3)) AS soma"),
    Exercicio(300, "duckdb", "list_aggregate com max de texto",
              "Ache a última palavra em ordem alfabética de `['b', 'a', 'c']` com "
              "`list_aggregate(lista, 'max')`. Uma coluna: `maior`.",
              "list_aggregate(['b', 'a', 'c'], 'max')",
              "SELECT list_aggregate(['b', 'a', 'c'], 'max') AS maior"),
    Exercicio(301, "duckdb", "list_aggregate com median",
              "Ache a mediana de `[1, 3, 5, 7, 100]` com `list_aggregate(lista, 'median')`. "
              "Uma coluna: `mediana`.",
              "list_aggregate([1, 3, 5, 7, 100], 'median')",
              "SELECT list_aggregate([1, 3, 5, 7, 100], 'median') AS mediana"),
    Exercicio(302, "duckdb", "list_aggregate com median por vaga",
              "Para as vagas de `id` 1 a 3, ache a mediana do tamanho dos nomes de skill com "
              "`list_aggregate(list(length(skill)), 'median')`. Colunas: `id`, `mediana`. Ordem por `id`.",
              "list_aggregate(list(length(skill)), 'median')",
              "SELECT id, list_aggregate(list(length(skill)), 'median') AS mediana FROM vaga_skill "
              "WHERE id <= 3 GROUP BY id ORDER BY id", True),
    Exercicio(303, "duckdb", "list_aggregate com bool_and",
              "Descubra se todos os números de `[2, 4, 6]` são pares com "
              "`list_aggregate(list_transform(lista, x -> x % 2 = 0), 'bool_and')`. "
              "Uma coluna: `todos_pares`.",
              "list_aggregate(list_transform([2, 4, 6], x -> x % 2 = 0), 'bool_and')",
              "SELECT list_aggregate(list_transform([2, 4, 6], x -> x % 2 = 0), 'bool_and') AS todos_pares"),
    Exercicio(304, "duckdb", "list_aggregate com bool_or",
              "Descubra se algum número de `[1, 3, 4]` é par com "
              "`list_aggregate(list_transform(lista, x -> x % 2 = 0), 'bool_or')`. "
              "Uma coluna: `algum_par`.",
              "list_aggregate(list_transform([1, 3, 4], x -> x % 2 = 0), 'bool_or')",
              "SELECT list_aggregate(list_transform([1, 3, 4], x -> x % 2 = 0), 'bool_or') AS algum_par"),
    Exercicio(305, "duckdb", "list_reverse",
              "Inverta a ordem de `[1, 2, 3]` com `list_reverse`. Uma coluna: `invertida`.",
              "list_reverse([1, 2, 3])",
              "SELECT list_reverse([1, 2, 3]) AS invertida"),
    Exercicio(306, "duckdb", "list_distinct com len",
              "Conte quantos valores diferentes há em `[1, 1, 2, 3, 3]` com `len(list_distinct(lista))`. "
              "Uma coluna: `diferentes`.",
              "len(list_distinct([1, 1, 2, 3, 3]))",
              "SELECT len(list_distinct([1, 1, 2, 3, 3])) AS diferentes"),
    Exercicio(307, "duckdb", "list_position",
              "Ache a posição (começa em 1) de `'c'` em `['a', 'b', 'c']` com `list_position`. "
              "Uma coluna: `posicao`.",
              "list_position(['a', 'b', 'c'], 'c')",
              "SELECT list_position(['a', 'b', 'c'], 'c') AS posicao"),
    Exercicio(308, "duckdb", "list_aggregate com count por vaga",
              "Para as vagas de `id` 1 a 3, conte as skills com "
              "`list_aggregate(list(skill), 'count')`. Colunas: `id`, `total`. Ordem por `id`.",
              "list_aggregate(list(skill), 'count')",
              "SELECT id, list_aggregate(list(skill), 'count') AS total FROM vaga_skill "
              "WHERE id <= 3 GROUP BY id ORDER BY id", True),
    Exercicio(309, "duckdb", "list_aggregate com avg",
              "Calcule a média de `[2, 4, 9]` com `list_aggregate(lista, 'avg')`. "
              "Uma coluna: `media`.",
              "list_aggregate([2, 4, 9], 'avg')",
              "SELECT list_aggregate([2, 4, 9], 'avg') AS media"),
    Exercicio(310, "duckdb", "list_sort com list_reverse",
              "Ordene `[3, 1, 2]` do maior para o menor com `list_reverse(list_sort(lista))`. "
              "Uma coluna: `ordenada`.",
              "list_reverse(list_sort([3, 1, 2]))",
              "SELECT list_reverse(list_sort([3, 1, 2])) AS ordenada"),
    Exercicio(311, "duckdb", "list_inner_product",
              "Calcule o produto interno de `[1, 2, 3]` e `[4, 5, 6]` com `list_inner_product`. "
              "Uma coluna: `produto`.",
              "list_inner_product([1, 2, 3], [4, 5, 6])",
              "SELECT list_inner_product([1, 2, 3], [4, 5, 6]) AS produto"),
    Exercicio(312, "duckdb", "list_select",
              "Pegue os itens das posições 1 e 3 de `['a', 'b', 'c', 'd']` com `list_select`. "
              "Uma coluna: `escolhidas`.",
              "list_select(['a', 'b', 'c', 'd'], [1, 3])",
              "SELECT list_select(['a', 'b', 'c', 'd'], [1, 3]) AS escolhidas"),
    Exercicio(313, "duckdb", "list_where",
              "Mantenha de `['a', 'b', 'c']` só os itens marcados `[true, false, true]` com `list_where`. "
              "Uma coluna: `filtradas`.",
              "list_where(['a', 'b', 'c'], [true, false, true])",
              "SELECT list_where(['a', 'b', 'c'], [true, false, true]) AS filtradas"),
    Exercicio(314, "duckdb", "list_grade_up",
              "Ache as posições que ordenariam `[30, 10, 20]` com `list_grade_up`. "
              "Uma coluna: `posicoes`.",
              "list_grade_up([30, 10, 20])",
              "SELECT list_grade_up([30, 10, 20]) AS posicoes"),
    Exercicio(315, "duckdb", "list_aggregate com mad",
              "Calcule o desvio absoluto mediano de `[1, 2, 3, 4, 5]` com `list_aggregate(lista, 'mad')`. "
              "Uma coluna: `desvio`.",
              "list_aggregate([1, 2, 3, 4, 5], 'mad')",
              "SELECT list_aggregate([1, 2, 3, 4, 5], 'mad') AS desvio"),
    Exercicio(316, "duckdb", "list_aggregate com var_samp",
              "Calcule a variância amostral de `[1, 2, 3, 4]` com `list_aggregate(lista, 'var_samp')`. "
              "Uma coluna: `variancia`.",
              "list_aggregate([1, 2, 3, 4], 'var_samp')",
              "SELECT list_aggregate([1, 2, 3, 4], 'var_samp') AS variancia"),
    Exercicio(317, "duckdb", "list_aggregate com entropy",
              "Calcule a entropia de `[1, 1, 2, 2]` com `list_aggregate(lista, 'entropy')`. "
              "Uma coluna: `entropia`.",
              "list_aggregate([1, 1, 2, 2], 'entropy')",
              "SELECT list_aggregate([1, 1, 2, 2], 'entropy') AS entropia"),
    Exercicio(318, "duckdb", "list_aggregate com var_pop por vaga",
              "Para as vagas de `id` 1 a 3, calcule a variância do tamanho dos nomes de skill com "
              "`list_aggregate(list(length(skill)), 'var_pop')`. Colunas: `id`, `variancia`. Ordem por `id`.",
              "list_aggregate(list(length(skill)), 'var_pop')",
              "SELECT id, list_aggregate(list(length(skill)), 'var_pop') AS variancia FROM vaga_skill "
              "WHERE id <= 3 GROUP BY id ORDER BY id", True),
    Exercicio(319, "duckdb", "list_cosine_similarity",
              "Calcule a similaridade de cosseno de `[1, 0]` e `[1, 0]` com `list_cosine_similarity`. "
              "Uma coluna: `similaridade`.",
              "list_cosine_similarity([1, 0], [1, 0])",
              "SELECT list_cosine_similarity([1, 0], [1, 0]) AS similaridade"),
    Exercicio(320, "duckdb", "list_value",
              "Monte a lista `[1, 2, 3]` com `list_value(1, 2, 3)`. Uma coluna: `lista`.",
              "list_value(1, 2, 3)",
              "SELECT list_value(1, 2, 3) AS lista"),
    Exercicio(321, "duckdb", "list_cosine_distance",
              "Calcule a distância de cosseno de `[1, 0]` e `[0, 1]` com `list_cosine_distance`. "
              "Uma coluna: `distancia`.",
              "list_cosine_distance([1, 0], [0, 1])",
              "SELECT list_cosine_distance([1, 0], [0, 1]) AS distancia"),
    Exercicio(322, "duckdb", "list_distance",
              "Calcule a distância euclidiana de `[0, 0]` a `[3, 4]` com `list_distance`. "
              "Uma coluna: `distancia`.",
              "list_distance([0, 0], [3, 4])",
              "SELECT list_distance([0, 0], [3, 4]) AS distancia"),
    Exercicio(323, "duckdb", "list_negative_inner_product",
              "Calcule o produto interno negativo de `[1, 2]` e `[3, 4]` com `list_negative_inner_product`. "
              "Uma coluna: `produto`.",
              "list_negative_inner_product([1, 2], [3, 4])",
              "SELECT list_negative_inner_product([1, 2], [3, 4]) AS produto"),
    Exercicio(324, "duckdb", "list_aggregate com approx_count_distinct",
              "Conte os valores distintos de `[1, 2, 2, 3, 3, 3]` com `list_aggregate(lista, 'approx_count_distinct')`. "
              "Uma coluna: `distintos`.",
              "list_aggregate([1, 2, 2, 3, 3, 3], 'approx_count_distinct')",
              "SELECT list_aggregate([1, 2, 2, 3, 3, 3], 'approx_count_distinct') AS distintos"),
    Exercicio(325, "duckdb", "list_aggregate com sem",
              "Calcule o erro padrão da média de `[1, 2, 3, 4]` com `list_aggregate(lista, 'sem')`. "
              "Uma coluna: `erro`.",
              "list_aggregate([1, 2, 3, 4], 'sem')",
              "SELECT list_aggregate([1, 2, 3, 4], 'sem') AS erro"),
    Exercicio(326, "duckdb", "list_aggregate com stddev_samp",
              "Calcule o desvio padrão amostral de `[1, 2, 3, 4]` com `list_aggregate(lista, 'stddev_samp')`. "
              "Uma coluna: `desvio`.",
              "list_aggregate([1, 2, 3, 4], 'stddev_samp')",
              "SELECT list_aggregate([1, 2, 3, 4], 'stddev_samp') AS desvio"),
    Exercicio(327, "duckdb", "list_aggregate com stddev_samp por vaga",
              "Para as vagas de `id` 1 a 3, calcule o desvio padrão amostral do tamanho dos nomes de skill com "
              "`list_aggregate(list(length(skill)), 'stddev_samp')`. Colunas: `id`, `desvio`. Ordem por `id`.",
              "list_aggregate(list(length(skill)), 'stddev_samp')",
              "SELECT id, list_aggregate(list(length(skill)), 'stddev_samp') AS desvio FROM vaga_skill "
              "WHERE id <= 3 GROUP BY id ORDER BY id", True),
    Exercicio(328, "duckdb", "list_aggregate com fsum",
              "Some `[0.1, 0.2, 0.3]` sem erro de arredondamento com `list_aggregate(lista, 'fsum')`. "
              "Uma coluna: `soma`.",
              "list_aggregate([0.1, 0.2, 0.3], 'fsum')",
              "SELECT list_aggregate([0.1, 0.2, 0.3], 'fsum') AS soma"),
    Exercicio(329, "duckdb", "list_aggregate com skewness",
              "Calcule a assimetria de `[1, 2, 3, 4]` com `list_aggregate(lista, 'skewness')`. "
              "Uma coluna: `assimetria`.",
              "list_aggregate([1, 2, 3, 4], 'skewness')",
              "SELECT list_aggregate([1, 2, 3, 4], 'skewness') AS assimetria"),
    Exercicio(330, "duckdb", "list_aggregate com mean",
              "Calcule a média de `[1, 2, 3, 4]` com `list_aggregate(lista, 'mean')`. "
              "Uma coluna: `media`.",
              "list_aggregate([1, 2, 3, 4], 'mean')",
              "SELECT list_aggregate([1, 2, 3, 4], 'mean') AS media"),
    Exercicio(331, "duckdb", "list_aggregate com bit_and",
              "Calcule o E bit a bit de `[12, 10]` com `list_aggregate(lista, 'bit_and')`. "
              "Uma coluna: `resultado`.",
              "list_aggregate([12, 10], 'bit_and')",
              "SELECT list_aggregate([12, 10], 'bit_and') AS resultado"),
    Exercicio(332, "duckdb", "list_aggregate com bit_or",
              "Calcule o OU bit a bit de `[12, 3]` com `list_aggregate(lista, 'bit_or')`. "
              "Uma coluna: `resultado`.",
              "list_aggregate([12, 3], 'bit_or')",
              "SELECT list_aggregate([12, 3], 'bit_or') AS resultado"),
    Exercicio(333, "duckdb", "list_aggregate com bit_xor",
              "Calcule o OU exclusivo bit a bit de `[5, 3]` com `list_aggregate(lista, 'bit_xor')`. "
              "Uma coluna: `resultado`.",
              "list_aggregate([5, 3], 'bit_xor')",
              "SELECT list_aggregate([5, 3], 'bit_xor') AS resultado"),
    Exercicio(334, "duckdb", "list_aggregate com string_agg",
              "Junte `['a', 'b', 'c']` com hífen usando `list_aggregate(lista, 'string_agg', '-')`. "
              "Uma coluna: `texto`.",
              "list_aggregate(['a', 'b', 'c'], 'string_agg', '-')",
              "SELECT list_aggregate(['a', 'b', 'c'], 'string_agg', '-') AS texto"),
    Exercicio(335, "duckdb", "list_aggregate com first",
              "Pegue o primeiro valor de `[7, 8, 9]` com `list_aggregate(lista, 'first')`. "
              "Uma coluna: `primeiro`.",
              "list_aggregate([7, 8, 9], 'first')",
              "SELECT list_aggregate([7, 8, 9], 'first') AS primeiro"),
    Exercicio(336, "duckdb", "list_aggregate com last",
              "Pegue o último valor de `[7, 8, 9]` com `list_aggregate(lista, 'last')`. "
              "Uma coluna: `ultimo`.",
              "list_aggregate([7, 8, 9], 'last')",
              "SELECT list_aggregate([7, 8, 9], 'last') AS ultimo"),
    Exercicio(337, "duckdb", "list_aggregate com favg",
              "Calcule a média de `[1.5, 2.5]` com `list_aggregate(lista, 'favg')`. "
              "Uma coluna: `media`.",
              "list_aggregate([1.5, 2.5], 'favg')",
              "SELECT list_aggregate([1.5, 2.5], 'favg') AS media"),
    Exercicio(338, "duckdb", "list_aggregate com bit_or por vaga",
              "Para as vagas de `id` 1 a 3, faça o OU bit a bit do tamanho dos nomes de skill com "
              "`list_aggregate(list(length(skill)), 'bit_or')`. Colunas: `id`, `resultado`. Ordem por `id`.",
              "list_aggregate(list(length(skill)), 'bit_or')",
              "SELECT id, list_aggregate(list(length(skill)), 'bit_or') AS resultado FROM vaga_skill "
              "WHERE id <= 3 GROUP BY id ORDER BY id", True),
    Exercicio(339, "duckdb", "list_aggregate com kurtosis",
              "Calcule a curtose de `[1, 2, 3, 4, 5]` com `list_aggregate(lista, 'kurtosis')`. "
              "Uma coluna: `curtose`.",
              "list_aggregate([1, 2, 3, 4, 5], 'kurtosis')",
              "SELECT list_aggregate([1, 2, 3, 4, 5], 'kurtosis') AS curtose"),
    Exercicio(340, "duckdb", "list_aggregate com count e NULL",
              "Conte os valores não nulos de `[1, NULL, 3]` com `list_aggregate(lista, 'count')`. "
              "Uma coluna: `total`.",
              "list_aggregate([1, NULL, 3], 'count')",
              "SELECT list_aggregate([1, NULL, 3], 'count') AS total"),
    Exercicio(341, "duckdb", "list_aggregate com approx_quantile",
              "Calcule a mediana aproximada de `[1, 2, 3, 4, 5]` com `list_aggregate(lista, 'approx_quantile', 0.5)`. "
              "Uma coluna: `mediana`.",
              "list_aggregate([1, 2, 3, 4, 5], 'approx_quantile', 0.5)",
              "SELECT list_aggregate([1, 2, 3, 4, 5], 'approx_quantile', 0.5) AS mediana"),
    Exercicio(342, "duckdb", "list_aggregate com any_value",
              "Pegue um valor qualquer de `['x', 'y', 'z']` com `list_aggregate(lista, 'any_value')`. "
              "Uma coluna: `valor`.",
              "list_aggregate(['x', 'y', 'z'], 'any_value')",
              "SELECT list_aggregate(['x', 'y', 'z'], 'any_value') AS valor"),
    Exercicio(343, "duckdb", "list_aggregate com quantile_cont",
              "Calcule o primeiro quartil de `[1, 2, 3, 4, 5]` com `list_aggregate(lista, 'quantile_cont', 0.25)`. "
              "Uma coluna: `q1`.",
              "list_aggregate([1, 2, 3, 4, 5], 'quantile_cont', 0.25)",
              "SELECT list_aggregate([1, 2, 3, 4, 5], 'quantile_cont', 0.25) AS q1"),
    Exercicio(344, "duckdb", "list_aggregate com quantile_disc",
              "Calcule a mediana discreta de `[3, 1, 2, 4]` com `list_aggregate(lista, 'quantile_disc', 0.5)`. "
              "Uma coluna: `mediana`.",
              "list_aggregate([3, 1, 2, 4], 'quantile_disc', 0.5)",
              "SELECT list_aggregate([3, 1, 2, 4], 'quantile_disc', 0.5) AS mediana"),
    Exercicio(345, "duckdb", "covar_pop em pares de valores",
              "Com os pares `(1, 3), (2, 5), (3, 7), (4, 9)` nas colunas `x` e `y`, calcule a covariância "
              "populacional com `covar_pop(x, y)`. Uma coluna: `cov`.",
              "covar_pop(",
              "SELECT covar_pop(x, y) AS cov FROM (VALUES (1, 3), (2, 5), (3, 7), (4, 9)) t(x, y)"),
    Exercicio(346, "duckdb", "regr_slope em pares de valores",
              "Com os pares `(1, 3), (2, 5), (3, 7), (4, 9)` nas colunas `x` e `y`, calcule a inclinação da reta "
              "com `regr_slope(y, x)`. Uma coluna: `inclinacao`.",
              "regr_slope(",
              "SELECT regr_slope(y, x) AS inclinacao FROM (VALUES (1, 3), (2, 5), (3, 7), (4, 9)) t(x, y)"),
    Exercicio(347, "duckdb", "regr_intercept em pares de valores",
              "Com os pares `(1, 3), (2, 5), (3, 7), (4, 9)` nas colunas `x` e `y`, calcule onde a reta corta o eixo y "
              "com `regr_intercept(y, x)`. Uma coluna: `intercepto`.",
              "regr_intercept(",
              "SELECT regr_intercept(y, x) AS intercepto FROM (VALUES (1, 3), (2, 5), (3, 7), (4, 9)) t(x, y)"),
    Exercicio(348, "duckdb", "corr arredondada",
              "Com os pares `(1, 3), (2, 5), (3, 7), (4, 9)` nas colunas `x` e `y`, calcule a correlação com "
              "`corr(x, y)`, arredondada a 4 casas com `round`. Uma coluna: `correlacao`.",
              "corr(",
              "SELECT round(corr(x, y), 4) AS correlacao FROM (VALUES (1, 3), (2, 5), (3, 7), (4, 9)) t(x, y)"),
    Exercicio(349, "duckdb", "regr_r2 arredondada",
              "Com os pares `(1, 3), (2, 5), (3, 7), (4, 9)` nas colunas `x` e `y`, calcule o R² da reta com "
              "`regr_r2(y, x)`, arredondado a 4 casas com `round`. Uma coluna: `r2`.",
              "regr_r2(",
              "SELECT round(regr_r2(y, x), 4) AS r2 FROM (VALUES (1, 3), (2, 5), (3, 7), (4, 9)) t(x, y)"),
    Exercicio(350, "duckdb", "regr_avgy em pares de valores",
              "Com os pares `(1, 3), (2, 5), (3, 7), (4, 9)` nas colunas `x` e `y`, calcule a média de `y` com "
              "`regr_avgy(y, x)`. Uma coluna: `media_y`.",
              "regr_avgy(",
              "SELECT regr_avgy(y, x) AS media_y FROM (VALUES (1, 3), (2, 5), (3, 7), (4, 9)) t(x, y)"),
    Exercicio(351, "duckdb", "regr_count em pares de valores",
              "Com os pares `(1, 3), (2, 5), (3, 7), (4, 9)` nas colunas `x` e `y`, conte os pares com "
              "`regr_count(y, x)`. Uma coluna: `pares`.",
              "regr_count(",
              "SELECT regr_count(y, x) AS pares FROM (VALUES (1, 3), (2, 5), (3, 7), (4, 9)) t(x, y)"),
    Exercicio(352, "duckdb", "regr_sxx em pares de valores",
              "Com os pares `(1, 3), (2, 5), (3, 7), (4, 9)` nas colunas `x` e `y`, calcule a soma dos quadrados "
              "dos desvios de `x` com `regr_sxx(y, x)`. Uma coluna: `sxx`.",
              "regr_sxx(",
              "SELECT regr_sxx(y, x) AS sxx FROM (VALUES (1, 3), (2, 5), (3, 7), (4, 9)) t(x, y)"),
    Exercicio(353, "duckdb", "regr_syy em pares de valores",
              "Com os pares `(1, 3), (2, 5), (3, 7), (4, 9)` nas colunas `x` e `y`, calcule a soma dos quadrados "
              "dos desvios de `y` com `regr_syy(y, x)`. Uma coluna: `syy`.",
              "regr_syy(",
              "SELECT regr_syy(y, x) AS syy FROM (VALUES (1, 3), (2, 5), (3, 7), (4, 9)) t(x, y)"),
    Exercicio(354, "duckdb", "regr_sxy em pares de valores",
              "Com os pares `(1, 3), (2, 5), (3, 7), (4, 9)` nas colunas `x` e `y`, calcule a soma dos produtos "
              "dos desvios com `regr_sxy(y, x)`. Uma coluna: `sxy`.",
              "regr_sxy(",
              "SELECT regr_sxy(y, x) AS sxy FROM (VALUES (1, 3), (2, 5), (3, 7), (4, 9)) t(x, y)"),
    Exercicio(355, "duckdb", "covar_samp arredondada",
              "Com os pares `(1, 3), (2, 5), (3, 7), (4, 9)` nas colunas `x` e `y`, calcule a covariância "
              "amostral com `covar_samp(x, y)`, arredondada a 4 casas com `round`. Uma coluna: `covariancia`.",
              "covar_samp(",
              "SELECT round(covar_samp(x, y), 4) AS covariancia FROM (VALUES (1, 3), (2, 5), (3, 7), (4, 9)) t(x, y)"),
    Exercicio(356, "duckdb", "regr_avgx em pares de valores",
              "Com os pares `(1, 3), (2, 5), (3, 7), (4, 9)` nas colunas `x` e `y`, calcule a média de `x` com "
              "`regr_avgx(y, x)`. Uma coluna: `media_x`.",
              "regr_avgx(",
              "SELECT regr_avgx(y, x) AS media_x FROM (VALUES (1, 3), (2, 5), (3, 7), (4, 9)) t(x, y)"),
    Exercicio(357, "duckdb", "arg_max em pares de valores",
              "Com os pares `(1, 3), (2, 5), (3, 7), (4, 9)` nas colunas `x` e `y`, pegue o `x` da linha em que "
              "`y` é maior, com `arg_max(x, y)`. Uma coluna: `x_do_maior_y`.",
              "arg_max(",
              "SELECT arg_max(x, y) AS x_do_maior_y FROM (VALUES (1, 3), (2, 5), (3, 7), (4, 9)) t(x, y)"),
    Exercicio(358, "duckdb", "string_agg com ORDER BY decrescente",
              "Junte as letras `a`, `c` e `b` (coluna `x`) com `-` usando `string_agg(x, '-' ORDER BY x DESC)`. "
              "Uma coluna: `letras`.",
              "string_agg(",
              "SELECT string_agg(x, '-' ORDER BY x DESC) AS letras FROM (VALUES ('a'), ('c'), ('b')) t(x)"),
    Exercicio(359, "duckdb", "product de uma coluna",
              "Multiplique os valores 2, 3 e 4 (coluna `x`) com `product(x)`. Uma coluna: `produto`.",
              "product(",
              "SELECT product(x) AS produto FROM (VALUES (2), (3), (4)) t(x)"),
    Exercicio(360, "duckdb", "mad (desvio absoluto mediano)",
              "Calcule o desvio absoluto mediano de 1, 2, 3, 4 e 10 (coluna `x`) com `mad(x)`. "
              "Uma coluna: `desvio`.",
              "mad(",
              "SELECT mad(x) AS desvio FROM (VALUES (1), (2), (3), (4), (10)) t(x)"),
    Exercicio(361, "duckdb", "bool_and em valores soltos",
              "Com os valores `true`, `true` e `false` (coluna `b`), diga se todos são verdadeiros com "
              "`bool_and(b)`. Uma coluna: `todos`.",
              "bool_and(",
              "SELECT bool_and(b) AS todos FROM (VALUES (true), (true), (false)) t(b)"),
    Exercicio(362, "duckdb", "bool_or com filtro de comparação",
              "Com os valores 2, 4, 4, 4, 5, 5, 7 e 9 (coluna `x`), diga se algum é maior que 8 com "
              "`bool_or(x > 8)`. Uma coluna: `algum`.",
              "bool_or(",
              "SELECT bool_or(x > 8) AS algum FROM (VALUES (2), (4), (4), (4), (5), (5), (7), (9)) t(x)"),
    Exercicio(363, "duckdb", "kurtosis arredondada",
              "Com os valores 2, 4, 4, 4, 5, 5, 7 e 9 (coluna `x`), calcule a curtose com `kurtosis(x)`, "
              "arredondada a 4 casas com `round`. Uma coluna: `curtose`.",
              "kurtosis(",
              "SELECT round(kurtosis(x), 4) AS curtose FROM (VALUES (2), (4), (4), (4), (5), (5), (7), (9)) t(x)"),
    Exercicio(364, "duckdb", "skewness arredondada",
              "Com os valores 2, 4, 4, 4, 5, 5, 7 e 9 (coluna `x`), calcule a assimetria com `skewness(x)`, "
              "arredondada a 4 casas com `round`. Uma coluna: `assimetria`.",
              "skewness(",
              "SELECT round(skewness(x), 4) AS assimetria FROM (VALUES (2), (4), (4), (4), (5), (5), (7), (9)) t(x)"),
    Exercicio(365, "duckdb", "entropy arredondada",
              "Com os valores 2, 4, 4, 4, 5, 5, 7 e 9 (coluna `x`), calcule a entropia com `entropy(x)`, "
              "arredondada a 4 casas com `round`. Uma coluna: `entropia`.",
              "entropy(",
              "SELECT round(entropy(x), 4) AS entropia FROM (VALUES (2), (4), (4), (4), (5), (5), (7), (9)) t(x)"),
    Exercicio(366, "duckdb", "histogram: contagens do mapa",
              "Com os valores 2, 4, 4, 4, 5, 5, 7 e 9 (coluna `x`), monte o mapa com `histogram(x)` e devolva "
              "a lista das contagens com `map_values`. Uma coluna: `contagens`.",
              "map_values(",
              "SELECT map_values(histogram(x)) AS contagens FROM (VALUES (2), (4), (4), (4), (5), (5), (7), (9)) t(x)"),
    Exercicio(367, "duckdb", "list_aggregate com string_agg",
              "Junte a lista `['b', 'a', 'c']` com `-` usando `list_aggregate(lista, 'string_agg', '-')`. "
              "Uma coluna: `junto`.",
              "list_aggregate(",
              "SELECT list_aggregate(['b', 'a', 'c'], 'string_agg', '-') AS junto"),
    Exercicio(368, "duckdb", "kurtosis_pop arredondada",
              "Com os valores 2, 4, 4, 4, 5, 5, 7 e 9 (coluna `x`), calcule a curtose populacional com "
              "`kurtosis_pop(x)`, arredondada a 4 casas com `round`. Uma coluna: `curtose`.",
              "kurtosis_pop(",
              "SELECT round(kurtosis_pop(x), 4) AS curtose FROM (VALUES (2), (4), (4), (4), (5), (5), (7), (9)) t(x)"),
    Exercicio(369, "duckdb", "count_if com condição",
              "Com os valores 2, 4, 4, 4, 5, 5, 7 e 9 (coluna `x`), conte os maiores que 4 com `count_if(x > 4)`. "
              "Uma coluna: `maiores`.",
              "count_if(",
              "SELECT count_if(x > 4) AS maiores FROM (VALUES (2), (4), (4), (4), (5), (5), (7), (9)) t(x)"),
    Exercicio(370, "duckdb", "list_aggregate com skewness",
              "Calcule a assimetria da lista `[2, 4, 4, 4, 5, 5, 7, 9]` com `list_aggregate(lista, 'skewness')`, "
              "arredondada a 4 casas com `round`. Uma coluna: `assimetria`.",
              "list_aggregate(",
              "SELECT round(list_aggregate([2, 4, 4, 4, 5, 5, 7, 9], 'skewness'), 4) AS assimetria"),
    Exercicio(371, "duckdb", "mode: o valor mais frequente",
              "Com os valores 2, 4, 4, 4, 5, 5, 7 e 9 (coluna `x`), ache o valor que mais aparece com `mode(x)`. "
              "Uma coluna: `moda`.",
              "mode(",
              "SELECT mode(x) AS moda FROM (VALUES (2), (4), (4), (4), (5), (5), (7), (9)) t(x)"),
    Exercicio(372, "duckdb", "median de valores soltos",
              "Com os valores 2, 4, 4, 4, 5, 5, 7 e 9 (coluna `x`), calcule a mediana com `median(x)`. "
              "Uma coluna: `mediana`.",
              "median(",
              "SELECT median(x) AS mediana FROM (VALUES (2), (4), (4), (4), (5), (5), (7), (9)) t(x)"),
    Exercicio(373, "duckdb", "first com ORDER BY dentro",
              "Com os valores 9, 4, 2 e 7 (coluna `x`), pegue o primeiro em ordem crescente com "
              "`first(x ORDER BY x)`. Uma coluna: `primeiro`.",
              "first(",
              "SELECT first(x ORDER BY x) AS primeiro FROM (VALUES (9), (4), (2), (7)) t(x)"),
    Exercicio(374, "duckdb", "last com ORDER BY dentro",
              "Com os valores 9, 4, 2 e 7 (coluna `x`), pegue o último em ordem crescente com "
              "`last(x ORDER BY x)`. Uma coluna: `ultimo`.",
              "last(",
              "SELECT last(x ORDER BY x) AS ultimo FROM (VALUES (9), (4), (2), (7)) t(x)"),
    Exercicio(375, "duckdb", "fsum: soma com precisão",
              "Com os valores 2, 4, 4, 4, 5, 5, 7 e 9 (coluna `x`), some com `fsum(x)`, a soma de ponto flutuante "
              "que corrige o erro de arredondamento. Uma coluna: `soma`.",
              "fsum(",
              "SELECT fsum(x) AS soma FROM (VALUES (2), (4), (4), (4), (5), (5), (7), (9)) t(x)"),
    Exercicio(376, "duckdb", "favg: média com precisão",
              "Com os valores 2, 4, 4, 4, 5, 5, 7 e 9 (coluna `x`), calcule a média com `favg(x)`. "
              "Uma coluna: `media`.",
              "favg(",
              "SELECT favg(x) AS media FROM (VALUES (2), (4), (4), (4), (5), (5), (7), (9)) t(x)"),
    Exercicio(377, "duckdb", "bit_xor agregado",
              "Com os valores 2, 4, 4, 4, 5, 5, 7 e 9 (coluna `x`), aplique o XOR bit a bit em todos com "
              "`bit_xor(x)`. Uma coluna: `xor_tudo`.",
              "bit_xor(",
              "SELECT bit_xor(x) AS xor_tudo FROM (VALUES (2), (4), (4), (4), (5), (5), (7), (9)) t(x)"),
    Exercicio(378, "duckdb", "list_sort de uma lista",
              "Ordene a lista `[3, 1, 2]` em ordem crescente com `list_sort`. Uma coluna: `ordenada`.",
              "list_sort(",
              "SELECT list_sort([3, 1, 2]) AS ordenada"),
    Exercicio(379, "duckdb", "list_reverse_sort de uma lista",
              "Ordene a lista `[3, 1, 2]` em ordem decrescente com `list_reverse_sort`. Uma coluna: `ordenada`.",
              "list_reverse_sort(",
              "SELECT list_reverse_sort([3, 1, 2]) AS ordenada"),
    Exercicio(380, "duckdb", "list_aggregate com median",
              "Calcule a mediana da lista `[3, 1, 2]` com `list_aggregate(lista, 'median')`. "
              "Uma coluna: `mediana`.",
              "list_aggregate(",
              "SELECT list_aggregate([3, 1, 2], 'median') AS mediana"),
    Exercicio(381, "duckdb", "list_aggregate com bit_and",
              "Aplique o AND bit a bit na lista `[12, 10, 6]` com `list_aggregate(lista, 'bit_and')`. "
              "Uma coluna: `e_bits`.",
              "list_aggregate(",
              "SELECT list_aggregate([12, 10, 6], 'bit_and') AS e_bits"),
    Exercicio(382, "duckdb", "list_aggregate com bit_or",
              "Aplique o OR bit a bit na lista `[1, 2, 4]` com `list_aggregate(lista, 'bit_or')`. "
              "Uma coluna: `ou_bits`.",
              "list_aggregate(",
              "SELECT list_aggregate([1, 2, 4], 'bit_or') AS ou_bits"),
    Exercicio(383, "duckdb", "list_aggregate com min",
              "Ache o menor valor da lista `[5, 3, 9]` com `list_aggregate(lista, 'min')`. "
              "Uma coluna: `menor`.",
              "list_aggregate(",
              "SELECT list_aggregate([5, 3, 9], 'min') AS menor"),
    Exercicio(384, "duckdb", "list_aggregate com max",
              "Ache o maior valor da lista `[5, 3, 9]` com `list_aggregate(lista, 'max')`. "
              "Uma coluna: `maior`.",
              "list_aggregate(",
              "SELECT list_aggregate([5, 3, 9], 'max') AS maior"),
    Exercicio(385, "duckdb", "list_distinct tira repetidos",
              "Remova os repetidos da lista `[1, 2, 2, 3, 3, 3]` com `list_distinct`. "
              "Uma coluna: `unicos`.",
              "list_distinct(",
              "SELECT list_distinct([1, 2, 2, 3, 3, 3]) AS unicos"),
    Exercicio(386, "duckdb", "list_unique conta os distintos",
              "Conte quantos valores diferentes há na lista `[1, 2, 2, 3, 3, 3]` com `list_unique`. "
              "Uma coluna: `quantos`.",
              "list_unique(",
              "SELECT list_unique([1, 2, 2, 3, 3, 3]) AS quantos"),
    Exercicio(387, "duckdb", "list_position acha o índice",
              "Ache a posição (começa em 1) do valor 20 na lista `[10, 20, 30]` com `list_position`. "
              "Uma coluna: `posicao`.",
              "list_position(",
              "SELECT list_position([10, 20, 30], 20) AS posicao"),
    Exercicio(388, "duckdb", "list_has_all: tem todos?",
              "Verifique se a lista `[1, 2, 3, 4]` contém todos os valores de `[2, 3]` com `list_has_all`. "
              "Uma coluna: `tem_todos`.",
              "list_has_all(",
              "SELECT list_has_all([1, 2, 3, 4], [2, 3]) AS tem_todos"),
    Exercicio(389, "duckdb", "list_has_any: tem algum?",
              "Verifique se a lista `[1, 2, 3]` contém ao menos um dos valores de `[7, 3]` com `list_has_any`. "
              "Uma coluna: `tem_algum`.",
              "list_has_any(",
              "SELECT list_has_any([1, 2, 3], [7, 3]) AS tem_algum"),
    Exercicio(390, "duckdb", "list_zip junta duas listas",
              "Junte as listas `[1, 2, 3]` e `['a', 'b', 'c']` par a par com `list_zip`. "
              "Uma coluna: `pares`.",
              "list_zip(",
              "SELECT list_zip([1, 2, 3], ['a', 'b', 'c']) AS pares"),
    Exercicio(391, "duckdb", "list_cosine_similarity de vetores iguais",
              "Calcule a similaridade de cosseno entre `[1, 0]` e `[1, 0]` com `list_cosine_similarity`. "
              "Uma coluna: `similar`.",
              "list_cosine_similarity(",
              "SELECT list_cosine_similarity([1, 0], [1, 0]) AS similar"),
    Exercicio(392, "duckdb", "list_cosine_similarity de vetores perpendiculares",
              "Calcule a similaridade de cosseno entre `[1, 0]` e `[0, 1]` com `list_cosine_similarity`. "
              "Uma coluna: `similar`.",
              "list_cosine_similarity(",
              "SELECT list_cosine_similarity([1, 0], [0, 1]) AS similar"),
    Exercicio(393, "duckdb", "list_inner_product: produto escalar",
              "Calcule o produto escalar de `[1, 2, 3]` e `[4, 5, 6]` com `list_inner_product`. "
              "Uma coluna: `escalar`.",
              "list_inner_product(",
              "SELECT list_inner_product([1, 2, 3], [4, 5, 6]) AS escalar"),
    Exercicio(394, "duckdb", "list_resize aumenta a lista",
              "Aumente a lista `[1, 2, 3]` para 5 posições com `list_resize` (as novas ficam NULL). "
              "Uma coluna: `maior`.",
              "list_resize(",
              "SELECT list_resize([1, 2, 3], 5) AS maior"),
    Exercicio(395, "duckdb", "list_resize corta a lista",
              "Corte a lista `[1, 2, 3]` para 2 posições com `list_resize`. "
              "Uma coluna: `menor`.",
              "list_resize(",
              "SELECT list_resize([1, 2, 3], 2) AS menor"),
    Exercicio(396, "duckdb", "list_transform aplica uma função",
              "Dobre cada valor da lista `[1, 2, 3]` com `list_transform` e a função `x -> x * 2`. "
              "Uma coluna: `dobro`.",
              "list_transform(",
              "SELECT list_transform([1, 2, 3], x -> x * 2) AS dobro"),
    Exercicio(397, "duckdb", "list_filter mantém só os pares",
              "Mantenha só os números pares da lista `[1, 2, 3, 4]` com `list_filter` e `x -> x % 2 = 0`. "
              "Uma coluna: `pares`.",
              "list_filter(",
              "SELECT list_filter([1, 2, 3, 4], x -> x % 2 = 0) AS pares"),
    Exercicio(398, "duckdb", "list_reduce soma a lista",
              "Some os valores da lista `[1, 2, 3, 4]` com `list_reduce` e `(a, b) -> a + b`. "
              "Uma coluna: `soma`.",
              "list_reduce(",
              "SELECT list_reduce([1, 2, 3, 4], (a, b) -> a + b) AS soma"),
    Exercicio(399, "duckdb", "array_to_string junta com separador",
              "Junte `['a', 'b', 'c']` em um texto separado por `-` com `array_to_string`. "
              "Uma coluna: `texto`.",
              "array_to_string(",
              "SELECT array_to_string(['a', 'b', 'c'], '-') AS texto"),
    Exercicio(400, "duckdb", "flatten achata listas de listas",
              "Achate `[[1, 2], [3, 4]]` em uma lista só com `flatten`. "
              "Uma coluna: `plana`.",
              "flatten(",
              "SELECT flatten([[1, 2], [3, 4]]) AS plana"),
    Exercicio(401, "duckdb", "list_append coloca no fim",
              "Acrescente o 3 ao fim da lista `[1, 2]` com `list_append`. "
              "Uma coluna: `lista`.",
              "list_append(",
              "SELECT list_append([1, 2], 3) AS lista"),
    Exercicio(402, "duckdb", "list_prepend coloca no começo",
              "Coloque o 0 no começo da lista `[1, 2]` com `list_prepend` (o valor vem primeiro). "
              "Uma coluna: `lista`.",
              "list_prepend(",
              "SELECT list_prepend(0, [1, 2]) AS lista"),
    Exercicio(403, "duckdb", "list_concat junta duas listas",
              "Junte `[1, 2]` e `[3, 4]` em uma lista só com `list_concat`. "
              "Uma coluna: `junta`.",
              "list_concat(",
              "SELECT list_concat([1, 2], [3, 4]) AS junta"),
    Exercicio(404, "duckdb", "list_slice pega um trecho",
              "Pegue da posição 2 à 4 da lista `[10, 20, 30, 40, 50]` com `list_slice` (posições começam em 1). "
              "Uma coluna: `trecho`.",
              "list_slice(",
              "SELECT list_slice([10, 20, 30, 40, 50], 2, 4) AS trecho"),
    Exercicio(405, "duckdb", "list_contains acha o valor",
              "Confira se a lista `[1, 2, 3]` contém o 2 com `list_contains`. "
              "Uma coluna: `tem`.",
              "list_contains(",
              "SELECT list_contains([1, 2, 3], 2) AS tem"),
    Exercicio(406, "duckdb", "list_contains sem o valor",
              "Confira se a lista `[1, 2, 3]` contém o 9 com `list_contains`. "
              "Uma coluna: `tem`.",
              "list_contains(",
              "SELECT list_contains([1, 2, 3], 9) AS tem"),
    Exercicio(407, "duckdb", "list_where filtra por máscara",
              "Filtre `[10, 20, 30]` com a máscara `[true, false, true]` usando `list_where`. "
              "Uma coluna: `filtrada`.",
              "list_where(",
              "SELECT list_where([10, 20, 30], [true, false, true]) AS filtrada"),
    Exercicio(408, "duckdb", "list_select escolhe por posição",
              "Escolha as posições 1 e 3 de `[10, 20, 30]` com `list_select`. "
              "Uma coluna: `escolhidos`.",
              "list_select(",
              "SELECT list_select([10, 20, 30], [1, 3]) AS escolhidos"),
    Exercicio(409, "duckdb", "array_length conta os elementos",
              "Conte os elementos de `[1, 2, 3, 4]` com `array_length`. "
              "Uma coluna: `tamanho`.",
              "array_length(",
              "SELECT array_length([1, 2, 3, 4]) AS tamanho"),
    Exercicio(410, "duckdb", "unnest vira linhas",
              "Transforme a lista `[1, 2, 3]` em três linhas com `unnest`. "
              "Uma coluna: `n`.",
              "unnest(",
              "SELECT unnest([1, 2, 3]) AS n"),
    Exercicio(411, "duckdb", "list_position acha o índice",
              "Ache a posição do 7 na lista `[5, 6, 7]` com `list_position` (começa em 1). Uma coluna: `posicao`.",
              "list_position(",
              "SELECT list_position([5, 6, 7], 7) AS posicao"),
    Exercicio(412, "duckdb", "list_distinct tira repetidos",
              "Tire os repetidos de `[1, 1, 2, 3, 3]` com `list_distinct`. Uma coluna: `unicos`.",
              "list_distinct(",
              "SELECT list_distinct([1, 1, 2, 3, 3]) AS unicos"),
    Exercicio(413, "duckdb", "list_unique conta valores diferentes",
              "Conte quantos valores diferentes há em `[1, 1, 2, 3, 3]` com `list_unique`. Uma coluna: `diferentes`.",
              "list_unique(",
              "SELECT list_unique([1, 1, 2, 3, 3]) AS diferentes"),
    Exercicio(414, "duckdb", "list_has_any acha algum",
              "Confira se `[1, 2, 3]` tem algum elemento de `[3, 9]` com `list_has_any`. Uma coluna: `algum`.",
              "list_has_any(",
              "SELECT list_has_any([1, 2, 3], [3, 9]) AS algum"),
    Exercicio(415, "duckdb", "list_has_all exige todos",
              "Confira se `[1, 2, 3]` tem todos os elementos de `[1, 3]` com `list_has_all`. Uma coluna: `todos`.",
              "list_has_all(",
              "SELECT list_has_all([1, 2, 3], [1, 3]) AS todos"),
    Exercicio(416, "duckdb", "list_has_all com elemento faltando",
              "Confira se `[1, 2, 3]` tem todos os elementos de `[1, 9]` com `list_has_all`. Uma coluna: `todos`.",
              "list_has_all(",
              "SELECT list_has_all([1, 2, 3], [1, 9]) AS todos"),
    Exercicio(417, "duckdb", "list_sort ordena a lista",
              "Ordene `[3, 1, 2]` do menor para o maior com `list_sort`. Uma coluna: `ordenada`.",
              "list_sort(",
              "SELECT list_sort([3, 1, 2]) AS ordenada"),
    Exercicio(418, "duckdb", "list_reverse_sort ordena ao contrário",
              "Ordene `[3, 1, 2]` do maior para o menor com `list_reverse_sort`. Uma coluna: `ordenada`.",
              "list_reverse_sort(",
              "SELECT list_reverse_sort([3, 1, 2]) AS ordenada"),
    Exercicio(419, "duckdb", "generate_series inclui o fim",
              "Gere os números de 1 a 4 (o 4 entra) com `generate_series`. Uma coluna: `n`.",
              "generate_series(",
              "SELECT * FROM generate_series(1, 4) AS t(n)"),
    Exercicio(420, "duckdb", "range não inclui o fim",
              "Gere os números de 1 a 3 (o 4 fica de fora) com `range(1, 4)`. Uma coluna: `n`.",
              "range(",
              "SELECT * FROM range(1, 4) AS t(n)"),
    Exercicio(421, "duckdb", "list_zip junta listas par a par",
              "Junte `[1, 2]` e `['a', 'b']` par a par com `list_zip`. Uma coluna: `pares`.",
              "list_zip(",
              "SELECT list_zip([1, 2], ['a', 'b']) AS pares"),
    Exercicio(422, "duckdb", "list_aggregate soma pelo nome",
              "Some `[1, 2, 3]` com `list_aggregate`, passando `'sum'` como nome da função. Uma coluna: `total`.",
              "list_aggregate(",
              "SELECT list_aggregate([1, 2, 3], 'sum') AS total"),
    Exercicio(423, "duckdb", "list_transform aplica uma lambda",
              "Dobre cada valor de `[1, 2, 3]` com `list_transform` e uma lambda (`x -> x * 2`). Uma coluna: `dobro`.",
              "list_transform(",
              "SELECT list_transform([1, 2, 3], x -> x * 2) AS dobro"),
    Exercicio(424, "duckdb", "list_filter guarda só o que passa",
              "Fique só com os valores maiores que 2 de `[1, 2, 3, 4]` com `list_filter` e uma lambda. Uma coluna: `grandes`.",
              "list_filter(",
              "SELECT list_filter([1, 2, 3, 4], x -> x > 2) AS grandes"),
    Exercicio(425, "duckdb", "list_reduce junta tudo em um valor",
              "Some `[1, 2, 3]` com `list_reduce` e uma lambda de dois parâmetros (`(a, b) -> a + b`). Uma coluna: `total`.",
              "list_reduce(",
              "SELECT list_reduce([1, 2, 3], (a, b) -> a + b) AS total"),
    Exercicio(426, "duckdb", "flatten achata uma lista de listas",
              "Achate `[[1, 2], [3]]` em uma lista só com `flatten`. Uma coluna: `plana`.",
              "flatten(",
              "SELECT flatten([[1, 2], [3]]) AS plana"),
    Exercicio(427, "duckdb", "array_to_string une com separador",
              "Junte `['a', 'b', 'c']` em um texto separado por `-` com `array_to_string`. Uma coluna: `texto`.",
              "array_to_string(",
              "SELECT array_to_string(['a', 'b', 'c'], '-') AS texto"),
    Exercicio(428, "duckdb", "string_split quebra o texto em lista",
              "Quebre `'a,b,c'` pela vírgula com `string_split`. Uma coluna: `partes`.",
              "string_split(",
              "SELECT string_split('a,b,c', ',') AS partes"),
    Exercicio(429, "duckdb", "list_sum soma a lista",
              "Some `[1, 2, 3]` com `list_sum`. Uma coluna: `total`.",
              "list_sum(",
              "SELECT list_sum([1, 2, 3]) AS total"),
    Exercicio(430, "duckdb", "list_min acha o menor",
              "Ache o menor valor de `[4, 2, 9]` com `list_min`. Uma coluna: `menor`.",
              "list_min(",
              "SELECT list_min([4, 2, 9]) AS menor"),
    Exercicio(431, "duckdb", "list_max acha o maior",
              "Ache o maior valor de `[4, 2, 9]` com `list_max`. Uma coluna: `maior`.",
              "list_max(",
              "SELECT list_max([4, 2, 9]) AS maior"),
    Exercicio(432, "duckdb", "list_avg tira a média",
              "Tire a média de `[2, 4, 6]` com `list_avg`. Uma coluna: `media`.",
              "list_avg(",
              "SELECT list_avg([2, 4, 6]) AS media"),
    Exercicio(433, "duckdb", "list_any_value pula o NULL",
              "Pegue o primeiro valor não nulo de `[NULL, 5, 7]` com `list_any_value`. Uma coluna: `valor`.",
              "list_any_value(",
              "SELECT list_any_value([NULL, 5, 7]) AS valor"),
    Exercicio(434, "duckdb", "list_first pega o primeiro",
              "Pegue o primeiro item de `[3, 4, 5]` com `list_first`. Uma coluna: `primeiro`.",
              "list_first(",
              "SELECT list_first([3, 4, 5]) AS primeiro"),
    Exercicio(435, "duckdb", "list_last pega o último",
              "Pegue o último item de `[3, 4, 5]` com `list_last`. Uma coluna: `ultimo`.",
              "list_last(",
              "SELECT list_last([3, 4, 5]) AS ultimo"),
    Exercicio(436, "duckdb", "list_element escolhe pela posição",
              "Pegue o segundo item de `[10, 20, 30]` com `list_element` (a posição começa em 1). Uma coluna: `item`.",
              "list_element(",
              "SELECT list_element([10, 20, 30], 2) AS item"),
    Exercicio(437, "duckdb", "list_extract é o mesmo que list_element",
              "Pegue o terceiro item de `[10, 20, 30]` com `list_extract`. Uma coluna: `item`.",
              "list_extract(",
              "SELECT list_extract([10, 20, 30], 3) AS item"),
    Exercicio(438, "duckdb", "array_slice recorta um pedaço",
              "Recorte do 2º ao 4º item de `[1, 2, 3, 4, 5]` com `array_slice`. Uma coluna: `pedaco`.",
              "array_slice(",
              "SELECT array_slice([1, 2, 3, 4, 5], 2, 4) AS pedaco"),
    Exercicio(439, "duckdb", "string_agg com ORDER BY",
              "Junte as letras `a`, `c` e `b` (use `VALUES`) em ordem decrescente, separadas por vírgula, com `string_agg(... ORDER BY ...)`. Uma coluna: `letras`.",
              "string_agg(",
              "SELECT string_agg(x, ',' ORDER BY x DESC) AS letras FROM (VALUES ('a'), ('c'), ('b')) t(x)"),
    Exercicio(440, "duckdb", "struct_pack monta um registro",
              "Monte um registro com `nome` 'Ana' e `idade` 30 usando `struct_pack`. Uma coluna: `pessoa`.",
              "struct_pack(",
              "SELECT struct_pack(nome := 'Ana', idade := 30) AS pessoa"),
    Exercicio(441, "duckdb", "list_median tira a mediana",
              "Tire a mediana de `[1, 5, 3]` com `list_median`. Uma coluna: `mediana`.",
              "list_median(",
              "SELECT list_median([1, 5, 3]) AS mediana"),
    Exercicio(442, "duckdb", "list_mode acha o mais comum",
              "Ache o valor que mais aparece em `[1, 1, 2]` com `list_mode`. Uma coluna: `moda`.",
              "list_mode(",
              "SELECT list_mode([1, 1, 2]) AS moda"),
    Exercicio(443, "duckdb", "list_count ignora o NULL",
              "Conte os itens não nulos de `[1, NULL, 2]` com `list_count`. Uma coluna: `total`.",
              "list_count(",
              "SELECT list_count([1, NULL, 2]) AS total"),
    Exercicio(444, "duckdb", "list_product multiplica tudo",
              "Multiplique todos os itens de `[2, 3, 4]` com `list_product`. Uma coluna: `produto`.",
              "list_product(",
              "SELECT list_product([2, 3, 4]) AS produto"),
    Exercicio(445, "duckdb", "list_string_agg junta com vírgula",
              "Junte os textos de `['a', 'b']` com `list_string_agg`. Uma coluna: `texto`.",
              "list_string_agg(",
              "SELECT list_string_agg(['a', 'b']) AS texto"),
    Exercicio(446, "duckdb", "list_dot_product multiplica e soma",
              "Calcule o produto escalar de `[1, 2]` e `[3, 4]` com `list_dot_product`. Uma coluna: `escalar`.",
              "list_dot_product(",
              "SELECT list_dot_product([1, 2], [3, 4]) AS escalar"),
    Exercicio(447, "duckdb", "list_stddev_samp mede o desvio",
              "Calcule o desvio padrão amostral de `[1, 2, 3]` com `list_stddev_samp`. Uma coluna: `desvio`.",
              "list_stddev_samp(",
              "SELECT list_stddev_samp([1, 2, 3]) AS desvio"),
    Exercicio(448, "duckdb", "list_var_samp mede a variância",
              "Calcule a variância amostral de `[1, 2, 3]` com `list_var_samp`. Uma coluna: `variancia`.",
              "list_var_samp(",
              "SELECT list_var_samp([1, 2, 3]) AS variancia"),
    Exercicio(449, "duckdb", "list_approx_count_distinct conta os diferentes",
              "Conte os valores diferentes de `[1, 1, 2]` com `list_approx_count_distinct`. Uma coluna: `diferentes`.",
              "list_approx_count_distinct(",
              "SELECT list_approx_count_distinct([1, 1, 2]) AS diferentes"),
    Exercicio(450, "duckdb", "list_bit_xor combina os bits",
              "Aplique `list_bit_xor` em `[1, 3]`. Uma coluna: `xor`.",
              "list_bit_xor(",
              "SELECT list_bit_xor([1, 3]) AS xor"),
    Exercicio(451, "duckdb", "list_entropy mede a entropia",
              "Meça a entropia de `[1, 1, 2]` com `list_entropy`. Uma coluna: `entropia`.",
              "list_entropy(",
              "SELECT list_entropy([1, 1, 2]) AS entropia"),
    Exercicio(452, "duckdb", "list_skewness mede a assimetria",
              "Meça a assimetria de `[1, 2, 9]` com `list_skewness`. Uma coluna: `assimetria`.",
              "list_skewness(",
              "SELECT list_skewness([1, 2, 9]) AS assimetria"),
    Exercicio(453, "duckdb", "list_sem calcula o erro padrão da média",
              "Calcule o erro padrão da média de `[1, 2, 3]` com `list_sem`. Uma coluna: `erro`.",
              "list_sem(",
              "SELECT list_sem([1, 2, 3]) AS erro"),
    Exercicio(454, "duckdb", "array_cosine_distance mede a distância do cosseno",
              "Calcule a distância do cosseno entre `[1, 0]` e `[0, 1]` (como `FLOAT[2]`) com `array_cosine_distance`. Uma coluna: `distancia`.",
              "array_cosine_distance(",
              "SELECT array_cosine_distance([1, 0]::FLOAT[2], [0, 1]::FLOAT[2]) AS distancia"),
    Exercicio(455, "duckdb", "list_kurtosis mede a curtose",
              "Meça a curtose de `[1, 2, 3, 10]` com `list_kurtosis`. Uma coluna: `curtose`.",
              "list_kurtosis(",
              "SELECT list_kurtosis([1, 2, 3, 10]) AS curtose"),
    Exercicio(456, "duckdb", "list_kurtosis_pop mede a curtose populacional",
              "Meça a curtose populacional de `[1, 2, 3, 10]` com `list_kurtosis_pop`. Uma coluna: `curtose`.",
              "list_kurtosis_pop(",
              "SELECT list_kurtosis_pop([1, 2, 3, 10]) AS curtose"),
    Exercicio(457, "duckdb", "list_mad tira o desvio absoluto mediano",
              "Calcule o desvio absoluto mediano de `[1, 2, 9]` com `list_mad`. Uma coluna: `mad`.",
              "list_mad(",
              "SELECT list_mad([1, 2, 9]) AS mad"),
    Exercicio(458, "duckdb", "list_bit_and combina os bits com E",
              "Aplique `list_bit_and` em `[3, 1]`. Uma coluna: `e_bits`.",
              "list_bit_and(",
              "SELECT list_bit_and([3, 1]) AS e_bits"),
    Exercicio(459, "duckdb", "list_bit_or combina os bits com OU",
              "Aplique `list_bit_or` em `[1, 2]`. Uma coluna: `ou_bits`.",
              "list_bit_or(",
              "SELECT list_bit_or([1, 2]) AS ou_bits"),
    Exercicio(460, "duckdb", "list_stddev_pop tira o desvio padrão populacional",
              "Calcule o desvio padrão populacional de `[1, 2, 3]` com `list_stddev_pop`. Uma coluna: `desvio`.",
              "list_stddev_pop(",
              "SELECT list_stddev_pop([1, 2, 3]) AS desvio"),
    Exercicio(461, "duckdb", "list_var_pop calcula a variância populacional",
              "Calcule a variância populacional de `[1, 2, 3, 4]` com `list_var_pop`. Uma coluna: `variancia`.",
              "list_var_pop(",
              "SELECT list_var_pop([1, 2, 3, 4]) AS variancia"),
    Exercicio(462, "duckdb", "array_distance mede a distância euclidiana",
              "Calcule a distância entre `[0, 0]` e `[3, 4]` (como `FLOAT[2]`) com `array_distance`. Uma coluna: `distancia`.",
              "array_distance(",
              "SELECT array_distance([0, 0]::FLOAT[2], [3, 4]::FLOAT[2]) AS distancia"),
    Exercicio(463, "duckdb", "array_negative_inner_product inverte o sinal do produto interno",
              "Calcule o produto interno negativo de `[1, 2]` e `[3, 4]` (como `FLOAT[2]`) com `array_negative_inner_product`. Uma coluna: `produto`.",
              "array_negative_inner_product(",
              "SELECT array_negative_inner_product([1, 2]::FLOAT[2], [3, 4]::FLOAT[2]) AS produto"),
    Exercicio(464, "duckdb", "list_histogram conta cada valor da lista",
              "Conte quantas vezes cada valor aparece em `[1, 1, 2]` com `list_histogram`. Uma coluna: `contagem`.",
              "list_histogram(",
              "SELECT list_histogram([1, 1, 2]) AS contagem"),
    Exercicio(465, "duckdb", "map_contains diz se o mapa tem a chave",
              "Diga se o mapa `MAP {'a': 1}` tem a chave `'a'` com `map_contains`. Uma coluna: `tem`.",
              "map_contains(",
              "SELECT map_contains(MAP {'a': 1}, 'a') AS tem"),
    Exercicio(466, "duckdb", "list_aggr aplica um agregado pelo nome",
              "Some `[1, 2]` com `list_aggr`, passando `'sum'` como nome do agregado. Uma coluna: `total`.",
              "list_aggr(",
              "SELECT list_aggr([1, 2], 'sum') AS total"),
    Exercicio(467, "duckdb", "array_value monta um array de tamanho fixo",
              "Monte um array com os valores 1 e 2 usando `array_value`. Uma coluna: `arr`.",
              "array_value(",
              "SELECT array_value(1, 2) AS arr"),
    Exercicio(468, "duckdb", "array_cross_product calcula o produto vetorial",
              "Calcule o produto vetorial de `[1, 0, 0]` e `[0, 1, 0]` (como `FLOAT[3]`) com `array_cross_product`. Uma coluna: `vetorial`.",
              "array_cross_product(",
              "SELECT array_cross_product([1, 0, 0]::FLOAT[3], [0, 1, 0]::FLOAT[3]) AS vetorial"),
    Exercicio(469, "duckdb", "array_dot_product calcula o produto escalar",
              "Calcule o produto escalar de `[1, 2]` e `[3, 4]` (como `FLOAT[2]`) com `array_dot_product`. Uma coluna: `escalar`.",
              "array_dot_product(",
              "SELECT array_dot_product([1, 2]::FLOAT[2], [3, 4]::FLOAT[2]) AS escalar"),
    Exercicio(470, "duckdb", "array_cosine_similarity mede a similaridade do cosseno",
              "Calcule a similaridade do cosseno entre `[1, 0]` e `[1, 0]` (como `FLOAT[2]`) com `array_cosine_similarity`. Uma coluna: `similaridade`.",
              "array_cosine_similarity(",
              "SELECT array_cosine_similarity([1, 0]::FLOAT[2], [1, 0]::FLOAT[2]) AS similaridade"),
    Exercicio(471, "duckdb", "array_extract pega o elemento da posição",
              "Pegue o 2º elemento de `[4, 5, 6]` com `array_extract`. Uma coluna: `segundo`.",
              "array_extract(",
              "SELECT array_extract([4, 5, 6], 2) AS segundo"),
    Exercicio(472, "duckdb", "array_contains diz se a lista tem o valor",
              "Diga se `[1, 2, 3]` contém o valor 2 com `array_contains`. Uma coluna: `tem`.",
              "array_contains(",
              "SELECT array_contains([1, 2, 3], 2) AS tem"),
    Exercicio(473, "duckdb", "array_position acha a posição do valor",
              "Ache a posição do valor 5 em `[4, 5, 6]` com `array_position`. Uma coluna: `posicao`.",
              "array_position(",
              "SELECT array_position([4, 5, 6], 5) AS posicao"),
    Exercicio(474, "duckdb", "array_has_all exige todos os valores",
              "Diga se `[1, 2, 3]` tem todos os valores de `[1, 2]` com `array_has_all`. Uma coluna: `tem_todos`.",
              "array_has_all(",
              "SELECT array_has_all([1, 2, 3], [1, 2]) AS tem_todos"),
    Exercicio(475, "duckdb", "array_indexof é outro nome de array_position",
              "Ache a posição do valor 6 em `[4, 5, 6]` com `array_indexof`. Uma coluna: `posicao`.",
              "array_indexof(",
              "SELECT array_indexof([4, 5, 6], 6) AS posicao"),
    Exercicio(476, "duckdb", "array_reverse inverte a ordem",
              "Inverta a ordem de `[1, 2, 3]` com `array_reverse`. Uma coluna: `invertida`.",
              "array_reverse(",
              "SELECT array_reverse([1, 2, 3]) AS invertida"),
    Exercicio(477, "duckdb", "array_pop_back tira o último elemento",
              "Tire o último elemento de `[1, 2, 3]` com `array_pop_back`. Uma coluna: `sem_ultimo`.",
              "array_pop_back(",
              "SELECT array_pop_back([1, 2, 3]) AS sem_ultimo"),
    Exercicio(478, "duckdb", "array_pop_front tira o primeiro elemento",
              "Tire o primeiro elemento de `[1, 2, 3]` com `array_pop_front`. Uma coluna: `sem_primeiro`.",
              "array_pop_front(",
              "SELECT array_pop_front([1, 2, 3]) AS sem_primeiro"),
    Exercicio(479, "duckdb", "array_concat junta duas listas",
              "Junte `[1]` e `[2]` com `array_concat`. Uma coluna: `junta`.",
              "array_concat(",
              "SELECT array_concat([1], [2]) AS junta"),
    Exercicio(480, "duckdb", "array_push_back põe um valor no fim",
              "Ponha o valor 2 no fim de `[1]` com `array_push_back`. Uma coluna: `com_fim`.",
              "array_push_back(",
              "SELECT array_push_back([1], 2) AS com_fim"),
    Exercicio(481, "duckdb", "array_sort ordena a lista",
              "Ordene `[3, 1, 2]` do menor para o maior com `array_sort`. Uma coluna: `ordenada`.",
              "array_sort(",
              "SELECT array_sort([3, 1, 2]) AS ordenada"),
    Exercicio(482, "duckdb", "array_reverse_sort ordena do maior para o menor",
              "Ordene `[3, 1, 2]` do maior para o menor com `array_reverse_sort`. Uma coluna: `ordenada`.",
              "array_reverse_sort(",
              "SELECT array_reverse_sort([3, 1, 2]) AS ordenada"),
    Exercicio(483, "duckdb", "array_unique conta os valores diferentes",
              "Conte os valores diferentes de `[1, 1, 2]` com `array_unique`. Uma coluna: `diferentes`.",
              "array_unique(",
              "SELECT array_unique([1, 1, 2]) AS diferentes"),
    Exercicio(484, "duckdb", "array_distinct tira os repetidos",
              "Tire os valores repetidos de `[1, 1, 2]` com `array_distinct`. Uma coluna: `sem_repetidos`.",
              "array_distinct(",
              "SELECT array_distinct([1, 1, 2]) AS sem_repetidos"),
    Exercicio(485, "duckdb", "array_resize muda o tamanho e completa",
              "Aumente `[1, 2]` para 4 elementos completando com 0, usando `array_resize`. Uma coluna: `maior`.",
              "array_resize(",
              "SELECT array_resize([1, 2], 4, 0) AS maior"),
    Exercicio(486, "duckdb", "array_cat é outro nome de array_concat",
              "Junte `[1]` e `[2]` com `array_cat`. Uma coluna: `junta`.",
              "array_cat(",
              "SELECT array_cat([1], [2]) AS junta"),
    Exercicio(487, "duckdb", "array_where filtra por uma lista de verdadeiro e falso",
              "Fique com os elementos de `[10, 20, 30]` marcados como verdadeiro em `[true, false, true]`, usando `array_where`. Uma coluna: `filtrada`.",
              "array_where(",
              "SELECT array_where([10, 20, 30], [true, false, true]) AS filtrada"),
    Exercicio(488, "duckdb", "array_select pega elementos pelas posições",
              "Pegue o 1º e o 3º elementos de `[10, 20, 30]` com `array_select`. Uma coluna: `escolhidos`.",
              "array_select(",
              "SELECT array_select([10, 20, 30], [1, 3]) AS escolhidos"),
    Exercicio(489, "duckdb", "array_has_any basta um valor em comum",
              "Diga se `[1, 2]` tem pelo menos um valor de `[2, 9]` com `array_has_any`. Uma coluna: `tem_algum`.",
              "array_has_any(",
              "SELECT array_has_any([1, 2], [2, 9]) AS tem_algum"),
    Exercicio(490, "duckdb", "array_push_front põe um valor no começo",
              "Ponha o valor 0 no começo de `[1]` com `array_push_front`. Uma coluna: `com_inicio`.",
              "array_push_front(",
              "SELECT array_push_front([1], 0) AS com_inicio"),
    Exercicio(491, "duckdb", "array_zip junta listas em pares",
              "Junte `[1, 2]` e `['a', 'b']` em pares com `array_zip`. Uma coluna: `pares`.",
              "array_zip(",
              "SELECT array_zip([1, 2], ['a', 'b']) AS pares"),
    Exercicio(492, "duckdb", "array_aggr aplica uma agregação pelo nome",
              "Some `[1, 2, 3]` com `array_aggr` usando o nome `'sum'`. Uma coluna: `soma`.",
              "array_aggr(",
              "SELECT array_aggr([1, 2, 3], 'sum') AS soma"),
    Exercicio(493, "duckdb", "array_transform muda cada elemento",
              "Some 1 a cada elemento de `[1, 2]` com `array_transform`. Uma coluna: `mais_um`.",
              "array_transform(",
              "SELECT array_transform([1, 2], x -> x + 1) AS mais_um"),
    Exercicio(494, "duckdb", "array_filter guarda só o que passa na condição",
              "Fique só com os elementos maiores que 1 em `[1, 2, 3]`, usando `array_filter`. Uma coluna: `maiores`.",
              "array_filter(",
              "SELECT array_filter([1, 2, 3], x -> x > 1) AS maiores"),
    Exercicio(495, "duckdb", "array_grade_up dá as posições da ordem crescente",
              "Dê as posições que ordenam `[30, 10, 20]` do menor para o maior com `array_grade_up`. Uma coluna: `posicoes`.",
              "array_grade_up(",
              "SELECT array_grade_up([30, 10, 20]) AS posicoes"),
    Exercicio(496, "duckdb", "list_negative_dot_product é o produto escalar negativo",
              "Calcule o produto escalar negativo de `[1, 2]` e `[3, 4]` com `list_negative_dot_product`. Uma coluna: `negativo`.",
              "list_negative_dot_product(",
              "SELECT list_negative_dot_product([1, 2], [3, 4]) AS negativo"),
    Exercicio(497, "duckdb", "list_pack monta uma lista com os valores",
              "Monte a lista `[1, 2, 3]` com `list_pack`. Uma coluna: `lista`.",
              "list_pack(",
              "SELECT list_pack(1, 2, 3) AS lista"),
    Exercicio(498, "duckdb", "array_aggregate pega o maior pelo nome",
              "Pegue o maior valor de `[1, 2]` com `array_aggregate` usando o nome `'max'`. Uma coluna: `maior`.",
              "array_aggregate(",
              "SELECT array_aggregate([1, 2], 'max') AS maior"),
    Exercicio(499, "duckdb", "array_apply é outro nome de array_transform",
              "Dobre cada elemento de `[1, 2]` com `array_apply`. Uma coluna: `dobro`.",
              "array_apply(",
              "SELECT array_apply([1, 2], x -> x * 2) AS dobro"),
    Exercicio(500, "duckdb", "array_reduce soma tudo em um valor",
              "Reduza `[1, 2, 3]` a uma soma com `array_reduce`. Uma coluna: `total`.",
              "array_reduce(",
              "SELECT array_reduce([1, 2, 3], (a, b) -> a + b) AS total"),
    Exercicio(501, "duckdb", "list_cat junta duas listas",
              "Junte `[1]` e `[2]` com `list_cat`. Uma coluna: `junta`.",
              "list_cat(",
              "SELECT list_cat([1], [2]) AS junta"),
    Exercicio(502, "duckdb", "array_prepend põe um valor no começo",
              "Ponha o `0` no começo de `[1]` com `array_prepend`. Uma coluna: `lista`.",
              "array_prepend(",
              "SELECT array_prepend(0, [1]) AS lista"),
    Exercicio(503, "duckdb", "array_append põe um valor no fim",
              "Ponha o `2` no fim de `[1]` com `array_append`. Uma coluna: `lista`.",
              "array_append(",
              "SELECT array_append([1], 2) AS lista"),
    Exercicio(504, "duckdb", "array_intersect fica com o que está nas duas listas",
              "Pegue os valores comuns de `[1, 2]` e `[2]` com `array_intersect`. Uma coluna: `comuns`.",
              "array_intersect(",
              "SELECT array_intersect([1, 2], [2]) AS comuns"),
    Exercicio(505, "duckdb", "list_negative_inner_product é o produto interno negativo",
              "Calcule o produto interno negativo de `[1, 2]` e `[3, 4]` com `list_negative_inner_product`. Uma coluna: `negativo`.",
              "list_negative_inner_product(",
              "SELECT list_negative_inner_product([1, 2], [3, 4]) AS negativo"),
    Exercicio(506, "duckdb", "list_grade_up dá as posições da ordem crescente",
              "Dê as posições que ordenam `[30, 10, 20]` do menor para o maior com `list_grade_up`. Uma coluna: `posicoes`.",
              "list_grade_up(",
              "SELECT list_grade_up([30, 10, 20]) AS posicoes"),
    Exercicio(507, "duckdb", "list_any_value pega o primeiro valor que não é nulo",
              "Pegue o primeiro valor não nulo de `[NULL, 5, 6]` com `list_any_value`. Uma coluna: `valor`.",
              "list_any_value(",
              "SELECT list_any_value([NULL, 5, 6]) AS valor"),
    Exercicio(508, "duckdb", "list_select escolhe elementos pela posição",
              "Escolha os elementos nas posições 1 e 3 de `[10, 20, 30]` com `list_select`. Uma coluna: `escolhidos`.",
              "list_select(",
              "SELECT list_select([10, 20, 30], [1, 3]) AS escolhidos"),
    Exercicio(509, "duckdb", "list_where guarda os elementos marcados com true",
              "Guarde os elementos de `[10, 20, 30]` marcados com `[true, false, true]` usando `list_where`. Uma coluna: `guardados`.",
              "list_where(",
              "SELECT list_where([10, 20, 30], [true, false, true]) AS guardados"),
    Exercicio(510, "duckdb", "map_extract devolve o valor de uma chave em lista",
              "Busque a chave `1` no mapa `map([1, 2], ['x', 'y'])` com `map_extract`. Uma coluna: `valor`.",
              "map_extract(",
              "SELECT map_extract(map([1, 2], ['x', 'y']), 1) AS valor"),
    Exercicio(511, "duckdb", "map_contains_entry confere chave e valor juntos",
              "Confira se o mapa `map([1], ['x'])` tem a chave `1` com o valor `'x'`, usando `map_contains_entry`. Uma coluna: `tem`.",
              "map_contains_entry(",
              "SELECT map_contains_entry(map([1], ['x']), 1, 'x') AS tem"),
    Exercicio(512, "duckdb", "map_contains_value confere se um valor existe no mapa",
              "Confira se o mapa `map([1], ['x'])` tem o valor `'x'`, usando `map_contains_value`. Uma coluna: `tem`.",
              "map_contains_value(",
              "SELECT map_contains_value(map([1], ['x']), 'x') AS tem"),
    Exercicio(513, "duckdb", "struct_concat junta dois structs",
              "Junte `{'a': 1}` e `{'b': 2}` em um struct só com `struct_concat`. Uma coluna: `junto`.",
              "struct_concat(",
              "SELECT struct_concat({'a': 1}, {'b': 2}) AS junto"),
    Exercicio(514, "duckdb", "string_to_array quebra o texto em lista",
              "Quebre `'a,b'` pela vírgula com `string_to_array`. Uma coluna: `partes`.",
              "string_to_array(",
              "SELECT string_to_array('a,b', ',') AS partes"),
    Exercicio(515, "duckdb", "regexp_full_match exige que o texto inteiro bata",
              "Confira se `'abc'` bate por inteiro com o padrão `'abc'` usando `regexp_full_match`. Uma coluna: `bate`.",
              "regexp_full_match(",
              "SELECT regexp_full_match('abc', 'abc') AS bate"),
    Exercicio(516, "duckdb", "regexp_escape protege os caracteres especiais",
              "Proteja os caracteres especiais de `'a.b'` com `regexp_escape`. Uma coluna: `seguro`.",
              "regexp_escape(",
              "SELECT regexp_escape('a.b') AS seguro"),
    Exercicio(517, "duckdb", "last_day dá o último dia do mês",
              "Dê o último dia do mês de `DATE '2026-12-17'` com `last_day`. Uma coluna: `ultimo`.",
              "last_day(",
              "SELECT last_day(DATE '2026-12-17') AS ultimo"),
    Exercicio(518, "duckdb", "monthname dá o nome do mês em inglês",
              "Dê o nome do mês de `DATE '2026-12-17'` com `monthname`. Uma coluna: `mes`.",
              "monthname(",
              "SELECT monthname(DATE '2026-12-17') AS mes"),
    Exercicio(519, "duckdb", "quarter dá o trimestre da data",
              "Dê o trimestre de `DATE '2026-12-17'` com `quarter`. Uma coluna: `tri`.",
              "quarter(",
              "SELECT quarter(DATE '2026-12-17') AS tri"),
    Exercicio(520, "duckdb", "make_date monta uma data",
              "Monte a data de 17/12/2026 com `make_date(2026, 12, 17)`. Uma coluna: `data`.",
              "make_date(",
              "SELECT make_date(2026, 12, 17) AS data"),
    Exercicio(521, "duckdb", "isodow dá o dia da semana de 1 a 7",
              "Dê o dia da semana (segunda = 1) de `DATE '2026-12-18'` com `isodow`. Uma coluna: `dia`.",
              "isodow(",
              "SELECT isodow(DATE '2026-12-18') AS dia"),
    Exercicio(522, "duckdb", "weekofyear dá a semana do ano",
              "Dê a semana do ano de `DATE '2026-12-18'` com `weekofyear`. Uma coluna: `semana`.",
              "weekofyear(",
              "SELECT weekofyear(DATE '2026-12-18') AS semana"),
    Exercicio(523, "duckdb", "dayofyear dá o dia do ano",
              "Dê o dia do ano de `DATE '2026-12-18'` com `dayofyear`. Uma coluna: `dia`.",
              "dayofyear(",
              "SELECT dayofyear(DATE '2026-12-18') AS dia"),
    Exercicio(524, "duckdb", "least pega o menor valor da lista de argumentos",
              "Pegue o menor entre `4`, `2` e `9` com `least`. Uma coluna: `menor`.",
              "least(",
              "SELECT least(4, 2, 9) AS menor"),
    Exercicio(525, "duckdb", "levenshtein conta as edições entre dois textos",
              "Conte quantas edições separam `'casa'` de `'cassa'` com `levenshtein`. Uma coluna: `edicoes`.",
              "levenshtein(",
              "SELECT levenshtein('casa', 'cassa') AS edicoes"),
    Exercicio(526, "duckdb", "hamming conta as posições diferentes",
              "Conte as posições diferentes entre `'casa'` e `'cama'` com `hamming`. Uma coluna: `difere`.",
              "hamming(",
              "SELECT hamming('casa', 'cama') AS difere"),
    Exercicio(527, "duckdb", "translate troca letra por letra",
              "Troque `a` por `x` e `b` por `y` em `'abc'` com `translate`. Uma coluna: `texto`.",
              "translate(",
              "SELECT translate('abc', 'ab', 'xy') AS texto"),
    Exercicio(528, "duckdb", "lpad completa à esquerda",
              "Complete `'7'` com zeros à esquerda até 3 caracteres usando `lpad`. Uma coluna: `codigo`.",
              "lpad(",
              "SELECT lpad('7', 3, '0') AS codigo"),
    Exercicio(529, "duckdb", "format_bytes escreve o tamanho legível",
              "Escreva 1048576 bytes em formato legível com `format_bytes`. Uma coluna: `tamanho`.",
              "format_bytes(",
              "SELECT format_bytes(1048576) AS tamanho"),
    Exercicio(530, "duckdb", "gcd dá o maior divisor comum",
              "Dê o maior divisor comum de `12` e `18` com `gcd`. Uma coluna: `mdc`.",
              "gcd(",
              "SELECT gcd(12, 18) AS mdc"),
    Exercicio(531, "duckdb", "rpad completa à direita",
              "Complete `'7'` com zeros à direita até 3 caracteres usando `rpad`. Uma coluna: `codigo`.",
              "rpad(",
              "SELECT rpad('7', 3, '0') AS codigo"),
    Exercicio(532, "duckdb", "lcm dá o menor múltiplo comum",
              "Dê o menor múltiplo comum de `4` e `6` com `lcm`. Uma coluna: `mmc`.",
              "lcm(",
              "SELECT lcm(4, 6) AS mmc"),
    Exercicio(533, "duckdb", "factorial calcula o fatorial",
              "Calcule o fatorial de `5` com `factorial`. Uma coluna: `fat`.",
              "factorial(",
              "SELECT factorial(5) AS fat"),
    Exercicio(534, "duckdb", "bit_count conta os bits ligados",
              "Conte os bits ligados de `7` com `bit_count`. Uma coluna: `bits`.",
              "bit_count(",
              "SELECT bit_count(7) AS bits"),
    Exercicio(535, "duckdb", "ascii dá o código da primeira letra",
              "Dê o código da letra `'A'` com `ascii`. Uma coluna: `codigo`.",
              "ascii(",
              "SELECT ascii('A') AS codigo"),
    Exercicio(536, "duckdb", "chr volta do código para a letra",
              "Dê a letra de código `65` com `chr`. Uma coluna: `letra`.",
              "chr(",
              "SELECT chr(65) AS letra"),
    Exercicio(537, "duckdb", "repeat repete o texto",
              "Repita `'ab'` três vezes com `repeat`. Uma coluna: `texto`.",
              "repeat(",
              "SELECT repeat('ab', 3) AS texto"),
    Exercicio(538, "duckdb", "instr dá a posição do trecho",
              "Dê a posição de `'na'` em `'banana'` com `instr`. Uma coluna: `pos`.",
              "instr(",
              "SELECT instr('banana', 'na') AS pos"),
    Exercicio(539, "duckdb", "md5 gera a impressão digital do texto",
              "Gere o `md5` de `'a'`. Uma coluna: `hash`.",
              "md5(",
              "SELECT md5('a') AS hash"),
    Exercicio(540, "duckdb", "jaccard mede a semelhança entre textos",
              "Meça a semelhança de `'casa'` e `'cama'` com `jaccard`. Uma coluna: `sim`.",
              "jaccard(",
              "SELECT jaccard('casa', 'cama') AS sim"),
    Exercicio(541, "duckdb", "starts_with confere o começo do texto",
              "Veja se `'banana'` começa com `'ba'` usando `starts_with`. Uma coluna: `ok`.",
              "starts_with(",
              "SELECT starts_with('banana', 'ba') AS ok"),
    Exercicio(542, "duckdb", "ends_with confere o fim do texto",
              "Veja se `'banana'` termina com `'na'` usando `ends_with`. Uma coluna: `ok`.",
              "ends_with(",
              "SELECT ends_with('banana', 'na') AS ok"),
    Exercicio(543, "duckdb", "sign dá o sinal do número",
              "Dê o sinal de `-5` com `sign`. Uma coluna: `sinal`.",
              "sign(",
              "SELECT sign(-5) AS sinal"),
    Exercicio(544, "duckdb", "cbrt tira a raiz cúbica",
              "Tire a raiz cúbica de `27` com `cbrt`. Uma coluna: `raiz`.",
              "cbrt(",
              "SELECT cbrt(27) AS raiz"),
    Exercicio(545, "duckdb", "left pega o começo do texto",
              "Pegue as 3 primeiras letras de `'banana'` com `left`. Uma coluna: `inicio`.",
              "left(",
              "SELECT left('banana', 3) AS inicio"),
    Exercicio(546, "duckdb", "right pega o fim do texto",
              "Pegue as 2 últimas letras de `'banana'` com `right`. Uma coluna: `fim`.",
              "right(",
              "SELECT right('banana', 2) AS fim"),
    Exercicio(547, "duckdb", "bit_length conta os bits do texto",
              "Conte os bits de `'a'` com `bit_length`. Uma coluna: `bits`.",
              "bit_length(",
              "SELECT bit_length('a') AS bits"),
    Exercicio(548, "duckdb", "trunc corta as casas decimais",
              "Corte as casas decimais de `2.7` com `trunc`. Uma coluna: `inteiro`.",
              "trunc(",
              "SELECT trunc(2.7) AS inteiro"),
    Exercicio(549, "duckdb", "log2 dá o logaritmo na base 2",
              "Dê o logaritmo de `8` na base 2 com `log2`. Uma coluna: `expoente`.",
              "log2(",
              "SELECT log2(8) AS expoente"),
    Exercicio(550, "duckdb", "even arredonda para o par seguinte",
              "Arredonde `3` para o próximo número par com `even`. Uma coluna: `par`.",
              "even(",
              "SELECT even(3) AS par"),
    Exercicio(551, "duckdb", "ltrim tira espaços da esquerda",
              "Tire os espaços do começo de `'  oi'` com `ltrim`. Uma coluna: `texto`.",
              "ltrim(",
              "SELECT ltrim('  oi') AS texto"),
    Exercicio(552, "duckdb", "rtrim tira espaços da direita",
              "Tire os espaços do fim de `'oi  '` com `rtrim`. Uma coluna: `texto`.",
              "rtrim(",
              "SELECT rtrim('oi  ') AS texto"),
    Exercicio(553, "duckdb", "reverse inverte o texto",
              "Inverta `'abc'` com `reverse`. Uma coluna: `invertido`.",
              "reverse(",
              "SELECT reverse('abc') AS invertido"),
    Exercicio(554, "duckdb", "sqrt tira a raiz quadrada",
              "Tire a raiz quadrada de `16` com `sqrt`. Uma coluna: `raiz`.",
              "sqrt(",
              "SELECT sqrt(16) AS raiz"),
    Exercicio(555, "duckdb", "hex escreve em hexadecimal",
              "Escreva `255` em hexadecimal com `hex`. Uma coluna: `hexa`.",
              "hex(",
              "SELECT hex(255) AS hexa"),
    Exercicio(556, "duckdb", "bin escreve em binário",
              "Escreva `5` em binário com `bin`. Uma coluna: `binario`.",
              "bin(",
              "SELECT bin(5) AS binario"),
    Exercicio(557, "duckdb", "gamma generaliza o fatorial",
              "Calcule `gamma(5)`, que vale o fatorial de 4. Uma coluna: `g`.",
              "gamma(",
              "SELECT gamma(5) AS g"),
    Exercicio(558, "duckdb", "url_encode escapa texto para URL",
              "Escape `'a b'` para uso em URL com `url_encode`. Uma coluna: `url`.",
              "url_encode(",
              "SELECT url_encode('a b') AS url"),
    Exercicio(559, "duckdb", "url_decode desfaz o escape de URL",
              "Desfaça o escape de `'a%20b'` com `url_decode`. Uma coluna: `texto`.",
              "url_decode(",
              "SELECT url_decode('a%20b') AS texto"),
    Exercicio(560, "duckdb", "strip_accents tira os acentos",
              "Tire os acentos de `'café'` com `strip_accents`. Uma coluna: `sem`.",
              "strip_accents(",
              "SELECT strip_accents('café') AS sem"),
    Exercicio(561, "duckdb", "ceil arredonda para cima",
              "Arredonde `2.1` para cima com `ceil`. Uma coluna: `cima`.",
              "ceil(",
              "SELECT ceil(2.1) AS cima"),
    Exercicio(562, "duckdb", "floor arredonda para baixo",
              "Arredonde `2.9` para baixo com `floor`. Uma coluna: `baixo`.",
              "floor(",
              "SELECT floor(2.9) AS baixo"),
    Exercicio(563, "duckdb", "degrees converte radianos em graus",
              "Converta `pi()` radianos em graus com `degrees`. Uma coluna: `graus`.",
              "degrees(",
              "SELECT degrees(pi()) AS graus"),
    Exercicio(564, "duckdb", "radians converte graus em radianos",
              "Converta `180` graus em radianos com `radians`. Uma coluna: `rad`.",
              "radians(",
              "SELECT radians(180) AS rad"),
    Exercicio(565, "duckdb", "isnan detecta not-a-number",
              "Teste com `isnan` se `CAST('nan' AS DOUBLE)` não é número. Uma coluna: `eh_nan`.",
              "isnan(",
              "SELECT isnan(CAST('nan' AS DOUBLE)) AS eh_nan"),
    Exercicio(566, "duckdb", "isinf detecta infinito",
              "Teste com `isinf` se `CAST('inf' AS DOUBLE)` é infinito. Uma coluna: `eh_inf`.",
              "isinf(",
              "SELECT isinf(CAST('inf' AS DOUBLE)) AS eh_inf"),
    Exercicio(567, "duckdb", "isfinite detecta número finito",
              "Teste com `isfinite` se `1.0` é um número finito. Uma coluna: `finito`.",
              "isfinite(",
              "SELECT isfinite(1.0) AS finito"),
    Exercicio(568, "duckdb", "atan2 acha o ângulo de um ponto",
              "Calcule `atan2(1, 1)`, o ângulo do ponto (1, 1). Uma coluna: `angulo`.",
              "atan2(",
              "SELECT atan2(1, 1) AS angulo"),
    Exercicio(569, "duckdb", "to_base escreve em outra base",
              "Escreva `10` na base 2 com `to_base`. Uma coluna: `base2`.",
              "to_base(",
              "SELECT to_base(10, 2) AS base2"),
    Exercicio(570, "duckdb", "sinh calcula o seno hiperbólico",
              "Calcule o seno hiperbólico de `0` com `sinh`. Uma coluna: `s`.",
              "sinh(",
              "SELECT sinh(0) AS s"),
    Exercicio(571, "duckdb", "cosh calcula o cosseno hiperbólico",
              "Calcule o cosseno hiperbólico de `0` com `cosh`. Uma coluna: `c`.",
              "cosh(",
              "SELECT cosh(0) AS c"),
    Exercicio(572, "duckdb", "tanh calcula a tangente hiperbólica",
              "Calcule a tangente hiperbólica de `0` com `tanh`. Uma coluna: `t`.",
              "tanh(",
              "SELECT tanh(0) AS t"),
    Exercicio(573, "duckdb", "asinh desfaz o seno hiperbólico",
              "Calcule o `asinh` de `0`. Uma coluna: `a`.",
              "asinh(",
              "SELECT asinh(0) AS a"),
    Exercicio(574, "duckdb", "acosh desfaz o cosseno hiperbólico",
              "Calcule o `acosh` de `1`. Uma coluna: `a`.",
              "acosh(",
              "SELECT acosh(1) AS a"),
    Exercicio(575, "duckdb", "atanh desfaz a tangente hiperbólica",
              "Calcule o `atanh` de `0`. Uma coluna: `a`.",
              "atanh(",
              "SELECT atanh(0) AS a"),
    Exercicio(576, "duckdb", "lgamma é o log da função gama",
              "Calcule `lgamma(1)`. Uma coluna: `lg`.",
              "lgamma(",
              "SELECT lgamma(1) AS lg"),
    Exercicio(577, "duckdb", "signbit diz se o número é negativo",
              "Teste com `signbit` se `-3` tem o sinal negativo. Uma coluna: `negativo`.",
              "signbit(",
              "SELECT signbit(-3) AS negativo"),
    Exercicio(578, "duckdb", "log10 é o logaritmo na base 10",
              "Calcule o logaritmo de `1000` na base 10 com `log10`. Uma coluna: `l`.",
              "log10(",
              "SELECT log10(1000) AS l"),
    Exercicio(579, "duckdb", "ln é o logaritmo natural",
              "Calcule o logaritmo natural de `1` com `ln`. Uma coluna: `l`.",
              "ln(",
              "SELECT ln(1) AS l"),
    Exercicio(580, "duckdb", "exp eleva o número e",
              "Calcule `e` elevado a `0` com `exp`. Uma coluna: `e0`.",
              "exp(",
              "SELECT exp(0) AS e0"),
    Exercicio(581, "duckdb", "cot calcula a cotangente",
              "Teste se a cotangente de `1`, com `cot`, é maior que `0`. Uma coluna: `positiva`.",
              "cot(",
              "SELECT cot(1) > 0 AS positiva"),
    Exercicio(582, "duckdb", "nextafter dá o próximo número representável",
              "Teste com `nextafter` se o próximo número depois de `1.0` rumo a `2.0` é maior que `1.0`. Uma coluna: `maior`.",
              "nextafter(",
              "SELECT nextafter(1.0, 2.0) > 1.0 AS maior"),
    Exercicio(583, "duckdb", "ceiling arredonda para cima",
              "Arredonde `2.1` para cima com `ceiling`. Uma coluna: `c`.",
              "ceiling(",
              "SELECT ceiling(2.1) AS c"),
    Exercicio(584, "duckdb", "pow eleva à potência",
              "Calcule `2` elevado a `10` com `pow`. Uma coluna: `p`.",
              "pow(",
              "SELECT pow(2, 10) AS p"),
    Exercicio(585, "duckdb", "acos desfaz o cosseno",
              "Calcule o `acos` de `1`. Uma coluna: `a`.",
              "acos(",
              "SELECT acos(1) AS a"),
    Exercicio(586, "duckdb", "asin desfaz o seno",
              "Calcule o `asin` de `0`. Uma coluna: `a`.",
              "asin(",
              "SELECT asin(0) AS a"),
    Exercicio(587, "duckdb", "atan desfaz a tangente",
              "Calcule o `atan` de `0`. Uma coluna: `a`.",
              "atan(",
              "SELECT atan(0) AS a"),
    Exercicio(588, "duckdb", "cos calcula o cosseno",
              "Calcule o cosseno de `0` com `cos`. Uma coluna: `c`.",
              "cos(",
              "SELECT cos(0) AS c"),
    Exercicio(589, "duckdb", "sin calcula o seno",
              "Calcule o seno de `0` com `sin`. Uma coluna: `s`.",
              "sin(",
              "SELECT sin(0) AS s"),
    Exercicio(590, "duckdb", "tan calcula a tangente",
              "Calcule a tangente de `0` com `tan`. Uma coluna: `t`.",
              "tan(",
              "SELECT tan(0) AS t"),
    Exercicio(591, "duckdb", "nullif devolve NULL quando os valores são iguais",
              "Use `nullif` para comparar `5` com `5`, e teste se o resultado é nulo. Uma coluna: `nulo`.",
              "nullif(",
              "SELECT nullif(5, 5) IS NULL AS nulo"),
    Exercicio(592, "duckdb", "typeof mostra o tipo de um valor",
              "Mostre o tipo de `1` com `typeof`. Uma coluna: `tipo`.",
              "typeof(",
              "SELECT typeof(1) AS tipo"),
    Exercicio(593, "duckdb", "unicode dá o código do primeiro caractere",
              "Mostre o código Unicode de `'A'` com `unicode`. Uma coluna: `codigo`.",
              "unicode(",
              "SELECT unicode('A') AS codigo"),
    Exercicio(594, "duckdb", "ord é o apelido de unicode",
              "Mostre o código de `'A'` com `ord`. Uma coluna: `codigo`.",
              "ord(",
              "SELECT ord('A') AS codigo"),
    Exercicio(595, "duckdb", "damerau_levenshtein conta a troca de letras vizinhas como 1",
              "Calcule a distância entre `'ab'` e `'ba'` com `damerau_levenshtein`. Uma coluna: `d`.",
              "damerau_levenshtein(",
              "SELECT damerau_levenshtein('ab', 'ba') AS d"),
    Exercicio(596, "duckdb", "jaro_similarity mede a semelhança entre textos",
              "Calcule a semelhança de `'abc'` com `'abc'` usando `jaro_similarity`. Uma coluna: `s`.",
              "jaro_similarity(",
              "SELECT jaro_similarity('abc', 'abc') AS s"),
    Exercicio(597, "duckdb", "jaro_winkler_similarity dá peso ao começo igual",
              "Calcule a semelhança de `'abc'` com `'abc'` usando `jaro_winkler_similarity`. Uma coluna: `s`.",
              "jaro_winkler_similarity(",
              "SELECT jaro_winkler_similarity('abc', 'abc') AS s"),
    Exercicio(598, "duckdb", "to_hex escreve um número em hexadecimal",
              "Escreva `255` em hexadecimal com `to_hex`. Uma coluna: `h`.",
              "to_hex(",
              "SELECT to_hex(255) AS h"),
    Exercicio(599, "duckdb", "ucase põe o texto em maiúsculas",
              "Ponha `'ola'` em maiúsculas com `ucase`. Uma coluna: `t`.",
              "ucase(",
              "SELECT ucase('ola') AS t"),
    Exercicio(600, "duckdb", "lcase põe o texto em minúsculas",
              "Ponha `'OLA'` em minúsculas com `lcase`. Uma coluna: `t`.",
              "lcase(",
              "SELECT lcase('OLA') AS t"),
    Exercicio(601, "duckdb", "get_bit lê um bit de uma sequência de bits",
              "Leia o bit na posição `1` de `'0101'::BIT` com `get_bit`. Uma coluna: `b`.",
              "get_bit(",
              "SELECT get_bit('0101'::BIT, 1) AS b"),
    Exercicio(602, "duckdb", "set_bit troca um bit de uma sequência de bits",
              "Ponha `1` na posição `0` de `'0101'::BIT` com `set_bit`. Uma coluna: `b`.",
              "set_bit(",
              "SELECT set_bit('0101'::BIT, 0, 1) AS b"),
    Exercicio(603, "duckdb", "bitstring completa com zeros à esquerda",
              "Complete `'101'` até 5 bits com `bitstring`. Uma coluna: `b`.",
              "bitstring(",
              "SELECT bitstring('101', 5) AS b"),
    Exercicio(604, "duckdb", "to_binary escreve um número em binário",
              "Escreva `5` em binário com `to_binary`. Uma coluna: `b`.",
              "to_binary(",
              "SELECT to_binary(5) AS b"),
    Exercicio(605, "duckdb", "to_base64 codifica em base64",
              "Codifique `'a'::BLOB` em base64 com `to_base64`. Uma coluna: `b`.",
              "to_base64(",
              "SELECT to_base64('a'::BLOB) AS b"),
    Exercicio(606, "duckdb", "from_base64 decodifica o base64",
              "Decodifique `'YQ=='` com `from_base64` e converta para texto (`::VARCHAR`). Uma coluna: `t`.",
              "from_base64(",
              "SELECT from_base64('YQ==')::VARCHAR AS t"),
    Exercicio(607, "duckdb", "md5_number vira o hash em número",
              "Teste se `md5_number('a')` não é nulo. Uma coluna: `ok`.",
              "md5_number(",
              "SELECT md5_number('a') IS NOT NULL AS ok"),
    Exercicio(608, "duckdb", "sha1 dá a impressão digital de 40 caracteres",
              "Calcule o `sha1` de `'a'`. Uma coluna: `h`.",
              "sha1(",
              "SELECT sha1('a') AS h"),
    Exercicio(609, "duckdb", "sha256 dá a impressão digital de 64 caracteres",
              "Calcule o `sha256` de `'a'`. Uma coluna: `h`.",
              "sha256(",
              "SELECT sha256('a') AS h"),
    Exercicio(610, "duckdb", "nfc_normalize junta letra e acento num caractere só",
              "Normalize `'é'` com `nfc_normalize`. Uma coluna: `t`.",
              "nfc_normalize(",
              "SELECT nfc_normalize('é') AS t"),
    Exercicio(611, "duckdb", "editdist3 conta quantas edições separam dois textos",
              "Calcule com `editdist3` a distância entre `'gato'` e `'pato'`. Uma coluna: `d`.",
              "editdist3(",
              "SELECT editdist3('gato', 'pato') AS d"),
    Exercicio(612, "duckdb", "mismatches conta as posições diferentes",
              "Conte com `mismatches` as posições diferentes entre `'casa'` e `'cama'`. Uma coluna: `d`.",
              "mismatches(",
              "SELECT mismatches('casa', 'cama') AS d"),
    Exercicio(613, "duckdb", "xor devolve 1 nos bits em que os números diferem",
              "Aplique `xor` entre `5` e `3`. Uma coluna: `r`.",
              "xor(",
              "SELECT xor(5, 3) AS r"),
    Exercicio(614, "duckdb", "fdiv divide e arredonda para baixo, em decimal",
              "Divida `7` por `2` com `fdiv`. Uma coluna: `q`.",
              "fdiv(",
              "SELECT fdiv(7, 2) AS q"),
    Exercicio(615, "duckdb", "fmod dá o resto da divisão em decimal",
              "Calcule o resto de `7` por `2` com `fmod`. Uma coluna: `r`.",
              "fmod(",
              "SELECT fmod(7, 2) AS r"),
    Exercicio(616, "duckdb", "epoch_ms vira milissegundos em data e hora",
              "Converta `1000` milissegundos com `epoch_ms`. Uma coluna: `t`.",
              "epoch_ms(",
              "SELECT epoch_ms(1000) AS t"),
    Exercicio(617, "duckdb", "make_time monta uma hora a partir das partes",
              "Monte a hora 01:02:03 com `make_time`. Uma coluna: `h`.",
              "make_time(",
              "SELECT make_time(1, 2, 3) AS h"),
    Exercicio(618, "duckdb", "yearweek junta ano e semana num número só",
              "Pegue o `yearweek` de `DATE '2026-01-01'`. Uma coluna: `s`.",
              "yearweek(",
              "SELECT yearweek(DATE '2026-01-01') AS s"),
    Exercicio(619, "duckdb", "century diz em qual século a data cai",
              "Pegue o `century` de `DATE '2026-02-01'`. Uma coluna: `s`.",
              "century(",
              "SELECT century(DATE '2026-02-01') AS s"),
    Exercicio(620, "duckdb", "isoyear dá o ano da semana ISO",
              "Pegue o `isoyear` de `DATE '2027-01-01'`. Uma coluna: `a`.",
              "isoyear(",
              "SELECT isoyear(DATE '2027-01-01') AS a"),
    Exercicio(621, "duckdb", "julian devolve o dia juliano da data",
              "Pegue o `julian` de `DATE '2026-01-01'`. Uma coluna: `j`.",
              "julian(",
              "SELECT julian(DATE '2026-01-01') AS j"),
    Exercicio(622, "duckdb", "decade diz em qual década a data cai",
              "Pegue o `decade` de `DATE '2026-02-01'`. Uma coluna: `d`.",
              "decade(",
              "SELECT decade(DATE '2026-02-01') AS d"),
    Exercicio(623, "duckdb", "millennium diz em qual milênio a data cai",
              "Pegue o `millennium` de `DATE '2026-02-01'`. Uma coluna: `m`.",
              "millennium(",
              "SELECT millennium(DATE '2026-02-01') AS m"),
    Exercicio(624, "duckdb", "era diz se a data é d.C. ou a.C.",
              "Pegue o `era` de `DATE '2026-02-01'`. Uma coluna: `e`.",
              "era(",
              "SELECT era(DATE '2026-02-01') AS e"),
    Exercicio(625, "duckdb", "to_years cria um intervalo em anos",
              "Crie com `to_years` um intervalo de `2` anos. Uma coluna: `i`.",
              "to_years(",
              "SELECT to_years(2) AS i"),
    Exercicio(626, "duckdb", "to_weeks cria um intervalo em semanas",
              "Crie com `to_weeks` um intervalo de `2` semanas. Uma coluna: `i`.",
              "to_weeks(",
              "SELECT to_weeks(2) AS i"),
    Exercicio(627, "duckdb", "to_quarters cria um intervalo em trimestres",
              "Crie com `to_quarters` um intervalo de `2` trimestres. Uma coluna: `i`.",
              "to_quarters(",
              "SELECT to_quarters(2) AS i"),
    Exercicio(628, "duckdb", "to_decades cria um intervalo em décadas",
              "Crie com `to_decades` um intervalo de `1` década. Uma coluna: `i`.",
              "to_decades(",
              "SELECT to_decades(1) AS i"),
    Exercicio(629, "duckdb", "to_centuries cria um intervalo em séculos",
              "Crie com `to_centuries` um intervalo de `1` século. Uma coluna: `i`.",
              "to_centuries(",
              "SELECT to_centuries(1) AS i"),
    Exercicio(630, "duckdb", "array_inner_product é o produto interno de dois vetores fixos",
              "Calcule com `array_inner_product` o produto interno de `[1, 2]` e `[3, 4]` (use `::FLOAT[2]`). Uma coluna: `p`.",
              "array_inner_product(",
              "SELECT array_inner_product([1, 2]::FLOAT[2], [3, 4]::FLOAT[2]) AS p"),
    Exercicio(631, "duckdb", "to_microseconds cria um intervalo em microssegundos",
              "Crie com `to_microseconds` um intervalo de `1500` microssegundos. Uma coluna: `i`.",
              "to_microseconds(",
              "SELECT to_microseconds(1500) AS i"),
    Exercicio(632, "duckdb", "to_milliseconds cria um intervalo em milissegundos",
              "Crie com `to_milliseconds` um intervalo de `1500` milissegundos. Uma coluna: `i`.",
              "to_milliseconds(",
              "SELECT to_milliseconds(1500) AS i"),
    Exercicio(633, "duckdb", "to_seconds cria um intervalo em segundos",
              "Crie com `to_seconds` um intervalo de `90` segundos. Uma coluna: `i`.",
              "to_seconds(",
              "SELECT to_seconds(90) AS i"),
    Exercicio(634, "duckdb", "to_minutes cria um intervalo em minutos",
              "Crie com `to_minutes` um intervalo de `90` minutos. Uma coluna: `i`.",
              "to_minutes(",
              "SELECT to_minutes(90) AS i"),
    Exercicio(635, "duckdb", "to_hours cria um intervalo em horas",
              "Crie com `to_hours` um intervalo de `30` horas. Uma coluna: `i`.",
              "to_hours(",
              "SELECT to_hours(30) AS i"),
    Exercicio(636, "duckdb", "to_days cria um intervalo em dias",
              "Crie com `to_days` um intervalo de `10` dias. Uma coluna: `i`.",
              "to_days(",
              "SELECT to_days(10) AS i"),
    Exercicio(637, "duckdb", "to_months cria um intervalo em meses",
              "Crie com `to_months` um intervalo de `14` meses. Uma coluna: `i`.",
              "to_months(",
              "SELECT to_months(14) AS i"),
    Exercicio(638, "duckdb", "to_millennia cria um intervalo em milênios",
              "Crie com `to_millennia` um intervalo de `1` milênio. Uma coluna: `i`.",
              "to_millennia(",
              "SELECT to_millennia(1) AS i"),
    Exercicio(639, "duckdb", "make_timestamp monta um timestamp pelas partes",
              "Monte com `make_timestamp` o instante `2026-01-02 03:04:05` a partir dos seis números. Uma coluna: `t`.",
              "make_timestamp(",
              "SELECT make_timestamp(2026, 1, 2, 3, 4, 5) AS t"),
    Exercicio(640, "duckdb", "epoch_us devolve os microssegundos desde 1970",
              "Pegue o `epoch_us` de `TIMESTAMP '2026-01-01'`. Uma coluna: `u`.",
              "epoch_us(",
              "SELECT epoch_us(TIMESTAMP '2026-01-01') AS u"),
    Exercicio(641, "duckdb", "epoch_ns devolve os nanossegundos desde 1970",
              "Pegue o `epoch_ns` de `TIMESTAMP '2026-01-01'`. Uma coluna: `n`.",
              "epoch_ns(",
              "SELECT epoch_ns(TIMESTAMP '2026-01-01') AS n"),
    Exercicio(642, "duckdb", "microsecond mede segundos com fração em microssegundos",
              "Pegue o `microsecond` de `TIMESTAMP '2026-01-01 00:00:01.5'`. Uma coluna: `u`.",
              "microsecond(",
              "SELECT microsecond(TIMESTAMP '2026-01-01 00:00:01.5') AS u"),
    Exercicio(643, "duckdb", "millisecond mede segundos com fração em milissegundos",
              "Pegue o `millisecond` de `TIMESTAMP '2026-01-01 00:00:01.5'`. Uma coluna: `m`.",
              "millisecond(",
              "SELECT millisecond(TIMESTAMP '2026-01-01 00:00:01.5') AS m"),
    Exercicio(644, "duckdb", "datesub conta unidades inteiras entre duas datas",
              "Conte com `datesub` os dias entre `DATE '2026-01-01'` e `DATE '2026-01-11'`. Uma coluna: `d`.",
              "datesub(",
              "SELECT datesub('day', DATE '2026-01-01', DATE '2026-01-11') AS d"),
    Exercicio(645, "duckdb", "date_sub é o nome longo do datesub",
              "Conte com `date_sub` os dias entre `DATE '2026-01-01'` e `DATE '2026-01-11'`. Uma coluna: `d`.",
              "date_sub(",
              "SELECT date_sub('day', DATE '2026-01-01', DATE '2026-01-11') AS d"),
    Exercicio(646, "duckdb", "datepart extrai uma parte da data",
              "Extraia com `datepart` o ano de `DATE '2026-05-05'`. Uma coluna: `a`.",
              "datepart(",
              "SELECT datepart('year', DATE '2026-05-05') AS a"),
    Exercicio(647, "duckdb", "datetrunc corta a data na unidade pedida",
              "Corte com `datetrunc` o dia `DATE '2026-05-05'` no início do mês. Uma coluna: `d`.",
              "datetrunc(",
              "SELECT datetrunc('month', DATE '2026-05-05') AS d"),
    Exercicio(648, "duckdb", "try_strptime devolve NULL quando o texto não bate",
              "Converta com `try_strptime` o texto `'2026-13-01'` usando o formato `'%Y-%m-%d'` (o mês 13 não existe). Uma coluna: `d`.",
              "try_strptime(",
              "SELECT try_strptime('2026-13-01', '%Y-%m-%d') AS d"),
    Exercicio(649, "duckdb", "weekday dá o dia da semana com domingo igual a zero",
              "Pegue o `weekday` de `DATE '2026-05-05'`. Uma coluna: `d`.",
              "weekday(",
              "SELECT weekday(DATE '2026-05-05') AS d"),
    Exercicio(650, "duckdb", "time_bucket agrupa instantes em baldes de tempo",
              "Agrupe com `time_bucket` em baldes de 1 dia o instante `TIMESTAMP '2026-05-05 10:00'`. Uma coluna: `b`.",
              "time_bucket(",
              "SELECT time_bucket(INTERVAL 1 DAY, TIMESTAMP '2026-05-05 10:00') AS b"),
]
