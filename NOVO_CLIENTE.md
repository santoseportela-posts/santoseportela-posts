# Post "novo cliente" (extra, fora da grade)

> **LEIA PRIMEIRO `DECISOES_CLIENTE.md` (raiz): decisões do cliente, acima deste arquivo. Onde divergir, vale ele (a mais recente). Frases da seção 3 dele nunca podem sair.**

Pedido do cliente em 04/12/2026: toda vez que um novo cliente for cadastrado no sistema da Santos & Portela, publicar um
post anunciando o novo cliente **sem o nome da empresa**: só o **segmento** (pelos produtos/serviços da ficha) e o **local**
(cidade/UF). Publicação automática, sem aprovação, como as demais rotinas do perfil @_santoseportelalicitacoes.

## De onde vem o aviso
O sistema (`sistema-licitacoes`, `Notificacoes::avisarPostNovoCliente`) manda um e-mail para paulo@santoseportela.com.br:
- Assunto: `[POST NOVO CLIENTE] NC-<id>`
- Corpo: `REF`, `PRODUTOS/SERVIÇOS`, `CIDADE`, `UF`, `REGIÃO DE ATUAÇÃO`, `CADASTRADO EM`.
O e-mail não traz nome, CNPJ nem contato, e o post também não pode trazer.

Busca no Gmail: `subject:"POST NOVO CLIENTE" newer_than:7d`. Leia cada e-mail inteiro (get_thread).
Um post por `REF`: se a REF já estiver em `novos-clientes/historico.json`, ignore.

**Lote dos clientes que já estavam cadastrados (04/12/2026).** O cliente pediu para divulgar também todos os clientes
ativos cadastrados antes do aviso automático. Eles vieram num e-mail só, `[POST NOVO CLIENTE LOTE] ...`, com um bloco por
cliente (`REF`, `TIPO: carteira`, `PRODUTOS/SERVIÇOS`, `CIDADE`, `UF`, `REGIÃO DE ATUAÇÃO`, `CONTRATO DESDE`). Na primeira
leitura, transforme cada bloco em uma entrada `status: "fila"` em `novos-clientes/historico.json` (sem publicar todas).
Busque o lote sem limite de data: `subject:"POST NOVO CLIENTE LOTE"`.

**Ordem da fila:** avisos `TIPO: novo` passam sempre na frente (publicar no próximo horário possível); depois a carteira,
alternando segmentos (não publicar dois seguidos do mesmo segmento nem da mesma UF, quando houver alternativa).

## Regras do conteúdo
- **Nunca** nome da empresa, sigla, logo, CNPJ, bairro, endereço, nome de sócio ou qualquer detalhe que permita
  identificar a empresa (produto muito específico, marca, "única fornecedora de..."). Na dúvida, generalize.
- **Segmento:** traduza os produtos/serviços para um segmento de negócio claro, de preferência um dos 10 da casa
  (Limpeza, Obras, Tecnologia, Saúde, Alimentação, Transporte, Segurança, Mobiliário, Medicamentos, Engenharia) ou uma
  descrição curta e genérica ("distribuição de material hospitalar", "serviços de manutenção predial").
  Sem produtos na ficha: "mais uma empresa".
- **Local (regra aprovada pelo cliente em 04/12/2026, para não identificar a empresa):** use **só o estado**
  ("do Espírito Santo", "de São Paulo", "de Minas Gerais"). Exceção: capitais e cidades com mais de 500 mil habitantes
  podem aparecer como "Cidade/UF" (ex.: "de Belo Horizonte/MG", "de Campinas/SP"). Na dúvida sobre o tamanho, use o estado.
  Sem UF: sem local.
