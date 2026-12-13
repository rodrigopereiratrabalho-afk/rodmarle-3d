---
codigo: PR-MKT-01
titulo: Manual do Departamento de Marketing
versao: V1.0
data: 2026-12-13
estado: APROVADO — Rodrigo Pereira, 13/12/2026
departamento: Marketing
dono: Rodrigo Pereira (aprova) · Agente de Marketing do AIOS / Claude (executa)
---
# PR-MKT-01 — Manual do Departamento de Marketing

## 1. Para que serve o marketing da Rodmarle

Trazer **pedidos de orçamento qualificados** e transformá-los em **vendas**, com o menor custo possível, para:
- escoar o stock de **estacas de vedação Ø90** (meta: 1 camião por mês, cerca de 2 200 estacas, a partir de fevereiro de 2027);
- vender **mobiliário urbano, pérgulas, sinalética, perfis e vedações** a quintas, campos de golfe, enoturismo, parques, empresas e **entidades públicas** (ajustes diretos e consultas prévias).

Princípio de comunicação (regra do Rodrigo): **falar sempre do lado do cliente**. Começa-se pela dor do cliente (o poste que apodrece, a vedação que é preciso refazer, o banco que estraga), mostra-se o custo de não fazer nada com um exemplo concreto, e só depois a solução Rodmarle, a prova e o produto. A empresa fala por último.

## 2. Como o departamento está organizado

O marketing é um departamento do AIOS (sistema de vários agentes da Rodmarle). O Claude é o **agente de Marketing** e trabalha em conversas de trabalho dedicadas a cada tema (aqui chamadas "threads") e em tarefas agendadas. Dentro dele, **todo o trabalho passa por quatro papéis**, sempre por esta ordem, e nunca é a mesma pessoa ou agente a fazer e a verificar.

| Papel | Quem | O que faz | Onde fica registado |
|---|---|---|---|
| 1. **Faz** | Agente executor (a thread ou tarefa agendada dona do tema) | Produz o trabalho: email, post, reel, página, anúncio, resposta a um cliente | Rascunho no sistema certo (Odoo, servidor, ai@, Wix) |
| 2. **Verifica** | Revisor automático independente: um agente revisor novo, lançado pela thread que consolida, que não participou na produção | Confere a peça real com a lista da secção 6 e com os dados do Odoo. Aprova para consolidação ou devolve com correções concretas | Nota "verificado" ou "devolvido" no Control Center (enquanto o Control Center não mostrar o estado por papel, fica no relatório da thread) |
| 3. **Consolida** | Agente de Marketing: a thread dona do tema | Junta as peças numa só entrega coerente (calendário, campanha, relatório), resolve conflitos de datas e limites | Fila "Por aprovar" do Control Center |
| 4. **Aprova** | **Rodrigo**, só no Control Center | Aprova, pede alteração ou rejeita. Só depois disto algo é enviado, publicado ou pago | Tabela de decisões do Control Center |

Regras dos papéis:
- Nada sai para fora (email, publicação, anúncio pago, resposta a cliente) sem o papel 4.
- O Rodrigo só vê trabalho que já passou os papéis 2 e 3. Não recebe rascunhos por verificar.
- Pedidos de aprovação são feitos no **Control Center**, não por mensagens soltas no chat. Exceção temporária: os rascunhos de resposta da ai@ ainda não aparecem no Control Center; até lá, o controlo diário avisa o Rodrigo na thread do marketing e ele aprova o envio a partir da ai@.
- Trabalho interno de baixo risco (preparar rascunhos, medir, organizar, corrigir datas de rascunhos) avança sem aprovação, mas passa sempre pelos papéis 1 a 3.

### Donos de cada área (papel 1)

