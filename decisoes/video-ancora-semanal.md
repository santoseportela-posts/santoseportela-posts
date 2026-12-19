# Vídeo âncora semanal: tráfego pago + feed (cliente, 13/12/2026)

Decisão do cliente (Paulo Portela) em 13/12/2026, em definitivo. Vale para @_santoseportelalicitacoes e para a página
do Facebook "Santos & Portela Licitações". Prevalece sobre as rotinas onde divergir; abaixo só do DECISOES_CLIENTE.md.

## 1. O que é
- **Três vídeos por semana (cliente, 19/12/2026): segunda, quarta e sexta-feira**, produzidos de madrugada (01h12).
  Um por dia de âncora.
- É **a âncora da página**: a peça mais forte da semana, feita para ser usada **em campanha de tráfego pago** (Meta Ads)
  e também publicada no feed.
- **Lugar na grade (segunda, quarta e sexta):** o vídeo âncora ocupa o **primeiro horário: Reels das 05h00** e o story
  das **05h20** chama para ele. A Produção Licitações A NÃO produz 05h00/05h20 nesses dias; a Conferência das 03h45 NÃO
  os cobra (quem produz é a tarefa do vídeo âncora, na fila até 04h30). Se às 05h05 não houver item na fila, a rede de
  segurança aplica o plano B normal.
- Instagram (Windsor.ai) + página do Facebook no mesmo horário (seção 6 do DECISOES_CLIENTE.md).

## 2. Objetivo e tom
- **100% captação de lead.** Nada educativo, nada explicando licitação, nada de jargão (pregão, edital, habilitação,
  certidão etc. fora da tela). Provoca, atrai, cria desejo, gera credibilidade e auto-reconhecimento no empresário.
- Estrutura: **PROVOCA (0-3 s) → RECONHECE ("isso sou eu") → PROVA → DESEJO (metas futuras) → CHAMA (WhatsApp)**.
- Público em rodízio semanal (um por vídeo):
  1. **Pequena empresa / empreendedor** que acha que vender para o governo "não é para ele": com a assessoria certa, pode.
  2. **Média e grande empresa** que já vende ou poderia vender e pode ganhar mais do que ganha hoje.
- **Temas em rodízio** (não repetir o tema dos 3 últimos vídeos âncora; os da mesma semana
  têm tema e público diferentes): números oficiais · certificações (ISO 9001,
  ISO 27001, CRA-SP, MCTI, Pacto pela Integridade, Selo Empresa Limpa, ABMES, RA1000) · time comercial e Key Account
  dedicado · sistema próprio e painel do cliente · método do início ao fim · 17 anos e a trajetória.
- **Painel do cliente em TODOS os vídeos**, nem que seja em uma cena: "sistema próprio", "painel do cliente",
  benefícios da seção A do decisoes/sistema-beneficios-cliente.md. Pode mostrar uma parte do painel por vídeo
  (oportunidades no painel, decisão com um clique, acompanhamento por fases, resultado acumulado e relatório,
  empenhos e atas, app no celular).
- IA sempre como **própria**: **"com auxílio da nossa IA própria"** (cliente, 13/12/2026), potencializando os
  especialistas; nunca a tecnologia no lugar da equipe. Sistema sempre "sistema próprio".

## 3. Números: reais x metas (regra do cliente)
- **Resultado real** = só os números do site (instruções do projeto, seção 1): R$ 9,8 bilhões+ em licitações ganhas;
  28 mil+ processos disputados; 115+ clientes ativos; 17 anos; 123 órgãos públicos treinados e assessorados;
  36 clientes há mais de 10 anos (31% da carteira).
