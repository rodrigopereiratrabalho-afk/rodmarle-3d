# Auditoria do Marketing Rodmarle — 13/12/2026

Primeira auditoria completa do departamento. Feita só com leituras e testes que não enviam nem publicam nada. Cobriu: Odoo (emails, redes sociais, CRM, automação, site novo), servidor (publicador de reels, Control Center), caixas geral@ e ai@, Google Ads, Merchant Center e os dois sites (Wix em produção e Odoo em preparação).

## Resumo em 5 linhas

1. **Há dinheiro parado em pedidos sem resposta**: 10 pedidos à espera há 9 a 33 dias, incluindo um cliente que já aceitou o orçamento e quer pagar, e uma reclamação de encomenda.
2. **Nada sai automaticamente**: o Odoo nunca publicou um post; o último post no Facebook/Instagram é de 27/05; os reels não têm chave para sair; os emails de seguimento nunca foram enviados.
3. **As ferramentas funcionam**: contas sociais ligadas, Control Center ativo, emails com remetente e resposta certos. Faltava o processo: ninguém aprovou nada ainda e não havia verificação nem auditoria.
4. **Medição às cegas**: sem Google Analytics nos sites, conversões do Google Ads erradas, respostas às campanhas invisíveis para o Odoo, CRM parado desde 27/10.
5. **Um limite escondido**: o Odoo só envia 248 emails por dia. As 3 campanhas de seguimento estavam marcadas para a mesma hora (≈ 470 emails): cerca de 220 iam falhar. **Corrigido hoje.**

## Testes feitos e resultado

| Teste | Como | Resultado |
|---|---|---|
| Emails enviados a 10/11 | Estatísticas e falhas de cada campanha no Odoo | 448 entregues, 213 aberturas, 67 cliques; 26 falharam por excederem o limite diário de 248; 45 devolvidos (9,1 %) |
| Remetente e resposta | Campanhas 1 a 8 no Odoo | Todas de ai@, respostas para geral@ |
| WhatsApp pessoal nos textos | Procura de "918 049 320" em campanhas, posts e rascunhos | Presente nas campanhas 1-3 (já enviadas) e em 3 rascunhos antigos da ai@; ausente de tudo o que está por aprovar |
| Respostas a pedidos | Leitura de 60 dias da geral@, ai@ e caixa do Rodrigo | 26 pedidos: 16 respondidos (62 %), 9 deles em até 4 dias; 10 sem resposta, mais 1 inscrição no site sem contacto |
| Formulários do site Wix | Notificações na geral@ | Chegam (último a 08/12), mas não entram no CRM do Odoo |
| Redes sociais Odoo | Contas, posts e publicações | 4 contas ligadas sem erro; 0 publicações feitas pelo Odoo |
| Publicador de reels | Verificação e simulação no servidor (sem publicar) | Corre de 15 em 15 min sem erros; sem chave Postiz/Meta; 1 reel na fila para 17/12 |
| Control Center › Marketing | Pedido a cada página e leitura real do Odoo | 6 páginas existem; lê 30 itens do Odoo sem erros; 0 aprovações registadas |
| Google Ads | Campanhas, gasto e conversões | 2 campanhas em pausa, 0 € em 90 dias; 0 conversões em 12 meses; objetivos de conversão errados |
| Merchant Center | Leitura da conta | Falha: acesso expirado |
| Sites | Páginas, etiquetas de medição, robots | Wix sem botão "Pedir orçamento" no início; nenhum Google Analytics visível; site Odoo escondido do Google mas mostra o telemóvel pessoal |
| Servidor | Saúde e cópias de segurança | Disco e memória a 25 %; cópia diária OK com teste de reposição |

## O que está avariado ou em risco

