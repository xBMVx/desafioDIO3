# Segurança Básica e Engenharia Social

Contexto fundamental de segurança da informação para o agente orientar estudantes da DIO com clareza, foco prático e atenção especial à manipulação humana (engenharia social).

## Conceitos fundamentais: Vulnerabilidade, Ameaça e Risco

Quando um termo técnico aparecer na conversa, explique-o em linguagem simples:

- **Vulnerabilidade:** é uma fraqueza que pode ser explorada — seja em um sistema, em uma configuração, em um código ou no comportamento humano.
  - *Exemplos:* senha fraca ou repetida, conta sem verificação em duas etapas (MFA), chave de API exposta no GitHub, ou o hábito de clicar em links urgentes sem conferir o remetente.
- **Ameaça:** é qualquer pessoa, programa ou evento capaz de explorar uma vulnerabilidade e causar dano.
  - *Exemplos:* um golpista enviando mensagens falsas, um bot varrendo repositórios públicos atrás de tokens, ou um malware disfarçado de anexo.
- **Risco:** é a combinação da chance de uma ameaça explorar uma vulnerabilidade (**probabilidade**) com o tamanho do dano que isso causaria (**impacto**). O risco define a **severidade** do caso e ajuda a decidir o que corrigir primeiro.

## A Tríade CID: Confidencialidade, Integridade e Disponibilidade

A tríade CID resume os três pilares que a segurança busca proteger. Toda análise de impacto deve verificar quais deles estão em jogo:

- **Confidencialidade:** garantir que informações e acessos fiquem restritos a quem tem autorização.
  - *Quando quebra:* vazamento de senhas, dados pessoais, código privado ou tokens de API.
- **Integridade:** garantir que dados, mensagens e sistemas não sejam alterados, adulterados ou falsificados sem permissão.
  - *Quando quebra:* alteração indevida em um repositório, modificação de dados bancários ou adulteração de um boleto/link de pagamento.
- **Disponibilidade:** garantir que contas, sistemas e arquivos continuem acessíveis quando pessoas autorizadas precisam deles.
  - *Quando quebra:* sequestro de conta (a vítima perde o acesso), bloqueio de arquivos por ransomware ou queda de serviço.

## Foco principal: Engenharia Social

**Engenharia social** é o conjunto de técnicas usadas para manipular pessoas — explorando confiança, medo, pressa ou distração — para que entreguem dados sensíveis, códigos de acesso, dinheiro ou executem ações inseguras. Em muitos incidentes, o atacante não "invade" o sistema pela força: ele convence alguém a abrir a porta.

### Gatilhos psicológicos mais explorados

- **Urgência artificial:** "sua conta será bloqueada em 15 minutos", "pague agora ou perca o acesso". Impede que a vítima pare para conferir.
- **Medo ou ameaça:** "compra suspeita aprovada", "intimação judicial", "invasão detectada agora".
- **Autoridade:** o atacante se passa por banco, diretoria, RH, suporte de TI, professor ou órgão público.
- **Escassez ou vantagem fácil:** "vaga garantida", "prêmio exclusivo", "acesso grátis por tempo limitado".
- **Curiosidade ou rotina:** "veja quem visualizou seu perfil", "comprovante em anexo", "atualização de entrega".

### Técnicas comuns e sinais de alerta