| Área | Dono (thread ou tarefa) |
|---|---|
| Estacas Ø90: campanhas, posts, reels, publicador e app de Marketing do Control Center | Thread "Medir e acelerar vendas das estacas" + tarefa semanal "Acompanhamento semanal das estacas" (segundas 8h47) |
| Pedidos novos que chegam à geral@ | Tarefa diária "Pedidos novos na geral@ (controlo diário)" (dias úteis, 10h23) |
| Restantes categorias: seguimento de orçamentos enviados, potenciais clientes, posts | Tarefa semanal "Acompanhamento semanal das vendas por categoria" (segundas 9h13) |
| Entidades públicas | Thread "Ganhar ajustes diretos e consultas prévias" |
| Produtos no site (3D, preço, lista de material, publicação) | Threads "Aplicar o novo design a todos os produtos" e "Pôr 3D e câmara em todos os produtos" |
| Este manual e a auditoria semanal | Thread "Documentar e auditar o departamento de marketing" + tarefa "Auditoria semanal do marketing" (sextas 15h07) |

## 3. Canais e ferramentas

O **Control Center do AIOS** é a base: é lá que se vê tudo e se aprova tudo. Cada aplicação faz o seu trabalho e os resultados aparecem no Control Center.

| Ferramenta | Para quê | Estado em 13/12/2026 |
|---|---|---|
| **Control Center › Marketing** | Visão geral, Por aprovar, Calendário, Resultados, Emails | Funciona. Nenhuma aprovação feita ainda. Código guardado com histórico de versões no servidor e no GitHub |
| **Odoo › CRM** | Pedidos de orçamento e oportunidades | Parado desde 27/10. Os pedidos do site Wix não entram no Odoo |
| **Odoo › Email Marketing** | Campanhas por email (remetente ai@, respostas para geral@) | Funciona. **Limite do Odoo: 248 emails por dia** |
| **Odoo › Social Marketing** | Posts com imagem no Facebook, Instagram, LinkedIn e YouTube | Contas ligadas. Nunca publicou nada (9 posts à espera de aprovação) |
| **Publicador de reels do servidor** + **Postiz** | Reels e vídeos (o Odoo não publica vídeo) | Corre de 15 em 15 minutos, mas **sem chave** (Postiz ou Meta): ainda não publica. O botão Aprovar dos reels fica desligado até haver chave |
| **Outlook ai@ / geral@** | ai@ escreve rascunhos; geral@ recebe pedidos e respostas | geral@ reencaminha para o Rodrigo e copia para ai@ |
| **Site Wix** (www.rodmarle.com) | Site em produção até à migração | Sem botão "Pedir orçamento" no início. Formulários chegam à geral@ |
| **Site Odoo** (rodmarle-lda.odoo.com) | Site novo, em desenvolvimento (escondido do Google) | Em preparação. Mostra ainda o telemóvel pessoal |
| **Google Ads** (conta 5046798345) | Anúncios pagos | Tudo em pausa. Conversões mal configuradas |
| **Google Analytics 4 / Search Console / Merchant Center** | Medir visitas, pesquisa e loja Google | Não ligados ao AIOS. Merchant Center com acesso expirado |
| **Repositório rodmarle-3d** | 3D, imagens dos posts, reels e este manual | Ativo |

## 4. Fluxos de trabalho

### 4.1 Pedido de orçamento que chega (o mais importante)
1. Chega à geral@ (email, formulário do site, resposta a campanha).
2. **Faz:** em 1 dia útil, a tarefa diária "Pedidos novos na geral@" prepara rascunho de resposta na ai@ (com fotos e ficha, se prometidos) e regista o pedido no CRM do Odoo.
3. **Verifica:** confirma que ninguém já respondeu, que os anexos estão lá, sem WhatsApp do Rodrigo, sem marcas de fornecedores.
4. **Consolida** na fila do Control Center (exceção temporária na secção 2 para os rascunhos da ai@). **Aprova:** Rodrigo.
5. **Meta: resposta em 48 horas úteis a 100 % dos pedidos** (um pedido de sexta à tarde é tratado na segunda de manhã). Pedido aceite pelo cliente (quer pagar) é prioridade máxima e vai ao Rodrigo no mesmo dia.