| # | Problema | Gravidade | Estado |
|---|---|---|---|
| 1 | 10 pedidos sem resposta (lista abaixo). Causa: ninguém olhava para a geral@ todos os dias | Crítica | **Corrigido na origem**: tarefa diária "Pedidos novos na geral@" criada (dias úteis 10h23, primeira a 14/12) prepara os rascunhos; falta a decisão 1 |
| 2 | Campanhas de seguimento todas no mesmo dia (≈ 470 emails, acima do limite de 248) | Crítica | **Corrigido**: lotes de 15 a 18/12 (verificado no Odoo) |
| 3 | 26 contactos nunca receberam o 1.º email, mas iam receber o seguimento "no mês passado enviei-lhe…" | Alta | **Corrigido**: excluídos do seguimento; 1.º email, sem WhatsApp, preparado para 18/12 |
| 4 | Reels sem chave: o reel de 17/12 falharia se aprovado | Alta | Protegido: o botão Aprovar dos reels está desligado até haver chave. Falta a chave (decisão 3) |
| 5 | Posts 16, 20 e 23 com data já passada; 5 posts sem etiqueta de campanha | Alta | **Corrigido**: datas novas entre 14 e 27/12 e etiqueta "Estacas Ø90" em todos os 9 (verificado no Odoo) |
| 6 | Rascunhos da ai@ dizem "seguem em anexo" fotos e fichas que não estão anexadas (4 de 10/12, 3 de 17/11, 11 de 25/11) | Alta | Fichas e fotos têm de ir para a pasta de anexos do servidor (fila P1) |
| 7 | 3 rascunhos antigos (17/11) com o WhatsApp, ao lado das versões novas para as mesmas pessoas | Alta | Apagar: decisão 4 |
| 8 | As campanhas de 10/11 tinham o WhatsApp pessoal | Média (já enviado) | Regra reforçada na lista de verificação |
| 9 | CRM parado desde 27/10: 32 pedidos no 1.º estágio, 21 tarefas em atraso; formulários Wix não entram no Odoo | Alta | Triagem pelas tarefas de segunda + decisão 7 |
| 10 | O Odoo não lê a caixa geral@: mostra sempre "0 respostas" | Média | Decisão 8 |
| 11 | Google Ads: objetivos de conversão errados (um objetivo do Universal Analytics, desligado desde 2024, e "instalações de app Android" como principal); conta não ligada à conta gestora | Alta antes de gastar | Decisão 6 |
| 12 | Merchant Center com acesso expirado | Média | Decisão 6 |
| 13 | Sem Google Analytics 4 nem Search Console ligados | Alta | Decisões 5 e 9 |
| 14 | Site Wix sem botão "Pedir orçamento" no início nem nas estacas; título e descrição da página inicial fracos | Alta | Decisão 5 |
| 15 | Site Odoo mostra o telemóvel pessoal; o bloqueio ao Google depende só de uma etiqueta por página | Média | Antes de o site novo ir para produção (fila P3) |
| 16 | Código do Control Center de marketing e do publicador sem histórico de versões | Média | **Corrigido** pela thread das estacas (git do servidor + cópia no GitHub) |
| 17 | Sem seguimento automático de quem não responde (Marketing Automation vazio) | Média | Fila P3 |
| 18 | Estatísticas das redes no Odoo paradas desde 25/11 | Baixa | Fila P3 |
| 19 | Pasta 05 Marketing da Bíblia vazia | Média | **Corrigido**: PR-MKT-01 V1.0 (rascunho, a aprovar) carregado no Odoo e no servidor |
| 20 | Nunca tinha havido auditoria automática | Alta | **Corrigido**: tarefa "Auditoria semanal do marketing" criada (sextas 15h07, primeira a 18/12; completa na primeira sexta de cada mês) |

## Pedidos sem resposta (13/12)

| Recebido | Quem | O que quer | Dias à espera |
|---|---|---|---|
| 04/12 | Luís S. | **Aceitou o orçamento S00187; pede IBAN e entrega em Lisboa** | 9 |
| 17/11 | A. Mata (propeixe.pt), formulário do site | **Reclamação**: encomenda Wix 10051 de 02/10 sem contacto | 26 |
| 04/12 | Herdade do Mondego | 4 placas 20×20 com logótipo gravado | 9 |
| 04/12 | Pragosa / COPISA | Preço de grelhas de enrelvamento (Carregado) | 9 |
| 11/11 | Alvorada Mítica | Sinalética de percurso (confirmar se o orçamento de 20,6 mil € já seguiu) | 32 |
| 12/11 | J. Bicho, arquiteto paisagista | Lancil de relva em plástico reciclado | 31 |
| 10/11 | Ilha Graciosa (Açores) | Kit de amostras de estacas | 33 |
| 11/11 | P.B. Costa (coudelaria) | Fotos das estacas | 32 |
| 11/11 | R.S. Lima | Fotos das estacas | 32 |
| 11/11 | F. Palha | "Falaremos mais tarde" | 32 |
| 08/12 | Inscrição no site (PicMedical) | Sem contacto ainda | 5 |

## Correções feitas hoje (reversíveis; nada enviado nem publicado)

1. **Emails do Odoo repartidos para nunca passar o limite diário.** Todos continuam em rascunho, à espera de aprovação no Control Center:
   - 15/12, 09:00: Açores/Madeira (55) + entidades e natureza (90) = **145**
   - 16/12, 09:00: agricultores, lote A (**134**)
   - 17/12, 09:00: agricultores, lote B (**165**), nova
   - 18/12, 09:00: 1.º email, sem WhatsApp, para os 26 que falharam a 10/11 (**26**), nova
