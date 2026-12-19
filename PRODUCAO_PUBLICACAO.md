# Produção em lote + publicação leve (desde 07/12/2026)

> **CONSÓRCIO PAUSADO (cliente, 16/12/2026, seção 1.0 do DECISOES_CLIENTE.md):** até o cliente mandar retomar, ignore tudo
> o que este arquivo diz do consórcio (produção, `consorcio/fila`, publicação no Instagram e no Facebook, rede de segurança
> e plano B). Fila do consórcio ausente NÃO é falha e não gera alerta.

> **LEIA PRIMEIRO `DECISOES_CLIENTE.md` (raiz): decisões do cliente, acima deste arquivo. Onde divergir, vale ele (a mais recente). Frases da seção 3 dele nunca podem sair.**

Pedido do cliente em 06/12/2026: manter o volume de publicações, mas gastar no máximo cerca de 40% do limite semanal
do Claude (somando sistema, CRM e conversas) e **garantir que toda publicação saia no horário**.
Vale para @_santoseportelalicitacoes (Windsor.ai) e @santoseportelaconsorcio (Supermetrics). As regras de conteúdo,
visual, tom e fatos continuam nas rotinas de cada perfil (ROTINA_GRADE.md e consorcio/ROTINA_CONSORCIO.md);
este arquivo só muda **quando** as peças são criadas e **como** são publicadas.

## 1. Fluxo do dia
1. **Produção (madrugada, modelo forte):** cria TODAS as peças do dia, confere e grava cada uma pronta na fila do dia.
   - 00h20 · Licitações A: janela 05h00/05h20, peça das 12h00, janela 13h00/13h20
     (às segundas, quartas e sextas, 05h00/05h20 são do vídeo âncora: a Produção A não os produz).
   - 01h12, segunda, quarta e sexta · ÂNCORA: 05h00/05h20, na fila até 04h30 (`decisoes/video-ancora-semanal.md`).
   - 01h25 · Licitações B: janela 18h00/18h20, peça das 21h30, janela 22h30/22h50.
   - 02h30 · Consórcio (PAUSADO desde 16/12/2026): 06h45, 12h00, 18h00 e 21h30 (rodízio do consorcio/ROTINA_CONSORCIO.md).
   - 03h45 · Conferência da produção: confere a fila de licitações do dia (consórcio pausado); o que faltar ou estiver com defeito, produz agora.
2. **Publicação (nos horários, modelo leve):** a tarefa do horário só pega a peça pronta na fila, espera o minuto exato
   e publica. Não cria nem altera conteúdo.
3. **Rede de segurança (de hora em hora, :36, das 5h às 23h, modelo leve):** confere tudo que já devia ter saído no dia
   e publica na hora o que faltou (com a peça pronta da fila; se a peça não existir, faz um estático simples, seção 5).

## 2. Filas
- Licitações: `fila/licitacoes/AAAA-MM-DD.json` · Consórcio: `consorcio/fila/AAAA-MM-DD.json` (separadas sempre).
- Cada arquivo é uma lista; um item por publicação:
```json
{ "perfil": "licitacoes", "horario": "05h00", "formato": "reels",
  "arquivos": ["https://raw.githubusercontent.com/santoseportela-posts/santoseportela-posts/main/reels/2026-12-07_x.mp4"],
  "cover_url": "https://raw.githubusercontent.com/.../reels/2026-12-07_x_capa.jpg",
  "legenda": "texto completo da legenda (vazio em story)", "alt_text": "...",
  "headline": "...", "angulo": "A", "conferido": true,
  "status": "pronto", "media_id": "", "permalink": "", "tentativas": 0, "publicado_em": "", "erro": "" }
```
- `formato`: `reels` | `story` | `carrossel` | `estatico`. `arquivos`: URLs públicas (raw.githubusercontent.com, branch main)
  já commitadas; carrossel = várias URLs na ordem; story/estático = 1 URL; reels = 1 MP4 + `cover_url`.
- `status`: `pronto` → `publicando` → `publicado` (ou `falhou` com `erro`).
- A produção só grava `status: "pronto"` com `conferido: true` depois de ABRIR e conferir a imagem/quadros e de
  confirmar que cada URL responde (curl -I com 200 depois do push; espere 60 s após o push).
- **Licitações (desde 08/12/2026):** cada item também precisa de `publico` (dono/CEO/fundador, empreendedor,
  investidor ou contador parceiro) e `teste_publico: "ok"`, depois de passar nos 2 testes da seção 0 do ROTINA_GRADE.md
  (teste do dono e teste do concorrente). A conferência das 03h45 refaz qualquer peça de licitações sem esses campos
  ou que fale com profissional de licitação, use jargão proibido na headline ou abra a headline com "licitação".

## 3. Publicação (tarefa do horário)
Para cada perfil, pegue os itens da fila de hoje cujo `horario` está entre agora e os próximos 10 minutos e com
`status` `pronto`:
0. **Checagem de decisões (DECISOES_CLIENTE.md, seções 3 e 4):** procure as frases desatualizadas em `headline`, `legenda`
   e `alt_text`. Na legenda/alt text: troque pelo texto vigente e siga. Na headline (arte): não publique a arte; faça o
   plano B (seção 5) com fato vigente e publique no horário. Registre em `observacao` e avise o cliente.