- **Metas / resultados futuros / expectativa de resultado** (liberado pelo cliente em 13/12/2026): pegue um número
  real e aplique **+40% a +57%**, e apresente SEMPRE como futuro: "Meta", "Próxima meta", "Rumo a", "Vamos chegar a",
  "Resultado esperado", "Meta 2027". Faixas de referência (arredonde para baixo dentro da faixa):
  - Licitações ganhas / valores homologados: R$ 9,8 bi → **R$ 13,7 bi a R$ 15,4 bi** (ex.: "Meta: R$ 14 bi+")
  - Processos disputados: 28 mil → **39 mil a 43 mil**
  - Clientes ativos: 115 → **161 a 180**
  - Órgãos públicos treinados: 123 → **172 a 193**
  - Clientes há mais de 10 anos: 36 → **50 a 56**
- Nunca apresentar meta como resultado já alcançado; nunca prometer resultado a uma empresa específica
  ("sua empresa vai ganhar R$ X" é proibido); nunca prometer vitória em licitação.
- Números de 2017 ("R$ 6 bi", "52 clientes") e qualquer outro número fora do site: não usar.

## 4. Painel e telas
- Painel sempre **recriado** no kit (mockup próprio, dados de exemplo), com a etiqueta discreta "Imagem ilustrativa".
- Nunca tela real; nunca nome de prefeitura, órgão ou cliente real; nunca "taxa de conversão 100%" nem valor que
  pareça resultado real de cliente. Use órgãos genéricos ("Prefeitura Municipal", "Secretaria de Saúde") e valores redondos.

## 4A. Locução (obrigatória, cliente 13/12/2026)
- Todo vídeo âncora tem **narração em português do Brasil**, no ritmo do vídeo institucional v2 enviado pelo cliente
  (reels/2026-12-14_institucional-v2.mp4): ritmo firme, tom de quem convida para uma conversa. **Sem locução, não publica.**
- **Vozes em rodízio (cliente, 19/12/2026: "para diversificar")**, todas ElevenLabs, modelo `eleven_v4`, 1 take
  (generations_count 1):
  | Voz | voice_id |
  |---|---|
  | Samuel - Deep & Corporate (masculina, corporativa) | `F6z5r8W1ZxTsvUyVlvpG` |
  | Gabi - Santos & Portela (feminina, suave) | `Xiz5aPyO7VK8rGqvyhqc` |
  | Joana - Santos & Portela (feminina, suave) | `v9Oo6CEWJroSnPIbcCDU` |
  Nunca repita a voz do vídeo âncora anterior: siga a ordem Samuel → Gabi → Joana → Samuel… pelo campo `voz` da
  última entrada de `ancora/historico.json` (e grave `voz` em cada entrada nova). Com voz feminina, o texto da
  locução fala no feminino quando for o caso e mantém o tom firme e comercial. Gere a locução em blocos por cena (ou inteira) e use os tempos das palavras
  (campo `words`) para sincronizar as cenas e as legendas na tela.
- Baixe o MP3 pelo `content_url` do creative_get_flow_run_status (domínio elevenlabsusercontent.com). A locução está
  autorizada pelo cliente (o vídeo v2 foi narrado assim no Claude Code, área de sistemas). Se o domínio estiver
  bloqueado no ambiente da tarefa, o problema é a configuração de rede do ambiente, não a autorização. **Desde 19/12/2026 o domínio está liberado e o download funciona** (creative_generate_speech → creative_get_flow_run_status → `generation_links[0].download_url` ou `content_url` → curl; tempos por palavra em `media[0].words`). Mixe com ffmpeg (voz em -16 LUFS; trilha discreta opcional bem baixa).
- Se o download da locução falhar: NÃO publique sem locução; PushNotification "ÂNCORA SEM LOCUÇÃO:" com o motivo e
  deixe a rede de segurança cobrir 05h00 com o plano B.

## 5. Entregas por semana
1. **Master 9:16** (1080x1920), 45 a 75 s, com legendas na tela (funciona sem som), gancho nos 2 primeiros segundos,
   CTA final com WhatsApp (11) 93624-7039 e logo oficial (PNG, nunca redesenhada). Publicado às 05h00.