- **TIPO novo x carteira (verdade):** `TIPO: novo` = acabou de entrar → pode dizer "novo cliente", "bem-vinda", "chegou".
  `TIPO: carteira` = já era cliente → **nunca** dizer "novo" ou "acabou de chegar". Use o ângulo de quem já está com a gente:
  "também vende ao governo com o departamento de licitações da Santos & Portela", "confia na gente", e, se `CONTRATO DESDE`
  tiver ano, pode dizer "desde AAAA" ou "há N anos" (calcule pelo ano atual). Sem ano: sem tempo de casa.
  **Exceção (cliente em 04/12/2026):** carteira com `CONTRATO DESDE` igual ao ano atual entrou este ano e ainda não foi
  divulgada: pode ser tratada como novo cliente ("novo cliente", "chegou em AAAA", "bem-vinda").
- **Tom:** celebra a chegada e provoca quem lê, no espírito da ROTINA_GRADE.md (PROVOCA → PROVA → CHAMA):
  o empresário do mesmo segmento vê que uma empresa como a dele decidiu vender ao governo com o departamento de licitações
  completo da Santos & Portela. Nunca prometer vitória, faturamento ou resultado; nunca inventar número, contrato ou
  órgão; nunca dizer que o cliente "já ganhou" algo.
  Exemplos de headline (adapte, não repita): "Mais uma empresa de limpeza de Vitória/ES <em>decidiu parar de tentar sozinha.</em>"
  · "Engenharia, de Belo Horizonte/MG. <em>Agora com o departamento de licitações completo.</em>"
  · "Bem-vinda, distribuidora de medicamentos de Goiânia/GO. <em>O próximo contrato começa agora.</em>"

## Nada de textos iguais (pedido do cliente em 04/12/2026)
Com dezenas de clientes na fila, os posts não podem parecer o mesmo modelo trocando a palavra do segmento.
- Leia as últimas 15 entradas de `novos-clientes/historico.json` e **não repita** a estrutura da headline, a frase em
  itálico dourado, a abertura da legenda nem o fechamento antes do CTA.
- Gire entre mecanismos: boas-vindas, provocação ao concorrente do mesmo segmento, pergunta ao leitor, contraste
  (sozinho x com departamento), dado oficial da casa, tempo de casa (só carteira com ano), orgulho do estado/região,
  oportunidade do segmento no mercado público, bastidor ("mais um painel de cliente configurado hoje").
- Gire a prova da Santos & Portela: um número oficial diferente a cada post, ou um ponto do sistema próprio do SISTEMA.md
  (sempre "com auxílio da nossa IA própria" quando citar IA).
- Registre no histórico o `mecanismo` e a `estrutura` usados, para a próxima execução conferir.

## Formato
- Estático de feed, 1080×1350, exatamente o padrão do ROTINA.md (fundos e arcos do site, headline com `em` dourado +
  no máximo 1 subheadline, logo oficial pelo `kit/render.py`, nada de barras/ícones/selos). Arquivo em
  `novos-clientes/AAAA-MM-DD_nc-<id>.html` e `.jpg`. Abra e confira a imagem antes de publicar.
- Legenda: boas-vindas sem nome (segmento + local), 2–3 frases provocando o leitor do mesmo segmento, prova da
  Santos & Portela (um número oficial da Seção 1), CTA "O próximo contrato começa com uma conversa. Fale com nosso time:
  (11) 93624-7039." e 5 hashtags do HASHTAGS.md (vaga 1 = segmento do cliente).

## Publicação
- Windsor.ai, connector `instagram`, account `17841467778795999`, `create_image_post`, URL raw.githubusercontent.com
  do JPEG commitado em `main`, seguindo o PUBLICACAO.md (verificação e até 3 tentativas).
- **No máximo 1 post de novo cliente por dia.** Vários avisos pendentes: publique o mais antigo e deixe os outros com
  status `fila` para os próximos dias.
- Registre em `novos-clientes/historico.json` (`ref`, `data`, `segmento`, `local`, `headline`, `arquivo`, `media_id`,
  `status`), commit/push e mande ao cliente (SendUserMessage + SendUserFile) a headline, a legenda e o resultado.
