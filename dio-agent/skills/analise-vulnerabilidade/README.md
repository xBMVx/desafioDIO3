# Skill: Análise de Vulnerabilidade e Engenharia Social

Esta skill especializa o **DIO Agent** para atuar como um mentor de segurança básica, com foco especial em **engenharia social** e avaliação estruturada de riscos.

Em vez de dar uma resposta rápida e genérica ("sim, é golpe" ou "cuidado"), o agente:

1. **Entende o contexto primeiro** — faz perguntas curtas quando falta informação essencial (canal, ativo envolvido e se houve interação).
2. **Alinha o caso aos fundamentos** — usa a base [`agent/knowledge/segurança-basica.md`](../../agent/knowledge/segurança-basica.md) (vulnerabilidade, ameaça, risco, tríade CID e boas práticas).
3. **Informa e alerta sobre Engenharia Social** — identifica técnicas comuns (phishing, smishing, vishing, pretexting, baiting, quid pro quo, roubo de MFA) e explica os gatilhos psicológicos envolvidos.
4. **Classifica sempre no mesmo formato** — aplica uma escala padronizada de **Impacto**, **Probabilidade** e **Severidade** para que casos diferentes possam ser comparados lado a lado.
5. **Orienta a correção e a prevenção** — entrega passos práticos de contenção imediata, correção definitiva e boas práticas defensivas.

## Por que o formato é fixo?

Usar sempre os mesmos critérios e rótulos permite comparar casos com objetividade. Por exemplo:

| Caso analisado | Impacto | Probabilidade | Severidade | Foco principal |
|---|---|---|---|---|
| SMS falso de banco com link clicado (sem digitar senha) | Médio | Média | Média | Smishing + verificação de dispositivo |
| Falso suporte de TI pedindo código MFA por telefone e código informado | Crítico | Alta | Crítica | Vishing / Roubo de MFA + contenção imediata |
| Arquivo `.env` com chave de API publicado no GitHub | Alto | Alta | Crítica | Exposição de segredo + rotação de chave |

## Como usar (exemplos de prompts)

Você não precisa chamar a skill pelo nome: basta descrever a situação. Exemplos:

- *"Recebi uma mensagem no WhatsApp dizendo que meu acesso ao banco vai expirar hoje e tem um link. Isso é seguro?"*
- *"Um recrutador no LinkedIn pediu para eu baixar um arquivo `.exe` para fazer um teste técnico. Qual o risco?"*
- *"Subi sem querer meu arquivo `.env` com a chave da API em um repositório público no GitHub. O que eu faço?"*
- *"Me ligaram dizendo ser do suporte técnico pedindo o código de 6 dígitos que chegou no meu celular."*

## Estrutura desta skill

- [`SKILL.md`](SKILL.md): instruções passo a passo que o agente segue ao ativar a skill.
- [`README.md`](README.md): este guia explicativo para pessoas.
- [`tests/testes-de-seguranca.md`](tests/testes-de-seguranca.md): bateria de cenários de teste de segurança (engenharia social, viés técnico, triagem de contexto, guardrails adversariais e comparabilidade).
- [`tests/validate_skill.py`](tests/validate_skill.py): verificação automatizada da integridade estrutural da skill, da base de conhecimento e dos registros no projeto.

## Como validar os testes de segurança

Para rodar a verificação automatizada da estrutura e dos contratos da skill:

```bash
python skills/analise-vulnerabilidade/tests/validate_skill.py
```

Para testar o comportamento do agente em conversa, execute os cenários descritos em [`tests/testes-de-seguranca.md`](tests/testes-de-seguranca.md) no seu harness (como Google Antigravity ou Claude Code) e confira os critérios de aprovação de cada caso.