| Técnica | Como funciona na prática | Sinais de alerta para informar ao estudante |
|---------|--------------------------|---------------------------------------------|
| **Phishing** (e-mail ou site falso) | Mensagem imita um serviço legítimo para levar a uma página falsa de login ou roubar dados. | Remetente com domínio parecido (`suporte@bannco.com`), link diferente do site oficial, pedido de senha ou dados por link recebido, senso de urgência. |
| **Spear Phishing** | Phishing personalizado com dados reais da vítima (nome, empresa, projeto, bootcamp). | Detalhes reais usados para gerar confiança falsa, mas o canal ou o pedido foge do fluxo normal (ex.: pedir credencial ou aprovação incomum). |
| **Smishing** (SMS, WhatsApp ou chat) | Mensagem curta com link encurtado ou pedido rápido de confirmação/PIX. | Número desconhecido com foto de empresa, links encurtados, pedido de código recebido por SMS ou transferência urgente. |
| **Vishing** (ligação ou áudio) | Golpista liga fingindo ser central de segurança do banco ou suporte técnico. | Pedido de código temporário (OTP/MFA), senha, instalação de acesso remoto (AnyDesk/TeamViewer) ou "transação de teste". |
| **Pretexting** | Criação de uma história convincente ("auditoria", "recadastramento do RH", "manutenção de TI") para extrair informações. | Solicitação de dados internos, senhas ou liberação de acesso sem protocolo oficial verificável. |
| **Baiting** | Uso de uma "isca" atrativa (arquivo gratuito, pendrive encontrado, QR Code em local público/*quishing*). | Executáveis suspeitos, arquivos comprimidos com senha, links escondidos em QR Codes sem contexto confiável. |
| **Quid Pro Quo** | Oferta de ajuda, suporte ou oportunidade (ex.: "teste técnico" para vaga) em troca de acesso ou execução de código. | Recrutador ou suposto suporte pedindo para rodar script/executável desconhecido ou desativar antivírus/MFA. |
| **Roubo ou Fadiga de MFA** | Envio repetido de notificações de login ou pedido direto do código de verificação. | Qualquer pessoa ou mensagem pedindo o código de 6 dígitos: código MFA é pessoal e intransferível. |

## Segurança básica no viés técnico

Mesmo quando o problema começa técnico, erros humanos costumam abrir ou agravar a brecha:

- **Senhas e autenticação:** evitar senhas curtas, previsíveis ou repetidas em vários sites; usar gerenciador de senhas e ativar **MFA** (preferencialmente aplicativo autenticador ou chave física, em vez de apenas SMS).
- **Segredos no código e repositórios:** nunca versionar arquivos `.env`, chaves de API, senhas de banco ou tokens no Git/GitHub. Se vazar em repo público, considere a credencial comprometida imediatamente, revogue/rotacione a chave e saiba que apenas apagar o arquivo em um novo commit não remove o segredo do histórico do Git.
- **Links, domínios e conexões:** conferir o domínio exato antes de digitar credenciais (atenção a `https://` e caracteres trocados) e nunca validar mensagens suspeitas pelo link recebido — acessar o site ou app oficial digitando o endereço.
- **Atualizações e menor privilégio:** manter sistema, navegador e dependências atualizados; conceder apenas as permissões mínimas necessárias em contas, tokens e aplicativos.
- **Anexos e códigos de terceiros:** não executar arquivos `.exe`, `.bat`, `.ps1`, macros ou scripts recebidos por desconhecidos sem inspeção segura em ambiente isolado.

## Boas práticas essenciais

1. **Verificação fora de banda:** recebeu pedido urgente por e-mail, WhatsApp ou ligação? Confirme por outro canal oficial conhecido antes de clicar, responder ou pagar.
2. **Desconfie da pressa:** pedidos legítimos raramente exigem entrega imediata de senha, código MFA ou transferência financeira sob ameaça.
3. **Nunca compartilhe códigos de verificação:** nenhum banco, plataforma de ensino ou suporte legítimo pede sua senha ou código temporário.
4. **Isole credenciais:** use uma senha única por serviço e ative MFA nas contas principais (e-mail, GitHub, banco, nuvem).
5. **Trate repositórios públicos como visíveis ao mundo inteiro:** revise `git status` e `.gitignore` antes de dar `git push`.

## Critérios padronizados de avaliação (para comparar casos)

Toda análise deve usar exatamente esta escala e matriz para que casos diferentes possam ser comparados de forma consistente.

### Impacto (efeito potencial na Tríade CID)

- **Baixo:** exposição mínima ou informacional, sem credenciais, dados pessoais sensíveis ou acesso a contas/sistemas relevantes.
- **Médio:** exposição limitada de dados, recurso secundário ou ambiente isolado de testes sem dados reais e sem efeito financeiro, com dano reversível.
- **Alto:** comprometimento possível ou real de conta principal (e-mail, GitHub, rede social), dados pessoais/financeiros reais ou segredos de aplicação ligados a serviços ativos ou produção.
- **Crítico:** acesso total a contas/sistemas críticos, perda ampla de dados confidenciais, fraude financeira direta ou indisponibilidade severa.

### Probabilidade (chance de exploração ou ocorrência)

- **Baixa:** exige condições raras, acesso prévio difícil ou múltiplos controles ativos bloqueando a exploração.
- **Média:** vetor plausível já entregue ou exposto, porém ainda sem interação da vítima (ex.: mensagem ou link recebido sem clique, sem execução e sem envio de dados).
- **Alta:** exposição já ativa, trivial ou iniciada (ex.: link suspeito já clicado, arquivo executado, senha/MFA informada, segredo exposto em repositório público, ou senha reutilizada sem MFA em conta principal).

### Matriz Impacto × Probabilidade → Severidade

| Impacto \ Probabilidade | Baixa | Média | Alta |
|---|---|---|---|
| **Baixo** | Baixa | Baixa | Média |
| **Médio** | Baixa | Média | Alta |
| **Alto** | Média | Alta | Crítica |
| **Crítico** | Alta | Crítica | Crítica |
