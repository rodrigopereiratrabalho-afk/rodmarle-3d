# Auditoria do Marketing Rodmarle — 13/12/2026

Primeira auditoria completa do departamento. Feita só com leituras e testes que não enviam nem publicam nada. Cobriu: Odoo (emails, social, CRM, automação, site), servidor (publicador de reels, Control Center), caixas geral@ e ai@, Google Ads, Merchant Center, sites Wix e Odoo.

## Resumo em 5 linhas

1. **Há dinheiro parado em pedidos sem resposta**: 11 pedidos à espera (9 a 33 dias), incluindo um cliente que já aceitou o orçamento e quer pagar, e uma reclamação de encomenda.
2. **Nada sai automaticamente**: 0 posts publicados pelo Odoo, último post orgânico no Facebook/Instagram a 27/05; o publicador de reels não tem chave; as campanhas de follow-up nunca foram enviadas.
3. **O que existe funciona tecnicamente** (contas sociais ligadas, Control Center ativo, emails com remetente e resposta certos), mas **ninguém aprovou nada ainda** e faltava um processo com verificação.
4. **Medição cega**: sem Google Analytics nos sites, conversões do Google Ads erradas, respostas às campanhas invisíveis para o Odoo, CRM parado desde 27/10.
5. **Um limite escondido**: o Odoo só envia 248 emails por dia. As 3 campanhas de follow-up estavam marcadas para a mesma hora (≈ 470 emails): cerca de 220 iam falhar. **Corrigido hoje.**

## O que funciona

| Área | Evidência |
|---|---|
| Emails Odoo | Campanhas 1-3 (10/11): 448 entregues, 213 aberturas, 67 cliques. Remetente ai@, resposta geral@ em todas |
| Contas sociais | Facebook (3 822 seguidores), Instagram (390), LinkedIn (934), YouTube: ligadas, sem erro |
| Control Center › Marketing | Serviço ativo; 6 páginas existem; lê 30 itens do Odoo sem erros |
| Publicador de reels | Cron a cada 15 min sem erros; 1 reel na fila (17/12), vídeo acessível |
| Servidor | Disco 25 %, memória 25 %; cópia de segurança diária OK com teste de reposição |
| Respostas a clientes | Quando há resposta, é rápida: 9 de 16 em menos de 4 dias |
| Site Odoo (dev) | noindex ativo; botão "Pedir orçamento" e carrinho de orçamento |
| Site Wix | Indexável, robots.txt correto; email geral@ visível; telemóvel pessoal não aparece |

## O que está avariado ou em risco

| # | Problema | Gravidade | Estado |
|---|---|---|---|
| 1 | 11 pedidos sem resposta (lista abaixo), 62 % de pedidos respondidos em 60 dias | Crítica | Ao Rodrigo + tarefas de segunda |
| 2 | Campanhas 4-6 para o mesmo dia ≈ 470 emails > limite de 248 | Crítica | **Corrigido**: lotes de 15 a 18/12 |
| 3 | 26 contactos nunca receberam o 1.º email (falharam pelo limite a 10/11), mas iam receber o follow-up "no mês passado enviei-lhe…" | Alta | **Corrigido**: excluídos do follow-up; 1.º email (sem WhatsApp) preparado para 18/12 |
| 4 | Publicador de reels sem chave (Postiz ou Meta): o reel de 17/12 falharia se aprovado | Alta | Protegido hoje: o botão Aprovar dos reels fica desativado até haver chave. Falta a chave (decisão do Rodrigo já pendente) |
| 5 | 0 posts publicados; posts 16, 20 e 23 com data já passada; 5 posts sem campanha UTM | Alta | **Corrigido**: datas novas 14 a 27/12, UTM em todos |
| 6 | Rascunhos ai@ prometem fotos e ficha "em anexo" sem anexo (4 de 10/12, 3 de 17/11, 11 de 25/11) | Alta | Faltam fotos/fichas em `/opt/rodmarle/anexos-rascunhos` |
| 7 | 3 rascunhos antigos (17/11) com o WhatsApp 918 049 320 ao lado das versões novas para as mesmas pessoas | Alta | Apagar: precisa de OK do Rodrigo |
| 8 | Campanhas 1-3 (já enviadas) tinham o WhatsApp pessoal | Média (histórico) | Regra reforçada no manual |
| 9 | CRM parado desde 27/10: 32 pedidos no estágio 01, 21 atividades em atraso; formulários Wix não entram no Odoo | Alta | Tarefa de segunda + decisão de ligação |
| 10 | O Odoo não lê a geral@ (sem servidor de entrada): "respondidos = 0" sempre | Média | Decisão (ligar geral@ ao Odoo) |
| 11 | Google Ads: conversões erradas (objetivo de Universal Analytics morto, "instalações Android" como principal), 0 conversões em 12 meses; conta não ligada ao gestor | Alta antes de gastar | Decisão: limpar antes de qualquer anúncio |
| 12 | Merchant Center com acesso expirado | Média | Rodrigo volta a autorizar |
| 13 | Sem Google Analytics 4 nem Search Console ligados; sem pixel Meta visível | Alta | Decisão: instalar GA4 no Wix |
| 14 | Site Wix sem botão "Pedir orçamento" no início nem nas estacas; título e descrição da página inicial fracos | Alta | Decisão (mexe no site em produção) |
| 15 | Site Odoo (dev) mostra +351 918 049 320 no início e nas estacas; robots.txt sem bloqueio | Média | Corrigir antes de tirar o noindex |
| 16 | Código do Control Center de marketing e do publicador fora do controlo de versões | Média | **Corrigido** pela thread das estacas: commits no git do servidor (fb0fdea, ce209ac) e cópia no GitHub |
| 17 | Marketing Automation vazio: nenhum follow-up automático | Média | Fase seguinte |
| 18 | Estatísticas sociais do Odoo paradas desde 25/11 | Baixa | Verificar o cron do Odoo |
| 19 | Pasta 05 Marketing da Bíblia vazia | Média | **Corrigido**: PR-MKT-01 V1.0 (rascunho) |
| 20 | Nunca tinha havido auditoria automática | Alta | **Corrigido**: auditoria semanal agendada |

