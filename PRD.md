PRD — Sistema de Controle de Finanças Pessoal (Individual ou Casal)
1) Visão geral

Construir uma aplicação web para controle financeiro pessoal, com suporte a modo individual ou casal, permitindo registro de salários, gestão de despesas, parcelamentos automáticos, e cadastro de formas de pagamento (especialmente cartão de crédito com vencimentos). O sistema será simples, para uso pessoal, com SQLite.

2) Objetivos

Permitir que o usuário acompanhe receitas (salário) e despesas com clareza.

Controlar despesas com status: Pago vs Em aberto.

Suportar parcelas, gerando lançamentos futuros automaticamente.

Cadastrar e usar formas de pagamento, com regras de vencimento (cartão).

Ter um layout responsivo e uso rápido (desktop e mobile).

Ter cadastro/login para acesso seguro.

3) Público-alvo

Usuários individuais que controlam o próprio orçamento.

Casais que desejam acompanhar finanças em conjunto e visualizar por pessoa.

4) Escopo
4.1 Inclui (in-scope)

Cadastro e autenticação de usuários.

Seleção de perfil financeiro: Individual ou Casal.

Cadastro de pessoas (no modo casal: “Pessoa A”, “Pessoa B”).

Cadastro de salário (por pessoa ou global).

CRUD de despesas:

Nome/descrição, categoria, valor, data, competência (mês/ano), pessoa (se casal).

Forma de pagamento (dinheiro, pix, débito, cartão etc.).

Status: pago/em aberto.

Parcelamento:

Campo “qtd parcelas”

Ao salvar, gerar lançamentos futuros (ex.: 5x) nos meses subsequentes.

Formas de pagamento com vencimentos:

Cadastro de cartão com dia de vencimento e (opcional) dia de fechamento.

Associação da despesa ao cartão.

Dashboard mensal:

Total receitas, total despesas, saldo do mês.

Abertas vs pagas.

Por categoria.

(Casal) Por pessoa.

Relatórios simples:

Visão por mês.

Exportação CSV (opcional, se couber).

4.2 Não inclui (out-of-scope) — por enquanto

Integração bancária automática (Open Finance).

Multi-moeda, investimentos, contas PJ.

App mobile nativo.

OCR de notas, importação automática.

5) Requisitos funcionais (RF)
RF-01 — Cadastro e login

Usuário pode criar conta (nome, email, senha).

Login com email/senha.

Logout.

Sessão protegida (JWT via cookie HttpOnly ou header).

RF-02 — Configuração do perfil financeiro

Após login, usuário escolhe:

Individual: 1 pessoa.

Casal: 2 pessoas (nomes configuráveis).

Deve permitir alterar o modo (com aviso de impacto nos dados).

RF-03 — Cadastro de salário

Registrar salário:

valor, recorrência (mensal), pessoa (se casal), data inicial.

Permitir editar salário vigente.

Dashboard mensal calcula receita a partir do salário.

RF-04 — Cadastro de forma de pagamento

CRUD de formas de pagamento:

Tipo: Dinheiro, Pix, Débito, Cartão, Boleto, Outros.

Se tipo = Cartão:

dia de vencimento (1–31)

(opcional) dia de fechamento (1–31)

RF-05 — Inclusão de despesas

Campos mínimos:

descrição/título

valor

categoria

data da despesa (data real)

competência (mês/ano) (padrão = mês da data)

status: pago/em aberto

forma de pagamento

(se casal) pessoa responsável

RF-06 — Parcelamento automático

Se qtd_parcelas > 1:

O sistema cria N registros:

parcela_atual (1..N)

parcela_total (N)

vínculo por um id de grupo (ex.: installment_group_id)

Competência das parcelas seguintes deve avançar mês a mês.

Valor por parcela = valor_total / N (definir regra de arredondamento).

Deve permitir marcar parcelas individualmente como pagas.

RF-07 — Regras para cartão (vencimento)

Despesa paga no cartão deve:

Armazenar qual cartão foi usado

Determinar “mês de cobrança” (competência da fatura) com base em:

dia de fechamento (se existir)

caso contrário, usar a competência manual escolhida pelo usuário

Exemplo (se tiver fechamento):

compra em 10/03, fechamento dia 20 => entra na fatura de março (vence em abril se regra assim for definida)
Obs.: Definir uma regra simples e consistente no sistema (ver “Regras de negócio”).

RF-08 — Dashboard mensal

Selecionar mês/ano.

Mostrar:

Receita (salário)

Despesa total

Saldo = receita - despesa

Abertas vs pagas

Gráfico por categoria (pizza ou barras)

(Casal) comparativo por pessoa

RF-09 — Gestão de despesas (lista e filtros)

Listar despesas do mês com filtros:

status

categoria

forma de pagamento

pessoa (casal)

texto (search)

Ações rápidas:

marcar como pago

editar

excluir (com cuidado em despesas parceladas: excluir grupo ou apenas uma parcela)

6) Regras de negócio (RB)
RB-01 — Status e pagamento

“Pago” implica:

data_pagamento opcional (se usuário informar)

“Em aberto”:

permanece no mês/competência e conta como pendência.

RB-02 — Parcelamento

Cada parcela é um lançamento independente, mas ligado ao mesmo grupo.

Editar uma parcela:

opção A: editar só esta parcela

opção B: editar todas futuras (mesmo grupo, parcelas >= atual)