### 4.2 Campanha por email
1. **Faz:** texto (dor → cura → prova → pedido), lista, anexo (ficha comercial), data.
2. **Verifica:** remetente ai@ e resposta geral@; sem 918 049 320; preços certos (preço do Odoo); **máximo 240 envios por dia, somando todas as campanhas desse dia**; excluir quem já respondeu, quem falhou e quem saiu da lista.
3. **Consolida** no calendário (uma campanha grande é partida em lotes de dias diferentes). **Aprova** no Control Center.
4. Depois do envio: respostas reais contam-se na geral@ (o Odoo não as vê).

### 4.3 Post com imagem (Odoo) e reel (servidor/Postiz)
1. **Faz:** imagem real ou render (fundo branco, sem sombras), texto do lado do cliente, contacto rodmarle.com / geral@rodmarle.com, etiqueta da campanha (para medir de onde vêm os pedidos).
2. **Verifica:** data no futuro, conta certa, sem WhatsApp, sem marcas, preço igual ao Odoo, imagem visível no Control Center.
3. **Consolida** no calendário (cadência da secção 5). **Aprova** no Control Center: o Odoo agenda o post; o reel fica aprovado e o publicador envia-o na data marcada.

### 4.4 Anúncios pagos
Só com: conversão "pedido de orçamento" a medir corretamente, página com botão de orçamento e orçamento aprovado pelo Rodrigo. Estacas têm margem de cerca de 8 %: cada campanha tem de provar retorno positivo em 30 dias ou para.

### 4.5 Produto novo no site
Só fica online quando cumpre a lista "produto pronto para venda" (Fusion, desenhos, renders, 3D, Odoo com preço e lista de material em todas as variantes). O marketing não anuncia produtos que não a cumprem.

## 5. Cadências, indicadores e metas

| Quando | O quê | Quem |
|---|---|---|
| Diário (dias úteis, 10h23) | Pedidos novos ou parados na geral@ → rascunho de resposta e registo no CRM; só avisa o Rodrigo quando há pedidos | Tarefa "Pedidos novos na geral@ (controlo diário)" |
| Semanal, segunda 8h47 | Acompanhamento das estacas (medir, agir, reportar) | Tarefa agendada |
| Semanal, segunda 9h13 | Acompanhamento das restantes categorias | Tarefa agendada |
| **Semanal, sexta 15h07** | **Auditoria do marketing** (secção 7). Na primeira sexta de cada mês, auditoria completa | Tarefa agendada |
| Mensal | Relatório de resultados contra as metas | Auditoria completa |

Cadência de conteúdos (meta): 3 posts por semana em Facebook e Instagram, 1 por semana no LinkedIn, 1 reel por semana quando o publicador tiver chave.

| Indicador | Meta | Valor a 13/12/2026 |
|---|---|---|
| Pedidos respondidos em 48 horas úteis | 100 % | Em 60 dias: 26 pedidos, 16 respondidos (62 %), 9 deles em até 4 dias; 10 sem resposta (mais 1 inscrição no site sem contacto) |
| Estacas vendidas por mês | 1 camião (≈ 2 200) a partir de fevereiro | ≈ 1 700 vendidas (2 clientes, novembro/dezembro) |
| Pedidos por mês, por categoria (a partir de janeiro) | Mobiliário 4 · Pérgulas 2 · Sinalética 3 orçamentos · Perfis 8 · Vedações 2 orçamentos e 1 adjudicação por trimestre · Entidades públicas 10 contactos / 3 pedidos | Sem medição: CRM parado desde 27/10 |
| Emails: taxa de devolução | abaixo de 5 % | 9,1 % (campanhas de 10/11) |
| Emails por dia | no máximo 240 | Respeitado nos envios marcados de 15 a 18/12 |
| Posts publicados por semana | 3 (Facebook/Instagram) + 1 (LinkedIn) | 0 (último a 27/05) |
| Custo por pedido nos anúncios | a definir no primeiro mês de anúncios (hipótese a validar) | Sem anúncios ativos |