2. **Posts do Odoo**: as datas passadas foram trocadas (14/12 18:00, 15/12 09:00 e 22/12 10:00) e os 9 posts têm a etiqueta de campanha "Estacas Ø90", para se saber de onde vêm os pedidos.
3. **Bíblia 05 Marketing**: manual PR-MKT-01 V1.0 carregado no Odoo e no servidor, em estado RASCUNHO até o Rodrigo aprovar.
4. **Auditoria semanal** criada: sextas às 15h07, a primeira a 18/12.
5. **Controlo diário de pedidos** criado: dias úteis às 10h23, a partir de 14/12. Prepara rascunhos de resposta e só avisa o Rodrigo quando há pedidos.
6. **Reels protegidos** (thread das estacas): não é possível aprová-los enquanto não houver chave, para não falharem.

## Decisões do Rodrigo (só estas)

1. Responder já ao Luís S. (IBAN e entrega) e à reclamação de A. Mata.
2. Aprovar no Control Center os emails de 15 a 18/12 e os posts de 14 a 27/12, **até segunda-feira 14/12 às 17h** (o primeiro post sai a 14/12 às 18h e os primeiros emails a 15/12 às 9h). O que não for aprovado a tempo é remarcado pela auditoria.
3. Assinar o Postiz e enviar a chave, para os reels saírem (o pedido de decisão com as 3 opções já foi enviado a 13/12).
4. Autorizar apagar os 3 rascunhos antigos com WhatsApp na ai@.
5. Site Wix: autorizar o botão "Pedir orçamento" no início e nas estacas, o novo título e descrição da página inicial e a instalação do Google Analytics 4.
6. Google Ads: autorizar a limpeza dos objetivos de conversão (sem custo) antes de qualquer campanha; voltar a autorizar o acesso ao Merchant Center e aceitar a ligação à conta gestora.
7. Ligar os formulários do site ao CRM do Odoo, para nenhum pedido ficar só no email.
8. Ligar a caixa geral@ ao Odoo (ou aceitar que as respostas sejam registadas à mão pelas tarefas semanais).
9. Dar acesso de leitura ao Search Console e ao Google Analytics, para os resultados aparecerem no Control Center.

## Fila de correções por prioridade

| Prioridade | Correção | Dono |
|---|---|---|
| P1 | Rascunhos de resposta aos 8 pedidos restantes, com fotos e fichas anexadas (14/12) | Controlo diário de pedidos + tarefas de segunda |
| P1 | Pôr fichas e fotos na pasta de anexos do servidor | Thread das estacas |
| P1 | Pôr a chave do publicador e testar (depois da decisão 3) | Thread das estacas |
| P2 | Mostrar no Control Center o estado de cada trabalho por papel (Faz, Verifica, Consolida, Aprova) | Thread das estacas (dona do Control Center de marketing) |
| P2 | Mostrar os rascunhos de resposta da ai@ na fila "Por aprovar" do Control Center (hoje o controlo diário avisa na thread) | Thread das estacas (dona do Control Center de marketing) |
| P2 | Triagem do CRM: 1.º estágio, tarefas em atraso, pedidos de teste | Tarefa de categorias |
| P2 | Google Analytics 4 com o evento "pedido de orçamento" e Search Console (depois das decisões 5 e 9) | Este departamento |
| P3 | Ligar geral@ e formulários ao Odoo (depois das decisões 7 e 8) | Este departamento |
| P3 | Seguimento automático de quem não responde | Este departamento |
| P3 | Telemóvel pessoal fora do site Odoo e bloqueio total ao Google até à migração | Thread do site |
| P3 | Fila do publicador incluída na cópia de segurança diária | Dono da cópia de segurança |
| P3 | Rever porque pararam as estatísticas das redes no Odoo (25/11) | Este departamento |

## Anexo técnico

- Odoo: campanhas mailing.mailing 4 (lote A, domínio `id <= 330`), 7 (lote B, `id > 330`) e 8 (26 contactos), excluídos os 26 que falharam e os 3 que já responderam; posts social.post 16-24; utm.campaign 2.
- Falhas de 10/11: mail.mail em exceção com a mensagem "atingiu seu limite diário de 248 mensagens".
- Servidor: publicador `/opt/rodmarle/social-publisher` (sem `.env`), Control Center `controlcenter/marketing_web.py` (commits fb0fdea e 037e92c no git do servidor; publicador ce209ac).
- Bíblia: Odoo Documentos, pasta 662 "05 | MARKETING"; servidor `/opt/rodmarle/apps/aios-v2/dados/conhecimento/biblia/05-marketing/`.
- Tarefas agendadas: auditoria `trig_019NLPX4R883zkhDTMQ2idfP`; controlo diário de pedidos `trig_011JxJinoWxY4j9ZQDeeUtnA`.
