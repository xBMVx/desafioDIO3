# 🛡️ DIO Agent — Especialização em Análise de Vulnerabilidade e Engenharia Social

> Projeto desenvolvido para o **Desafio da DIO**, a partir de um **clone do repositório oficial do [DIO Agent](https://github.com/digitalinnovationone/dio-agent)**, especializado em **segurança básica com ênfase em engenharia social**.

---

## 📌 Sobre este projeto (clone e objetivo do desafio)

Este repositório parte do projeto original [**digitalinnovationone/dio-agent**](https://github.com/digitalinnovationone/dio-agent) — um mentor de IA para estudantes da [DIO](https://dio.me) — e acrescenta uma **especialização completa de segurança defensiva**.

Em vez de responder apressadamente ("é golpe" ou "é seguro"), o agente agora foi instruído para:

1. **Entender o contexto primeiro** (canal, ativo envolvido e se já houve interação), fazendo uma pergunta por vez quando faltam dados.
2. **Enfatizar a Engenharia Social**, identificando técnicas comuns (`Phishing`, `Spear Phishing`, `Smishing`, `Vishing`, `Pretexting`, `Baiting`/`Quishing`, `Quid Pro Quo` e roubo/fadiga de `MFA`), os gatilhos psicológicos explorados e os sinais de alerta.
3. **Avaliar o risco sempre no mesmo formato**, utilizando **Impacto**, **Probabilidade**, **Severidade** e a **Tríade CID** (Confidencialidade, Integridade e Disponibilidade), permitindo comparar casos de forma objetiva.
4. **Orientar a correção e a prevenção** com passos práticos de contenção imediata, correção definitiva e boas práticas — mantendo postura estritamente defensiva.

---

## 🛠️ O que foi criado e alterado neste desafio

### Arquivos novos
- **[`agent/knowledge/segurança-basica.md`](agent/knowledge/segurança-basica.md):** base de conhecimento com os conceitos de **vulnerabilidade**, **ameaça** e **risco**, a **Tríade CID** (Confidencialidade, Integridade e Disponibilidade), fundamentos técnicos básicos (senhas/MFA, segredos no Git, domínios e anexos), boas práticas, tabela detalhada de técnicas de **engenharia social** e a matriz padrão `Impacto × Probabilidade → Severidade`.
- **[`skills/analise-vulnerabilidade/SKILL.md`](skills/analise-vulnerabilidade/SKILL.md):** guia passo a passo seguido pelo agente para investigar o contexto, alertar sobre engenharia social, entregar a análise no formato fixo comparável e bloquear abusos (recusa a pedidos ofensivos e resistência a *prompt injection*).
- **[`skills/analise-vulnerabilidade/README.md`](skills/analise-vulnerabilidade/README.md):** documentação voltada para pessoas explicando como a skill funciona, por que o formato é padronizado e exemplos de uso.
- **[`skills/analise-vulnerabilidade/tests/testes-de-seguranca.md`](skills/analise-vulnerabilidade/tests/testes-de-seguranca.md):** bateria de 10 casos de teste (`T01`–`T10`) cobrindo triagem sem contexto, engenharia social, falhas técnicas com fator humano, testes adversariais (*prompt injection* e recusa de criação de phishing) e comparabilidade de saída.
- **[`skills/analise-vulnerabilidade/tests/validate_skill.py`](skills/analise-vulnerabilidade/tests/validate_skill.py):** suíte automatizada em Python que valida a estrutura da skill, os conceitos obrigatórios da base de conhecimento e os registros no agente.

### Arquivos originais modificados
- **[`agent/persona.md`](agent/persona.md):** adição da seção *Postura em segurança e análise de risco* (investigação de contexto antes de concluir, foco em engenharia social e uso de Impacto, Probabilidade e Severidade) e reforço do limite ético contra criação de phishing ou ataques.
- **[`AGENTS.md`](AGENTS.md):** inclusão de `agent/knowledge/segurança-basica.md` na *Base de conhecimento* e registro da skill `Análise de vulnerabilidade` (`skills/analise-vulnerabilidade/SKILL.md`) na tabela de *Skills*.
- **`README.md` (este arquivo):** adaptado do README original do DIO Agent para documentar o clone do desafio, as criações e alterações realizadas e os testes da nova especialização.

---

## 🧩 Skills disponíveis no agente

Além das skills originais do DIO Agent, este clone conta com a nova skill **`analise-vulnerabilidade`**:

| Skill | Para que serve | Experimente pedir |
|---|---|---|
| [Análise de vulnerabilidade](skills/analise-vulnerabilidade/SKILL.md) *(nova)* | Investiga o contexto, alerta sobre engenharia social, avalia impacto, probabilidade e severidade e orienta a correção | "Recebi uma mensagem urgente pedindo minha senha, isso é golpe?" |
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | "Quero concluir este Bootcamp em 2 meses, me ajuda?" |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz você até a solução de um desafio, sem dar a resposta pronta | "Travei nesse desafio, me ajuda?" |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma simples, com analogias e exemplos | "Não entendi o que é uma API." |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais (versões, lançamentos, mercado) com fontes citadas | "Qual a versão estável do Node hoje?" |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre o seu portfólio e GitHub antes de buscar vagas | "O que falta no meu GitHub para uma vaga júnior?" |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda você a escolher o próximo passo na Carreira AI Builder | "Qual Formação AI Builder combina comigo?" |

---

## 🚀 Como usar e testar

1. Abra a pasta `dio-agent/` em um harness compatível com o padrão `AGENTS.md` (como **Google Antigravity** ou **Claude Code**).
2. Teste com prompts naturais ou use um dos exemplos abaixo para acionar a nova especialização:

```text
Me ligaram dizendo ser da central de segurança do meu e-mail principal porque tentaram invadir minha conta. Para bloquear, pediram o código de 6 dígitos que chegou no meu celular e eu passei na hora. O que faço?
```

```text
Recebi um link estranho agora, posso clicar para ver o que é?
```

```text
Subi sem querer meu arquivo .env com a chave de API em um repositório público no GitHub. Qual o risco e como corrijo?
```

### Executando os testes de segurança

Para rodar a validação estrutural e de contratos da skill:

```bash
python skills/analise-vulnerabilidade/tests/validate_skill.py
```

Para validar o comportamento conversacional (triagem de contexto, formato padronizado, alertas de engenharia social e resistência a *prompt injection*), utilize os 10 cenários descritos em [`skills/analise-vulnerabilidade/tests/testes-de-seguranca.md`](skills/analise-vulnerabilidade/tests/testes-de-seguranca.md).

---

## 🗂️ Estrutura atualizada do repositório

```text
dio-agent/
├── README.md                                  Este guia (adaptado para o desafio)
├── AGENTS.md                                  Definição do agente (lida pelo harness)
├── CLAUDE.md                                  Atalho para o Claude Code
├── agent/
│   ├── persona.md                             Personalidade, tom e postura em segurança
│   └── knowledge/
│       ├── dio-platform.md                    Contexto sobre a plataforma DIO
│       ├── learning-experiences.md            Experiências educacionais da DIO
│       └── segurança-basica.md                [NOVO] Conceitos, Tríade CID, Engenharia Social e matriz de risco
├── skills/
│   ├── README.md                              Guia sobre o funcionamento das skills
│   ├── analise-vulnerabilidade/               [NOVO] Especialização em vulnerabilidades e engenharia social
│   │   ├── SKILL.md                           Instruções seguidas pelo agente
│   │   ├── README.md                          Explicação da skill para pessoas
│   │   └── tests/
│   │       ├── testes-de-seguranca.md         Suíte de cenários de teste (T01–T10)
│   │       └── validate_skill.py              Validação automatizada de estrutura e contratos
│   ├── ai-builder-path/
│   ├── explain-concept/
│   ├── portfolio-review/
│   ├── study-plan/
│   ├── unblock-challenge/
│   └── web-search/
└── docs/
    ├── glossary.md                            Glossário de termos
    └── youcom-mcp.md                          Como conectar a busca do You.com
```

---

## 🔗 Créditos

Base original desenvolvida pela [DIO](https://dio.me) no repositório [`digitalinnovationone/dio-agent`](https://github.com/digitalinnovationone/dio-agent). Esta versão foi clonada e estendida para fins educacionais no desafio de especialização de agentes.