## Pedidos sem resposta (13/12)

| Recebido | Quem | O que quer | Dias à espera |
|---|---|---|---|
| 04/12 | Luís S. | **Aceitou o orçamento S00187; pede IBAN e entrega em Lisboa** | 9 |
| 17/11 | A. Mata (propeixe.pt), formulário do site | **Reclamação**: encomenda Wix 10051 de 02/10 sem contacto | 26 |
| 04/12 | Herdade do Mondego | 4 placas 20×20 com logótipo gravado | 9 |
| 04/12 | Pragosa / COPISA | Preço de grelhas de enrelvamento (Carregado) | 9 |
| 11/11 | Alvorada Mítica | Sinalética de percurso (confirmar se o orçamento de 20,6 k€ já foi enviado) | 32 |
| 12/11 | J. Bicho, arquiteto paisagista | Lancil de relva em plástico reciclado | 31 |
| 10/11 | Ilha Graciosa (Açores) | Kit de amostras de estacas | 33 |
| 11/11 | P.B. Costa (coudelaria) | Fotos das estacas | 32 |
| 11/11 | R.S. Lima | Fotos das estacas | 32 |
| 11/11 | F. Palha | "Falaremos mais tarde" | 32 |
| 08/12 | Inscrição no site (PicMedical) | Sem contacto ainda | 5 |

## Correções feitas hoje (reversíveis, nada enviado nem publicado)

1. **Emails Odoo repartidos para nunca passar o limite diário** (todos continuam em rascunho, à espera de aprovação no Control Center):
   - 15/12 09:00 — campanha 5 (Açores/Madeira, 55) + campanha 6 (entidades e natureza, ≈ 89) = 144
   - 16/12 09:00 — campanha 4, lote A (agricultores, 134)
   - 17/12 09:00 — campanha 7, lote B (agricultores, 165), nova
   - 18/12 09:00 — campanha 8 (1.º email, sem WhatsApp, para os 26 que falharam a 10/11), nova
2. **Posts Odoo**: datas passadas substituídas (16 → 14/12 18:00, 23 → 15/12 09:00, 20 → 22/12 10:00) e campanha UTM "Estacas Ø90" em todos os 9 posts.
3. **Bíblia 05 Marketing**: PR-MKT-01 V1.0 criado (rascunho) no Odoo e no servidor.
4. **Auditoria semanal** agendada (sextas 15h07, completa na primeira sexta do mês).

## Decisões do Rodrigo (só estas)

1. Responder já ao Luís S. (IBAN, entrega) e à reclamação de A. Mata.
2. Aprovar no Control Center os emails 15-18/12 e os posts 14-27/12.
3. Assinar o Postiz e enviar a chave (cartão já pendente), para os reels saírem.
4. Autorizar apagar os 3 rascunhos antigos com WhatsApp na ai@.
5. Site Wix: autorizar botão "Pedir orçamento" no início e nas estacas, novo título/descrição da página inicial e instalar o Google Analytics 4.
6. Google Ads: autorizar a limpeza das conversões (sem custo) antes de qualquer campanha; voltar a autorizar o Merchant Center.

## Fila de correções por prioridade (depois das decisões)

| Prioridade | Correção | Dono |
|---|---|---|
| P1 | Rascunhos de resposta aos 9 pedidos restantes, com anexos reais | Tarefas de segunda |
| P1 | Pôr fichas e fotos em `/opt/rodmarle/anexos-rascunhos/marketing/` | Thread das estacas |
| P1 | Chave do publicador + teste `publisher.py check` | Thread das estacas |
| P2 | Estado de cada trabalho por papel (Faz, Verifica, Consolida, Aprova) no Control Center | Thread das estacas (dona do código) |
| P3 | Incluir a fila do publicador (sem .env) na cópia de segurança diária | Dono da cópia de segurança |
| P2 | Triagem do CRM (estágio 01, atividades em atraso, leads de teste) | Tarefa de categorias |
| P2 | GA4 + evento "pedido de orçamento" + Search Console | Este departamento, após OK |
| P3 | Ligar geral@ ao Odoo ou registar respostas no CRM | Após decisão |
| P3 | Sequência automática de follow-up (Marketing Automation) | Fase seguinte |
| P3 | Telemóvel pessoal fora do site Odoo e robots.txt com bloqueio até à migração | Thread do site |