## 6. Lista de verificação (papel "Verifica")

Toda a peça é recusada se falhar um destes pontos:
1. Começa pela dor do cliente, não pela empresa.
2. Contacto = rodmarle.com e geral@rodmarle.com. **Nunca o WhatsApp 918 049 320** (pessoal do Rodrigo).
3. Nunca o nome do fabricante de peças compradas (buchas, parafusos); escreve-se, por exemplo, "bucha segmentada M10x90".
4. Preço = preço do Odoo. Medidas = modelo do Fusion. Garantia: 20 anos plástico puro; 5 anos se tiver ferro/aço.
5. Imagens: renders ou fotos reais da Rodmarle, fundo branco, sem sombras, perfis maciços (nunca ocos).
6. Moradas de levantamento só na página Contactos. Levantamento: produtos acabados em Alcobaça; estacas e perfis em Vila Nova de Famalicão.
7. Emails: remetente ai@, resposta geral@, até 240 por dia, excluídos os que já responderam.
8. Rascunhos de resposta na ai@: sem "Bom dia" (para entidades usar "Exmos. Senhores,") e sem valores em €, porque o validador da ai@ os bloqueia; as campanhas do Odoo podem abrir com "Bom dia" e ter preços. Os anexos prometidos estão mesmo anexados.
9. Golfe: o campo servido por revenda não é contactado diretamente e as suas fotos não são usadas; nos textos diz-se "campos no Algarve já usam este material".
10. Data de publicação ou envio no futuro e sem choque com outra peça no mesmo canal e para o mesmo público no mesmo dia (nos emails vale o limite da regra 7).

## 7. Auditoria semanal (obrigatória)

Todas as sextas, a tarefa "Auditoria semanal do marketing" verifica, com dados reais e sem enviar nem publicar nada:
1. **Pedidos:** pedidos na geral@ sem resposta há mais de 48 horas úteis; pedidos aceites à espera.
2. **Emails Odoo:** rascunhos com data passada; campanhas que somadas passam 240 num dia; emails que falharam; devoluções.
3. **Social:** posts com data passada; posts publicados vs. planeados; erros de publicação; contas desligadas.
4. **Publicador e Control Center:** chave presente, reels na fila, falhas; páginas do Control Center a responder; aprovações feitas; os testes automáticos dos botões do Control Center passam (se falharem, é **falha crítica**: os botões Aprovar/Rejeitar deixam de funcionar).
5. **CRM:** pedidos parados no estágio 01, atividades atrasadas.
6. **Site e anúncios:** botão de orçamento visível, telemóvel pessoal ausente, site Odoo ainda escondido do Google, campanhas ativas e gasto, conversões a registar.
7. **Regras:** procura de 918 049 320, marcas de fornecedores e preços diferentes do Odoo em tudo o que está por aprovar.
8. **Tarefas agendadas:** as rotinas de segunda correram e reportaram.

Resultado: corrige sozinha o que é seguro e reversível; ao Rodrigo só chegam **problemas que ficaram e decisões**. Uma vez por mês (primeira sexta), auditoria completa com números contra as metas e atualização deste manual. Cada regra nova dita pelo Rodrigo passa a nova versão deste documento.

## 8. Limites técnicos conhecidos

- Odoo SaaS: **248 emails por dia** (mensagens acima disso falham e não são reenviadas).
- O Odoo não lê a caixa geral@: as respostas a campanhas não aparecem no Odoo ("respondidos = 0" não quer dizer que ninguém respondeu).
- O Odoo não publica vídeos no Facebook/Instagram: reels vão pelo publicador do servidor.
- O Odoo online não aceita módulos próprios.
- As vendas de estacas são faturadas pela Res e Fluxo, não pela Rodmarle: o Odoo da Rodmarle não as mostra.
- As ferramentas Wix de que o Claude dispõe leem o site Wix de desenvolvimento, não o www.rodmarle.com.

