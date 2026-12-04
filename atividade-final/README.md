# Atividade Prática — Laboratório de Engenharia de Software
**Disciplina:** Laboratório de Engenharia de Software  
**Professor:** Prof. Juan Hassam  
**Data Final:** 11 de dezembro  
**Local de Entrega:** Repositório de atividades no GitHub criado na primeira semana de aula (não subir no repositório do projeto final).

Implemente um **Motor de Descontos e Limite de Gastos** em Python (`Repository` + `Strategy`) com testes em `pytest` e commits semânticos (`feat:`, `fix:`, `test:`, `refactor:`). Partes das regras e respostas foram deixadas em branco ou incompletas de propósito.

---

## AD 1 — Modelo e Validação
Crie `src/ledger.py` com as classes `Entry` e `AccountLedger`.

- Bloqueie valores zerados ou negativos com `ValueError`.
- Limite mensal padrão: `R$ 5000,00`.
- O que acontece se uma nova despesa ultrapassar o limite mensal? Lança `LimitExceededError` e a despesa não é gravada. Somar exatamente o limite é permitido.

---

## AD 2 — Padrão Strategy
Implemente duas estratégias intercambiáveis para cálculo de desconto/benefício: `NoDiscountStrategy` e `TieredCashbackStrategy`.

- Aplique a estratégia escolhida no registro da transação.
- Qual regra define o percentual quando o valor fica exatamente na faixa de transição? Vale a faixa de cima: abaixo de 100 é 0%, de 100 até 499,99 é 1%, a partir de 500 é 2%.

---

## AD 3 — Repository e Persistência
Crie `src/repository.py` usando o padrão **Repository** (com SGBD relacional configurado, sem SQLite).

- Separe consultas e gravações da regra de negócio em `AccountLedger`.
- Caminho/nome da classe do repositório: `src/repository.py` → `PostgresEntryRepository` (PostgreSQL via psycopg2)

---

## AD 4 — Testes (`pytest`)
Crie `tests/test_ledger.py` cobrindo:

- Limite mensal, estorno/falha e troca de `Strategy`.
- Inclua **pelo menos `3` cenários de borda** que não estejam óbvios no enunciado.

---

## AD 5 — Entrega no GitHub de Atividades e Git
- Publique uma pasta dedicada (ex.: `atividade-final/`) no **repositório de atividades do GitHub criado na primeira semana de aula** (o mesmo usado nas entregas individuais da disciplina, separado do repositório do projeto final) até **11 de dezembro**.
- Use **Conventional Commits** no histórico.
- **Link da pasta da entrega da atividade:** https://github.com/MoreiraGu/lab-eng-software/tree/main/atividade-final
- **Comando para rodar os testes:** `pip install -r requirements.txt` e depois `python -m pytest`
- **Maior bug ou dúvida resolvida por você na implementação:** O limite somava despesas de todos os meses de dezembro, de qualquer ano. Corrigi filtrando por ano e mês juntos.
