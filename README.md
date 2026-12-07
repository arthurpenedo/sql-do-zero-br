# sql-do-zero-br

![CI](https://github.com/arthurpenedo/sql-do-zero-br/actions/workflows/ci.yml/badge.svg)

290 exercícios de SQL sobre **vagas reais de tecnologia**, com correção automática em DuckDB. Zero instalação de banco, zero custo.

## O problema

SQL aparece em 87 das 214 vagas do conjunto de dados (41%) e é pedido em 50% das vagas de nível júnior do
[radar-skills-br](https://github.com/arthurpenedo/radar-skills-br). Praticar com tabelas de "funcionários e departamentos"
é chato; aqui as perguntas são as de quem procura emprego: qual skill mais cai em vaga júnior? qual empresa mais contrata?

## O que faz

- 290 exercícios em 19 níveis (mais 150 em **duckdb**: `list_aggregate` com `bit_and`/`median`, `map_keys` com `list_sort` (também por vaga), `struct_pack` com `struct_extract` (também por vaga), `list_apply` com `list_sum` (também por vaga), `list_has_all` com `list_distinct` (também por vaga); antes: `list_aggregate` com `bit_and`/`bit_or`/`bit_xor`/`avg`/`max` (também por vaga), `list_has_all` com `map_keys`, `struct_extract`, `list_apply` com índice, `map_values` com filtro; antes: `flatten`, `list_aggregate` com `count`/`last`/`first`/`product`/`stddev_pop`/`min` (também por vaga); antes: `list_sort` com `NULLS LAST`/`NULLS FIRST`, `list_aggregate` com `histogram`/`string_agg`/`max`, `unnest` de struct, `map_keys` com filtro, `list_bool_and`/`list_bool_or`, `list_position`; antes: `list_zip`, `list_reduce` (também com `GROUP BY`), `list_transform` com índice, `map_from_entries`, `struct_update`/`struct_insert`, `list_resize`; antes: `list_distinct`, `list_has_any`/`list_has_all`, `array_to_string`, `list_position`, `map_entries`, `list_concat`; antes: `bool_and`/`bool_or`, `map_extract`, `list_filter` com lambda, `struct_pack`, `string_split_regex`; antes: `max_by`/`min_by` (também com `GROUP BY`), `map_values`, `map_keys`, `list_slice` com passo, `string_agg` com `FILTER`, `QUALIFY` com `rank`, `list_aggregate` com `min`/`first`; antes: `list_aggregate` com `mode`/`sum`/`count`/`last`, `map_concat`, `string_agg` com `DISTINCT`, `list_reverse_sort`, `array_slice`, `QUALIFY` com `row_number`, `list_distinct`; antes: `list_aggregate` com `median`, `map_from_entries`, `epoch`, `unnest` recursivo, `array_to_string`, `list_intersect`, `list_unique`, `strpos`, `list_concat`, `list_min`/`list_max`; antes: `map_entries` com `histogram`, `struct_extract`, `list_aggregate` com `string_agg`, lista com `FILTER`, `date_part`, `list_distinct`, `list_position`, `list_has_any`, `greatest` e `regexp_split_to_array`; antes: `list_zip`, `map_keys`, `string_split` com `UNNEST`, `regexp_replace` com grupos, `struct_pack`, `list_contains`, fatia de lista, `list_reduce`, `bool_or`/`bool_and` e `COUNT FILTER`; antes: `histogram` e `element_at` em mapas, struct aninhado, `unnest` de struct, `regexp_extract_all`, amostra com semente, `list_sort`, `list_transform`, `FROM` primeiro e `median`; antes: LATERAL, UNNEST, `list_filter` com lambda, `list_aggregate`, `COLUMNS(regex)`, ASOF JOIN, `arg_min`, EXCLUDE com REPLACE, `generate_series` e struct; antes, 10 com QUALIFY, GROUPING SETS, CUBE, PIVOT e UNPIVOT nativos, `SELECT * EXCLUDE`, `GROUP BY ALL` e `list` com ORDER BY; antes: 10 em **ranking**: NTILE, DENSE_RANK, PERCENT_RANK, CUME_DIST, FIRST_VALUE, LEAD, média móvel, top-N por grupo e pivô com CASE; antes: 10 em **datas**: `date_trunc`, `date_diff`, `strftime`, `INTERVAL`, `dayofweek` e janelas por dia; antes: **texto**: LIKE/ILIKE, regexp, `split_part`, `length` e `string_agg`; antes: **junções**: auto-junção, junção dupla e LEFT JOIN; antes: **case**: CASE WHEN em contagem condicional, faixas, ORDER BY e prioridade; antes: **derivadas**: subconsulta no FROM, IN, NOT IN e `>= ALL`; **cte**: WITH, várias CTEs, WITH RECURSIVE; **rollup**: GROUP BY ROLLUP, GROUPING e total geral; antes: **janelas**: ROW_NUMBER, RANK, LAG, soma acumulada; **correlacionada**: subconsulta correlacionada, EXISTS e NOT EXISTS; antes: **nulos**: IS NULL, COALESCE, auto-junção; **união**: UNION e UNION ALL): **básico** (SELECT, WHERE, ORDER BY), **agrupar** (GROUP BY, HAVING),
  **junção** (JOIN, LEFT JOIN), **avançado** (CASE, CTE, funções de janela), **datas** (intervalos,
  `strftime`, média móvel) e **subconsultas** (IN, EXISTS, correlacionadas).
- Página estática com os enunciados e o gabarito escondido (`sql-do-zero demo`), publicada pelo `pagina.yml`. Tem filtro por nível feito só com CSS (sem JavaScript).
- Duas tabelas: `vagas` (214 linhas) e `vaga_skill` (uma linha por vaga e skill), dados públicos do radar em 19/10/2026.
- Corretor: roda a sua consulta e o gabarito, compara colunas, linhas e valores e diz **onde** diferiu.
  Se o exercício não pede ordem, a ordem das linhas não conta.
- Só aceita `SELECT`/`WITH`: `DROP`, `DELETE` e vários comandos na mesma consulta são barrados.

## Como rodar

```bash
pip install -e ".[dev]"
sql-do-zero listar            # os 290 exercícios
sql-do-zero niveis            # os 18 níveis, com contagem e números
sql-do-zero ver 6             # enunciado e dica
sql-do-zero sortear --nivel case   # um exercício aleatório (--semente 3 repete o sorteio)
sql-do-zero dica 6            # só a dica, sem o enunciado
sql-do-zero corrigir 6 minha.sql
# corrige uma pasta inteira (arquivos 01.sql, 7-top.sql...) e conta as tentativas
sql-do-zero corrigir --todos respostas/ --tentativas progresso.json
sql-do-zero gabarito 6        # só depois de tentar
sql-do-zero progresso progresso.json   # acertos, pendentes e média de tentativas por nível
sql-do-zero medir             # confere que os 290 gabaritos se corrigem sozinhos
sql-do-zero demo              # gera site/index.html (enunciados, gabarito escondido)
```

### Os 18 níveis (`sql-do-zero niveis` imprime o mesmo)

| Nível | Exercícios | Números |
|---|---|---|
| básico | 5 | 1, 2, 3, 4, 5 |
| agrupar | 8 | 6, 7, 8, 9, 10, 31, 32, 45 |
| junção | 6 | 11, 12, 13, 14, 15, 33 |
| avançado | 8 | 16, 17, 18, 19, 20, 34, 35, 36 |
| datas | 20 | 21, 22, 23, 24, 30, 37, 38, 46, 47, 48, 121, 122, 123, 124, 125, 126, 127, 128, 129, 130 |
| subconsultas | 8 | 25, 26, 27, 28, 29, 39, 40, 44 |
| nulos | 3 | 41, 42, 43 |
| união | 2 | 49, 50 |
| janelas | 5 | 51, 52, 53, 54, 55 |
| correlacionada | 5 | 56, 57, 58, 59, 60 |
| agregação filtrada | 10 | 61, 62, 63, 64, 65, 66, 67, 68, 69, 70 |
| cte | 6 | 71, 72, 73, 74, 75, 79 |
| rollup | 4 | 76, 77, 78, 80 |
| derivadas | 10 | 81, 82, 83, 84, 85, 86, 87, 88, 89, 90 |
| case | 10 | 91, 92, 93, 94, 95, 96, 97, 98, 99, 100 |
| junções | 10 | 101, 102, 103, 104, 105, 106, 107, 108, 109, 110 |
| texto | 10 | 111, 112, 113, 114, 115, 116, 117, 118, 119, 120 |
| ranking | 10 | 131, 132, 133, 134, 135, 136, 137, 138, 139, 140 |
| duckdb | 150 | 141 a 290 |

### Exemplo do `progresso`

Para testar sem resolver nada, use o arquivo pronto: `sql-do-zero progresso dados/progresso-exemplo.json` (4 resolvidos, 1 pendente).

Com um `progresso.json` em que o 1 e o 6 foram resolvidos e o 12 ainda não:

```text
2/120 exercícios resolvidos
  básico        1/5
  agrupar       1/7
  junção        0/6
  avançado      0/8
  datas         0/7
  subconsultas  0/7
Média de tentativas até acertar: 2.0
Próximo a tentar: 2, 3, 4, 5, 7
```

## Números medidos

- 290/290 gabaritos corrigem como corretos (`sql-do-zero medir`); 331 testes passando, rodando no CI (Python 3.11 e 3.13).
- Dados: 214 vagas, 129 empresas, 69 remotas (32,2%).

## Limites

- Os dados são uma foto de 19/10/2026; as respostas dos gabaritos mudam se você trocar os CSVs em `dados/`.
- O corretor compara resultados, não o jeito de escrever: duas consultas diferentes que dão a mesma tabela valem.
- Bloqueio de comandos por palavra: é uma trava didática, não uma barreira de segurança. Os dados são cópias em memória.

## Licença

MIT.