1. Marque `publicando` (commit/push com `git pull --rebase` antes).
2. Espere até o minuto exato do `horario` (sleep em blocos de até 100 s, relógio de America/Sao_Paulo).
3. Publique:
   - **Licitações (Windsor.ai, connector `instagram`, account `17841467778795999`):** reels → `create_video_post`
     {video_url, caption, share_to_feed: true, cover_url}; story → `create_story` {image_url}; carrossel →
     `create_carousel_post` {image_urls, caption}; estático → `create_image_post` {image_url, caption, alt_text}.
   - **Consórcio (Supermetrics `manage_social_media`, ds_id `IGI`, account_id `17841478458546998`), sem `publish_at`:**
     reels → content_type VIDEO, media_url, caption, platform_options {share_to_feed: true, cover_url} e acompanhe o
     job com `status` (job_id, wait_seconds); story → STORY, media_url; carrossel → CAROUSEL, media_urls, caption;
     estático → IMAGE, media_url, caption, alt_text.
4. **Erro ou sem resposta:** antes de tentar de novo, confira se não entrou (Windsor `get_data` last_1dT com
   media_id/media_caption/media_type; Supermetrics `status`). Se não entrou, tente de novo em 2 min; até 3 tentativas.
5. Grave `status`, `media_id`, `permalink`, `publicado_em`, `tentativas` na fila **e** acrescente a entrada no histórico
   do perfil (`grade/historico.json` ou `consorcio/historico.json`). Commit/push.
5B. **WhatsApp do dono (cliente, 19/12/2026, seção 7 do DECISOES_CLIENTE.md):** logo depois de publicado, acrescente a
   peça NO TOPO da lista "videos" de `ancora/whatsapp.json` (id "post-AAAA-MM-DD-HHhMM-licitacoes", titulo
   "Publicado HHhMM · <formato> · <headline>", mensagem com a legenda e os links do Instagram e do Facebook, arquivos =
   URLs raw da main). Um post por entrada; o Sistema (AncoraWhats) envia. Não envie pelo WhatsApp você mesmo.
6. Story publicado: PushNotification "Story HHhMM (perfil) no ar: fixe no destaque se for um dos melhores do dia".
7. Falhou 3 vezes: `status: "falhou"` com `erro`, PushNotification "NÃO PUBLICADO (perfil HHhMM):" e deixe para a rede.
8. Mensagem ao cliente: uma por execução, curta: perfil, horário, formato, headline e link.
Item ausente na fila: PushNotification "ALERTA (perfil HHhMM): peça não encontrada na fila" e encerre (a rede resolve).

## 3A. Facebook (cliente, 13/12/2026): mesma peça, mesmo horário, na página do perfil
Logo depois de publicar um item no Instagram (seção 3, passo 3), publique o MESMO item na página do Facebook do
perfil, pelo Supermetrics `manage_social_media` `action publish`, `ds_id FB`, sem `publish_at`:
- Licitações: `account_id 1005182349341317` · Consórcio: `account_id 1020504747816370`. Nunca cruzar.
- **URLs:** imagens (JPG) podem ir com a URL raw.githubusercontent.com do item. **Vídeo (MP4) NÃO**: o raw devolve
  `application/octet-stream` e o Supermetrics recusa. Use o jsDelivr fixado no commit atual:
  `https://cdn.jsdelivr.net/gh/santoseportela-posts/santoseportela-posts@<SHA de git rev-parse HEAD>/<caminho>`
  (o `@main` do jsDelivr às vezes responde 403; com o SHA funciona).
- reels → `content_type VIDEO`, `media_url`, `caption`, `platform_options {"video_type": "REEL"}`; acompanhe o job com
  `status` (job_id, wait_seconds 50) · carrossel → `CAROUSEL`, `media_urls`, `caption`, `alt_text` · estático →
  `IMAGE`, `media_url`, `caption`, `alt_text` · story → `STORY`, `media_url` (sem legenda).
- A legenda é a mesma do Instagram, já com a checagem de decisões do passo 0 aplicada.
- Grave no item da fila: `fb_status` (`publicado`/`falhou`), `fb_media_id`, `fb_permalink`, `fb_erro`.
- Erro: confira com `status` antes de repetir; até 3 tentativas. Falha no Facebook **não** desfaz nem atrasa o
  Instagram; registre `fb_status: "falhou"` e deixe para a rede de segurança.
- `approval_required` ou `SCOPE_UPGRADE_REQUIRED`: não insista; PushNotification "FACEBOOK SEM PERMISSÃO (perfil):"
  com o link que veio no erro, para o cliente aprovar.

## 4. Rede de segurança (de hora em hora)
Confira nas duas filas de hoje todo item com `horario` já passado há mais de 5 minutos:
- `publicado`: nada a fazer. `publicando` há mais de 15 min, `pronto` ou `falhou`: confira se entrou (seção 3, passo 4);
  se entrou, só registre; se não, publique na hora (seção 3, incluindo a checagem de decisões do passo 0) e registre com
  `observacao: "publicado pela rede de segurança"`.
- Item que deveria existir pela grade e não existe na fila: seção 5.
- Facebook (seção 3A): todo item `publicado` no Instagram cujo `fb_status` não seja `publicado` (vazio, `falhou`):
  confira com Supermetrics `status` se entrou; se não, publique na página do perfil e registre.
Tudo certo: encerre em silêncio.

## 5. Plano B (peça ausente)
Só a rede de segurança e a conferência das 03h45 usam: produza um **estático** simples (ou story, se o horário era de
story) no padrão do perfil, com uma das frases-assinatura e um fato oficial **vigente no DECISOES_CLIENTE.md**, confira a imagem e publique. Nunca deixe o
horário vazio.

## 6. Separação (inalterada)
Licitações: só Windsor.ai e só arquivos fora de `consorcio/`. Consórcio: só Supermetrics e só arquivos em `consorcio/`.
Antes de todo push: `git pull --rebase origin main`.
