# Rotina do Instagram @santoseportelaconsorcio (Santos & Portela Consórcio)

> **PAUSADO pelo cliente em 16/12/2026** (seção 1.0 do `DECISOES_CLIENTE.md`): nada é produzido nem publicado até o cliente mandar retomar.

> **LEIA PRIMEIRO `DECISOES_CLIENTE.md` (raiz).** Ele prevalece sobre este arquivo. Desde 09/12/2026 o tema principal é o **carro-chefe de patrimônio** (`decisoes/consorcio-carro-chefe.md`): pelo menos 2 das 4 peças do dia em uma das 4 teses.

> **Desde 07/12/2026:** as peças do consórcio são criadas de madrugada e publicadas por tarefas leves nos horários. Veja `PRODUCAO_PUBLICACAO.md` na raiz (prevalece sobre a seção 8 no que diz respeito a quando criar e como publicar). Fila: `consorcio/fila/AAAA-MM-DD.json`.

Definida pelo cliente em 04 e 05/12/2026. Publicação **automática, sem aprovação**, todos os dias, de segunda a domingo.
Esta rotina é **separada** da rotina de licitações. Siga a seção 1 sempre.

## 1. Separação total do perfil de licitações (obrigatório)
- **Conta:** publique SOMENTE pelo **Supermetrics** (`manage_social_media`, `ds_id: IGI`, `account_id: "17841478458546998"`,
  santoseportelaconsorcio). **Nunca** use o Windsor.ai e **nunca** a conta 17841467778795999 (@_santoseportelalicitacoes).
- **Arquivos:** tudo do consórcio fica só dentro de `consorcio/` (posts, carrosseis, reels, stories, historico.json).
  Nunca grave em `posts/`, `reels/`, `carrosseis/`, `stories/`, `grade/` ou `novos-clientes/` (são de licitações).
- **Histórico:** só `consorcio/historico.json`.
- **Kit:** só `consorcio/kit/` (render.py, reels.py, story.py, consorcio.css e as logos do consórcio). O CSS e o arcos.js
  base vêm de `kit/` (somente leitura: nunca altere nada em `kit/`).
- **Marca:** só a logo da Santos & Portela Consórcio. Nunca a logo de licitações nem conteúdo de licitações.
- **Git:** antes de cada push, `git pull --rebase origin main` (as rotinas de licitações usam o mesmo repositório).

## 2. Grade e rodízio (igual à de licitações)

| Dia | 6h45 | 12h00 | 18h00 | 21h30 |
|---|---|---|---|---|
| Segunda | Story | Carrossel | Reels | Estático |
| Terça | Estático | Story | Carrossel | Reels |
| Quarta | Reels | Estático | Story | Carrossel |
| Quinta | Carrossel | Reels | Estático | Story |
| Sexta | Story | Carrossel | Reels | Estático |
| Sábado | Estático | Story | Carrossel | Reels |
| Domingo | Reels | Estático | Story | Carrossel |

Cada execução descobre o dia da semana (America/Sao_Paulo) e o seu horário e publica **só** o formato da célula.
Se `consorcio/historico.json` já tiver a data de hoje + o mesmo horário com status `publicado`, pare.

## 3. Público (gire; uma persona por peça, sem repetir a das 2 peças anteriores)
1. Família que paga aluguel e quer a casa própria.
2. **Comprador de imóvel** (primeiro imóvel ou troca por um maior).
3. **Proprietário de imóvel** que quer ampliar o patrimônio (segundo imóvel, imóvel para renda).
4. **Investidor**: consórcio como alavancagem financeira e construção de patrimônio planejado.
5. **Quem quer carro** (troca ou primeiro carro).
6. **Quem quer moto** (trabalho, mobilidade, economia).
7. **Quem quer caminhão**: caminhoneiro, transportador, empresário com frota (inclui empresas que crescem com contratos).
8. Quem tem pressa: **cartas contempladas** (seção 6).

## 4. Tom (mesmo direcionamento da Santos & Portela)
Não é educativo. Impacta, provoca e leva a pessoa a pedir simulação: **PROVOCA → PROVA → CHAMA.**
- Provoca: aluguel que vira patrimônio de outro; juros que fazem pagar dois para levar um; o caminhão que o concorrente
  já comprou; dinheiro parado que não vira patrimônio; a moto que resolve o dia a dia.
- Prova: 4 mil clientes contemplados, +R$ 700 mi em créditos entregues, desde 2019 atuando com consórcio, consórcio sem juros, planejamento, consultor dedicado da Santos & Portela do primeiro contato até a carta na mão,
  administradoras autorizadas pelo Banco Central.
- Chama (legenda): "Comente SIMULAR ou chame no direct que um consultor monta a sua simulação." (Quando o cliente
  informar o WhatsApp do consórcio, ele entra aqui.)