## Anexo técnico (para os agentes)

- Control Center: `/opt/rodmarle/apps/aios-v2/controlcenter/marketing_web.py` (git do servidor, ramo conhecimento; cópia no GitHub rodmarle-3d `marketing/aios/`). Decisões na tabela `marketing_decisoes` de `dados/aios.db`.
- Publicador: `/opt/rodmarle/social-publisher/publisher.py` (git local), cron `/etc/cron.d/rodmarle-social-publisher` (15 min), trabalhos em `queue/` com `approved` e `publish_at`; chaves em `.env` (`POSTIZ_API_KEY` ou `META_PAGE_TOKEN`/`META_PAGE_ID`/`META_IG_USER_ID`). Comandos: `publisher.py check | dry-run | run`.
- Odoo: mailing.mailing (limite 248/dia; as respostas não entram porque não há servidor de entrada para a geral@), social.post e social.live.post, crm.lead, utm.campaign 2 "Estacas Ø90". Listas: 2 agricultores continente, 3 Açores/Madeira, 4 entidades/natureza.
- Anexos para rascunhos ai@: só a partir de `/opt/rodmarle/anexos-rascunhos`.
- Papéis no Control Center: tabela `marketing_papeis`; `cd /opt/rodmarle/apps/aios-v2 && .venv/bin/python -m controlcenter.marketing_web itens` (chaves e hash) e `... marketing_web papel --chave <chave> --papel faz|verifica|consolida --estado feito|verificado|devolvido|consolidado --autor "..." --hash <hash> --nota "..."`. Rascunhos ai@: chave `resposta:<draft_id>`. Aprovar só fica ativo com Verifica = verificado para o hash atual; o Control Center recusa mais de 240 emails por dia.
- Testes obrigatórios dos botões (auditoria semanal e antes/depois de qualquer alteração ao Control Center): `cd /opt/rodmarle/apps/aios-v2 && .venv/bin/python -m pytest tests/test_mcp_dentro_do_loop.py tests/test_controlcenter.py tests/test_marketing_botoes.py tests/test_cc_ficar_no_sitio.py -q`, mais qualquer ficheiro novo `tests/test_marketing_*.py` ou `tests/test_cc_*.py`. Cobrem Aprovar/Pedir alteração/Rejeitar/Editar em posts, emails, reels e respostas ai@ (chave e hash passam intactos). Falha = falha crítica.
- Regra de código do Control Center: nunca chamar `ClienteMCP` nem `asyncio.run` a partir de uma rota `async def`; usar `run_in_threadpool` ou `grafos/ferramentas_mcp.correr_assincrono` (causa da falha dos botões de 13/12/2026: "já não encontro este item").
- Google Ads 5046798345 (gestor 3209415693); Merchant Center 5316569094.
- Tarefas agendadas: estacas `trig_01D2kzkxW4CP4Qi93V6G82D6`; categorias `trig_01G2mPAUdFRM4wrDYm6LoEb7`; auditoria semanal `trig_019NLPX4R883zkhDTMQ2idfP` (sextas 15h07, próxima 18/12); controlo diário de pedidos `trig_011JxJinoWxY4j9ZQDeeUtnA` (dias úteis 10h23, primeiro a 14/12).

## 9. Histórico

| Versão | Data | Alterações | Decidido por |
|---|---|---|---|
| V1.0 | 13/12/2026 | Primeira versão: organização em 4 papéis, ferramentas, fluxos, metas, lista de verificação, controlo diário de pedidos e auditoria semanal, incluindo os testes dos botões do Control Center (regras do Rodrigo de 13/12/2026) | Rodrigo Pereira (aprovado a 13/12/2026) |
