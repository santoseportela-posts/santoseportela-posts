# Post "novo cliente" (extra, fora da grade)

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

## Regras do conteúdo
- **Nunca** nome da empresa, sigla, logo, CNPJ, bairro, endereço, nome de sócio ou qualquer detalhe que permita
  identificar a empresa (produto muito específico, marca, "única fornecedora de..."). Na dúvida, generalize.
- **Segmento:** traduza os produtos/serviços para um segmento de negócio claro, de preferência um dos 10 da casa
  (Limpeza, Obras, Tecnologia, Saúde, Alimentação, Transporte, Segurança, Mobiliário, Medicamentos, Engenharia) ou uma
  descrição curta e genérica ("distribuição de material hospitalar", "serviços de manutenção predial").
  Sem produtos na ficha: "mais uma empresa".
- **Local:** "de Cidade/UF" (ex.: "de Campos dos Goytacazes/RJ"). Sem cidade: só a UF por extenso ("do Espírito Santo").
  Sem cidade nem UF: sem local.
- **Tom:** celebra a chegada e provoca quem lê, no espírito da ROTINA_GRADE.md (PROVOCA → PROVA → CHAMA):
  o empresário do mesmo segmento vê que uma empresa como a dele decidiu vender ao governo com o departamento de licitações
  completo da Santos & Portela. Nunca prometer vitória, faturamento ou resultado; nunca inventar número, contrato ou
  órgão; nunca dizer que o cliente "já ganhou" algo.
  Exemplos de headline (adapte, não repita): "Mais uma empresa de limpeza de Vitória/ES <em>decidiu parar de tentar sozinha.</em>"
  · "Engenharia, de Belo Horizonte/MG. <em>Agora com o departamento de licitações completo.</em>"
  · "Bem-vinda, distribuidora de medicamentos de Goiânia/GO. <em>O próximo contrato começa agora.</em>"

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