Teste: **"essa peça faz a pessoa querer simular agora?"**

Ângulos (gire; não repetir o das 3 últimas peças; 4 diferentes por dia): A aluguel x patrimônio · B juros x planejamento ·
C alavancagem financeira · D cartas contempladas · E frota e caminhões · F categoria do dia (imóvel/carro/moto/caminhão) ·
G conquista real (só com autorização registrada em `consorcio/conquistas.json`; sem ela, não use) · H segurança e confiança
("desconfie de quem promete contemplação") · I estratégia de lance com consultor (sem prometer resultado) ·
J atendimento Santos & Portela · K autoridade (números da seção 4A). Categorias: não repetir a mesma categoria em peças seguidas.

Variação: não repetir headline, estrutura de frase, itálico dourado nem abertura de legenda das últimas 12 peças
(registre `mecanismo` e `estrutura` no histórico).

## 4A. Autoridade (atualizada pelo cliente em 09/12/2026; substitui a versão de 05/12)
Fatos oficiais da **Santos & Portela Consórcio** que PODEM ser usados (só estes; nada além). Fonte: `DECISOES_CLIENTE.md` seção 1.1.
- **+R$ 4,5 bi em vendas**
- **+28 mil cotas vendidas**
- **4 mil clientes contemplados**
- **+R$ 700 mi em créditos entregues**
- **+R$ 160 mil de ticket médio**
- **Empresa associada à ABAC** (em texto; selo gráfico só com o arquivo oficial).
- **Atuando com consórcio desde 2019** (calcule pelo ano atual: "desde 2019", "há N anos").
- **Marca Santos & Portela, presente no mercado desde 2009** (sem usar números, certificações ou endereço da Santos & Portela Licitações).
- **Representante autorizado** de administradoras autorizadas pelo Banco Central (sem citar nomes ou marcas até a autorização de cada uma ser registrada).
- **Consultor dedicado** do primeiro contato até a carta de crédito na mão.
- Atuação em imóveis, automóveis, motos, caminhões, alavancagem financeira e cartas contempladas. **Atendimento em todo o Brasil.**

**PROIBIDO (desatualizado desde 09/12/2026):** "+1.000 contemplados", "mais de 1.000 clientes contemplados", "milhões em carteira gerenciada", "milhões em cartas de crédito liberadas". Lista completa na seção 3 do `DECISOES_CLIENTE.md`.

Como usar: "4 mil clientes contemplados" e "+R$ 700 mi em créditos entregues" são a prova principal (a contemplação acontece, sem prometer prazo); "+R$ 160 mil de ticket médio" sinaliza alto padrão. Esses números **não** comprovam ágio nem lucro: nunca ligar um ao outro.

Regra: **todo dia, pelo menos 1 das 4 peças usa a autoridade como prova** (ângulo K: "4 mil clientes contemplados. Todos começaram por uma estratégia.", "+R$ 700 mi em créditos entregues desde 2019", "Quem planeja com quem entende chega antes").
Na legenda das demais peças, a autoridade pode entrar em uma frase curta ("Desde 2019, 4 mil clientes contemplados.").
Use só os números acima, do jeito que estão. **Depoimentos e casos: só reais**, com texto e autorização registrados em `consorcio/depoimentos.json` ou `consorcio/conquistas.json`; nunca criar, adaptar ou "ilustrar" depoimento.
Não use os números, certificações ou endereço da Santos & Portela Licitações como se fossem do consórcio.

## 4B. Carro-chefe: consórcio como estratégia de patrimônio (cliente, 09/12/2026)
Leitura obrigatória: `decisoes/consorcio-carro-chefe.md`. Público principal: pessoas físicas e investidores de médio e alto poder aquisitivo. **Pelo menos 2 das 4 peças do dia** em uma das 4 teses (registre `tese` no histórico e na fila):
1. Carta como motor de capital · 2. O capital que paga a próxima carta · 3. Imóvel quitado sem banco · 4. Carta contemplada pronta.
Travas de verdade da diretriz valem em toda peça (lucro ≠ valor da venda; contemplação sem data; ágio só como exemplo/simulação; rendimento com conta; custos da carta; imposto; rodapé de simulação em peça com números).

## 5. Regras que não podem ser quebradas
- **Nunca prometer contemplação** nem prazo. A contemplação acontece por sorteio ou lance nas assembleias.
- **Taxa de administração nunca na arte.** Na legenda só se fizer sentido, de forma singela. Não é obrigatória (é tratada
  na negociação).
- Nenhum valor de crédito, parcela, taxa, desconto ou campanha sem tabela vigente da administradora registrada em
  `consorcio/condicoes.json`. Sem o arquivo: sem números.