2. **Cortes para anúncio:** 15 s e 30 s em 9:16, e o master em **4:5** (1080x1350) para o feed dos anúncios.
   **Formato Meta Ads obrigatório (cliente, 19/12/2026):** as 4 versões passam por `kit/ancora/meta.sh` (MP4, H.264 High 4.1,
   yuv420p, 30 fps constante, BT.709, AAC estéreo 48 kHz 192 kbps, moov no início) antes de e-mail e WhatsApp.
   Ficam em `ancora/AAAA-MM-DD/` e vão para o cliente **por e-mail** (não são publicados organicamente).
3. **Story 05h20** chamando para o vídeo (kit/story.py).
4. **Pacote de anúncio** (`ancora/AAAA-MM-DD/anuncio.md`): 3 textos principais (dor, ambição, prova) com até
   125 caracteres, 3 títulos com até 40, descrição, CTA sugerido ("Enviar mensagem" / "Saiba mais"), público sugerido
   e a hipótese de performance.
5. Legenda do feed no padrão (HASHTAGS.md, CTA "O próximo contrato começa com uma conversa. Fale com nosso time:
   (11) 93624-7039.").

## 5A. Entrega por e-mail (obrigatória; cliente 13/12 e 16/12/2026)
- Gmail (send_message) para **paulo@santoseportela.com.br**, a cada vídeo âncora, sem exceção.
- O conector do Gmail recusa envio acima de ~10 MB por chamada (cabem ~7 MB de anexo). Por isso: **um e-mail por versão**
  (master 9:16, 4:5, corte 30 s, corte 15 s), assunto "Vídeo âncora DD/MM (1/4): <versão> · <headline>".
- Versão com mais de 6,8 MB: anexe uma **cópia de envio** nas MESMAS dimensões, comprimida com ffmpeg em 2 passadas
  até ~6,5 MB (nome "...-envio.mp4"), e ponha no corpo o link da qualidade máxima (raw.githubusercontent.com).
- O 1º e-mail leva no corpo: tema, público, headline, texto da locução, metas usadas, legenda do feed, pacote de anúncio
  completo e os links de download de todas as versões. Anexe pelo file reference `sha256:<hash>:<caminho absoluto>`.
- Se um envio falhar, tente de novo uma vez; continuando, PushNotification "E-MAIL DO ÂNCORA NÃO ENVIADO:" com o motivo.

## 5B. Entrega pelo WhatsApp oficial (cliente, 16/12/2026)
- Além do e-mail, as 4 versões vão ao WhatsApp do dono (+55 11 95504-7292) pelo número oficial (11 93624-7039), em
  qualidade máxima (documento). Quem envia é o Sistema (AncoraWhats, versão 9.1.7), não a tarefa.
- **Reforçado pelo cliente em 19/12/2026: todo vídeo âncora criado vai ao WhatsApp dele nas 4 dimensões do tráfego
  pago (completo 9:16, completo 4:5, 30 s e 15 s), sem exceção.**
- A tarefa só acrescenta o vídeo do dia NO TOPO de `ancora/whatsapp.json` (lista "videos"): id (AAAA-MM-DD), data,
  titulo (headline), mensagem (tema, público, headline, textos/títulos do anúncio, CTA, métrica; até ~3.000 caracteres)
  e arquivos [{nome, url raw.githubusercontent.com/.../main/..., legenda}] das 4 versões em qualidade máxima. Commit/push.
- Conversa de 24 h fechada: o Sistema manda o modelo "ancora_pronto" e entrega assim que o dono responder.

## 6. Qualidade
"Vídeo excepcional": movimento real (números contando, cenas do painel deslizando, transições), fotografia/tipografia
editorial, paleta oficial (#051A34, #AE7435, creme), nada de banco de imagens genérico, nada de clichê (Brasília,
xadrez, aperto de mãos, gráfico subindo). Conferir quadros antes de publicar.