RB-03 — Cartão (regra simples sugerida)

Para manter simples:

Cartão tem:

dia de vencimento

dia de fechamento (opcional)

Se houver fechamento:

Se data_compra <= fechamento => fatura do mês corrente

Se data_compra > fechamento => fatura do mês seguinte

O vencimento é sempre no mês seguinte ao mês da fatura (padrão simplificado).

Se não houver fechamento:

usuário escolhe competência manualmente.

(Você pode evoluir depois para regras mais precisas por banco.)

7) Requisitos não funcionais (RNF)

Responsivo (mobile-first).

Tempo de resposta: páginas e endpoints comuns < 300ms em uso local.

Segurança:

Senha com hash forte (bcrypt/argon2).

Proteção CSRF se usar cookie auth.

Simplicidade:

SQLite local.

Deploy opcional em máquina pessoal.

8) Stack técnica

Backend: Python + FastAPI

ORM: SQLAlchemy (ou SQLModel)

Migrações: Alembic (opcional mas recomendado)

DB: SQLite

Auth: JWT (cookie HttpOnly recomendado)

Frontend: HTML + CSS + JS (vanilla)

UI responsiva (Flex/Grid)

Sem framework obrigatório (pode usar algo leve depois)

9) Modelo de dados (proposto)
Tabela: users

id (PK)

name

email (unique)

password_hash

created_at

Tabela: profiles

id (PK)

user_id (FK)

mode (“individual” | “casal”)

person_a_name

person_b_name (nullable)

created_at

Tabela: salaries

id (PK)

user_id (FK)

person (“A” | “B” | “single”)

amount

start_month (YYYY-MM)

active (bool)

Tabela: payment_methods

id (PK)

user_id (FK)

name (ex.: “Nubank”, “Pix”)

type (“cash” | “pix” | “debit” | “credit_card” | “boleto” | “other”)

due_day (nullable)

closing_day (nullable)

Tabela: expenses

id (PK)

user_id (FK)

title

category

amount

expense_date (date)

competence_month (YYYY-MM)

status (“open” | “paid”)

paid_at (nullable)

person (“A” | “B” | “single”)

payment_method_id (FK)

installment_group_id (nullable)

installment_number (nullable)

installments_total (nullable)

created_at

10) API (endpoints principais)
Auth

POST /auth/register

POST /auth/login

POST /auth/logout

GET /auth/me

Perfil

GET /profile

PUT /profile (definir modo, nomes)

Salário

GET /salaries?month=YYYY-MM

POST /salaries

PUT /salaries/{id}

DELETE /salaries/{id}

Formas de pagamento

GET /payment-methods

POST /payment-methods

PUT /payment-methods/{id}

DELETE /payment-methods/{id}

Despesas

GET /expenses?month=YYYY-MM&status=&category=&person=&payment_method_id=&q=

POST /expenses (com parcelas)

PUT /expenses/{id}

DELETE /expenses/{id}

PATCH /expenses/{id}/mark-paid

PATCH /expenses/{id}/mark-open

DELETE /installments/{group_id} (opcional: deletar grupo)

Dashboard

GET /dashboard?month=YYYY-MM

11) Fluxos de usuário (UX)
Fluxo 1 — Primeiro acesso

Criar conta

Login

Selecionar modo (individual/casal)

Cadastrar salário

Cadastrar forma de pagamento (Pix, Cartão etc.)

Adicionar primeira despesa

Fluxo 2 — Adicionar despesa parcelada

“Nova despesa”

Preencher valor total + qtd parcelas

Sistema mostra prévia: “Será lançado 1/5…5/5”

Salvar

Lista do mês atual mostra parcela 1/N e meses seguintes recebem as próximas

Fluxo 3 — Cartão com vencimento

Cadastrar cartão com fechamento e vencimento

Criar despesa “Cartão Nubank”

Sistema define competência da fatura conforme regra

Despesa aparece no mês certo da fatura

12) Telas (MVP)

Login / Cadastro

Setup do perfil (individual/casal)

Dashboard mensal

Despesas (lista + filtros)

Nova despesa / Editar despesa

Formas de pagamento

Salários / Configurações

13) Critérios de aceitação (exemplos)

Ao criar despesa com 3 parcelas em fevereiro/2026, o sistema cria lançamentos em:

2026-02 (1/3), 2026-03 (2/3), 2026-04 (3/3)

Despesa marcada como “paga” sai do total “em aberto” e entra em “pago”.

No modo casal, o dashboard separa gastos por pessoa.

Forma de pagamento “Cartão” exige vencimento; fechamento é opcional.

14) MVP — Entregas por fase
Fase 1 (MVP essencial)

Auth + Perfil

CRUD despesas (sem cartão avançado)

Parcelas automáticas

Dashboard mensal básico

Fase 2 (Cartão e fatura)

Cadastro cartão com fechamento/vencimento

Regra de competência automática

Filtros por cartão

Fase 3 (Refinos)

Exportação CSV

Relatórios por categoria/ano

Edição em lote de parcelas futuras

15) Riscos e mitigação

Complexidade de cartão: começar com regra simples (fechamento/vencimento opcional).

Parcelas e arredondamento: definir regra (ex.: 2 casas decimais; última parcela ajusta diferença).

Mudança de modo individual/casal: exigir confirmação e mapear dados existentes.