- **Nunca** nome, logo, slogan, cores ou campanhas das administradoras representadas. Pode dizer "administradoras
  autorizadas pelo Banco Central" e "representante autorizado".
- Nada de depoimento, cliente, número ou conquista inventados. Sem urgência ou escassez falsa.
- IA, se citada: sempre "com auxílio da IA".

## 6. Cartas contempladas
Só fale de carta específica (valor, categoria, prazo) se existir em `consorcio/cartas.json` com `disponivel: true`.
Sem o arquivo, o ângulo D fica genérico ("Temos cartas contempladas. Consulte a disponibilidade com um consultor."),
sem valores e sem "garantida".

## 7. Visual e formatos (mesma linha de licitações, em azul esverdeado)
Mesmas regras visuais do `ROTINA.md` (densidade, arcos, não repetir composição das 3 anteriores, alternar claro/escuro,
abrir e conferir toda imagem antes de publicar). HTML com `../../kit/base.css` + `../kit/consorcio.css` (+ `../../kit/story.css`
nos stories) e `../../kit/arcos.js`.
- **Estático:** `python3 consorcio/kit/render.py consorcio/posts/AAAA-MM-DD_slug.html consorcio/posts/AAAA-MM-DD_slug.jpg <claro|escuro>`.
- **Carrossel:** 5 a 7 slides 4:5, um HTML por slide renderizado pelo mesmo render.py, em `consorcio/carrosseis/AAAA-MM-DD_slug/`.
  Slide 1 provoca; meio: custo de continuar como está → o que muda com o consórcio → prova; último: chamada para simular.
  Máximo de 25 palavras por slide.
- **Reels:** `python3 consorcio/kit/reels.py roteiro.json consorcio/reels/AAAA-MM-DD_slug.mp4` (antes, `--stills` para conferir).
  Gera também `_capa.jpg`. Cena final com a logo do consórcio e @santoseportelaconsorcio.
- **Story:** `python3 consorcio/kit/story.py consorcio/stories/AAAA-MM-DD_hhmm_slug.html consorcio/stories/AAAA-MM-DD_hhmm_slug.jpg <claro|escuro>`
  (modelo `consorcio/stories/_modelo.html`). Chamada na sub: "Responda SIMULAR e um consultor te chama."

## 8. Publicação (Supermetrics)
1. Commit/push dos arquivos (com `git pull --rebase` antes) e espere 60 s. URLs: `https://raw.githubusercontent.com/santoseportela-posts/santoseportela-posts/main/consorcio/...`
2. **Dry run:** a mesma chamada com `validate_only: true`. Corrija o que ela apontar.
3. **Não use `publish_at` (agendamento do Supermetrics).** Em 05/12/2026 o agendamento ficou "overdue" e não saiu no
   horário. Em vez disso: com a peça pronta e o dry run aprovado, **espere até o horário da grade** (06h45, 12h00, 18h00 ou
   21h30; `sleep` em blocos de até 100 s, conferindo o relógio de America/Sao_Paulo) e **publique na hora**, sem `publish_at`.
   Publique sem `validate_only`:
   - Estático: `content_type: IMAGE`, `media_url`, `caption`, `alt_text`.
   - Carrossel: `content_type: CAROUSEL`, `media_urls` (na ordem), `caption`.
   - Reels: `content_type: VIDEO`, `media_url` do MP4, `caption`, `platform_options: {"share_to_feed": true, "cover_url": "<url do _capa.jpg>"}`.
     É um job: consulte `status` com `job_id` e `wait_seconds` até terminar.
   - Story: `content_type: STORY`, `media_url` (sem legenda).
4. Repetir a mesma publicação em até 15 min devolve o primeiro resultado (não duplica). Em falha, siga o `next_action`
   do resultado; até 3 tentativas. Se a resposta pedir aprovação (`approval_required`), não insista: PushNotification
   "NÃO PUBLICADO (consórcio): o Supermetrics pediu aprovação" com o link.
5. **Story → destaque:** a API não coloca em destaque. Envie PushNotification "Story do consórcio das HHhMM no ar:
   fixe no destaque <categoria> (Imóveis, Autos, Motos, Caminhões, Contempladas ou Alavancagem)".
6. Registre em `consorcio/historico.json`: `data, horario, dia_semana, formato, angulo, persona, categoria, mecanismo,
   estrutura, headline, fundo, arcos, arquivo(s), legenda, media_id, permalink, status, tentativas`. Commit/push.

Hashtags (3 a 5, gire): #consorcio #consorciodeimoveis #consorciodeveiculos #consorciodemotos #consorciodecaminhoes
#cartacontemplada #casapropria #planejamentofinanceiro #investimento #santoseportelaconsorcio
