# Malhas das fichas técnicas — resumo da leitura no Fusion 360

Primeira leitura a 2026-12-02, só leitura: nenhum documento foi alterado nem gravado; cada documento aberto para ler foi fechado sem gravar. Os documentos que já estavam abertos (BANCO 2A, CONJUNTO 9A 100x50, RESGUARDO 10 Desenho) ficaram como estavam. O documento «TESTE 1» de LETRAS não estava aberto nesta sessão do Fusion e não lhe toquei.

**Correção de materiais (2026-12-02, aprovada pelo Rodrigo):** Conjunto 2A — peça 100\*100\*100 passou de 60Sn40Pb a PERFIL PLÁSTICO RECICLADO 23º (peça v2, sub-montagem BANCO v3, montagem v3); os 2 cubos dentro da sub-montagem MESA continuam em 60Sn40Pb porque a MESA ainda aponta para a peça v1 (falta gravar a MESA). Floreira 5A — peça 70X20X490 passou de Aço a PERFIL PLÁSTICO RECICLADO 23º (peça v4, montagem v4). Vedação 7A — o corpo raiz de 7886×1530×300 é o maciço de fundação onde os postes entram 350 mm; passou de Aço a BETÃO C37 / C45 (v15). Estas três malhas foram reexportadas depois da correção; os restantes documentos não foram alterados.

Malhas: `<slug>.json`, no formato de `banco-2a-1900-ar.json` (lista de `{name, occ, mat, v, n, i}`, vértices em mm no referencial do documento, só corpos visíveis). Dados brutos de cada documento em `_dados/<slug>.summary.json`.

Como ler: **massa total do Fusion** = massa do componente raiz (inclui corpos ocultos); **massa por material** = soma dos corpos visíveis exportados. **Medidas** = caixa mínima orientada de cada corpo, arredondada ao mm, maior medida primeiro. **Caixa envolvente** nos eixos X×Y×Z do documento (a orientação varia de documento para documento).


## Em falta ou incompleto

- **Banco 9A**: a pasta `BANCO/BANCO 9A/1500` só tem duas peças (100\*50\*1500 e 100\*50\*580 15º); não existe montagem. Exportei as duas peças em separado.
- **Conjunto 6A**: a pasta `CONJUNTOS/CONJUNTO 6A` existe mas está vazia. Nada exportado.
- **Compostor 1A 3×1000 L plástico**: o documento de montagem (v1) está vazio (0 corpos, 0 componentes, linha do tempo vazia). Exportei só os dois postes que existem na pasta.
- **Variantes de comprimento**: nenhum documento tem tabela de configurações. O Banco 13A tem dois documentos (1900 e 1500), ambos exportados. O Banco 1A só tem montagem de 1290 mm (há uma peça 100\*50\*990 solta na pasta, sem montagem).
- **Pérgula 4A**: há dois documentos «PERGULA 4.1.1A 3X3» na pasta 4.1.1RIPADO; usei o de v24 (o outro está em v1). Existe ainda a variante 2.6×2.6 (subpasta), não exportada por não ter sido pedida.

## Materiais a verificar — visão geral

- **Conjunto 2A**: 100*100*100 (100×100×100) ×2 em 60Sn40Pb (liga de soldar) — material errado
- **Pérgula 3A**: PÉRGULA 3A (500×300×250) em BETÃO C37 / C45 — maciço de fundação modelado; entra na massa total
- **Vedação 7A (2,0 m — 7,5 ml)**: vedação 7A 2.0mt - 7,5ml (7886×1530×300) em BETÃO C37 / C45 — maciço de fundação modelado; entra na massa total
- **Vedação 12A**: VEDAÇÃO 12A (10042×400×200) em BETÃO C37 / C45 — maciço de fundação modelado; entra na massa total · 84 corpos (Componente2) com massa 0 kg no Fusion — não contam para a massa
- **Vedação 13A (1500 mm)**: VEDAÇÃO 13 A 1500 / Corpo1 (8141×761×0) em PERFIL PRETO — corpo sem espessura (provavelmente auxiliar de desenho)
- **Papeleira 4A**: a maior parte do modelo está oculta (45 corpos ocultos vs 7 visíveis) — a malha e a caixa envolvente só mostram uma parte do produto
- **Compostor 1A 3×1000 L — poste centro (montagem vazia)**: Poste Centro 100x100x1000mm (1000×100×100) ×1 em Aço — nome de perfil, material metálico (devia ser plástico?)
- **Compostor 1A 3×1000 L — poste lateral (montagem vazia)**: Poste Lateral 100x100x1000mm (1000×100×100) ×1 em Aço — nome de perfil, material metálico (devia ser plástico?)

## Banco 1A

- Documento: **banco 1290mm** v6 (pasta BANCO 1A) → `banco-1a.json`
- Caixa envolvente (corpos visíveis): **1290×340×440 mm** (X×Y×Z)
- Massa total do Fusion: **37,3 kg** (corpos visíveis: 37,3 kg)

| Material físico | Corpos | Massa (kg) | Volume (dm³) |
|---|---:|---:|---:|
| PLÁSTICO RECICLADO 23º | 12 | 37,30 | 38,45 |

| Componente | Medidas do corpo (mm) | Material | Qtd. |
|---|---|---|---:|
| 100*50*1290mm | 1290×100×50 | PLÁSTICO RECICLADO 23º | 3 |
| 100*50*320 | 320×100×50 | PLÁSTICO RECICLADO 23º | 4 |
| 100*50*390 | 390×100×50 | PLÁSTICO RECICLADO 23º | 4 |
| 100*50*990mm | 990×100×50 | PLÁSTICO RECICLADO 23º | 1 |

## Banco 4A

- Documento: **BANCO 4** v1 (pasta BANCO 4A) → `banco-4a.json`
- Caixa envolvente (corpos visíveis): **2000×340×440 mm** (X×Y×Z)
- Massa total do Fusion: **49,1 kg** (corpos visíveis: 49,1 kg)

| Material físico | Corpos | Massa (kg) | Volume (dm³) |
|---|---:|---:|---:|
| Polipropileno | 18 | 49,14 | 54,66 |

| Componente | Medidas do corpo (mm) | Material | Qtd. |
|---|---|---|---:|
| 70*40*2000 | 2000×70×40 | Polipropileno | 4 |
| 70*40*900 | 900×70×40 | Polipropileno | 2 |
| 90*90*220 | 220×90×90 | Polipropileno | 6 |
| 90*90*340 | 340×90×90 | Polipropileno | 6 |

## Banco 5A

- Documento: **BANCO 5** v1 (pasta BANCO 5A) → `banco-5a.json`
- Caixa envolvente (corpos visíveis): **1500×410×440 mm** (X×Y×Z)
- Massa total do Fusion: **57,6 kg** (corpos visíveis: 57,6 kg)

| Material físico | Corpos | Massa (kg) | Volume (dm³) |
|---|---:|---:|---:|
| Polipropileno | 44 | 57,62 | 64,10 |

| Componente | Medidas do corpo (mm) | Material | Qtd. |
|---|---|---|---:|
| 100*50*390 | 390×100×50 | Polipropileno | 4 |
| 50*50*1500 | 1500×50×50 | Polipropileno | 7 |
| 50*50*390 | 390×50×50 | Polipropileno | 28 |
| 70*20*390 | 390×70×20 | Polipropileno | 4 |
| 85*32*390 | 390×90×32 | Polipropileno | 1 |

## Banco 7A

- Documento: **BANCO 7** v1 (pasta BANCO 7A) → `banco-7a.json`
- Caixa envolvente (corpos visíveis): **480×1911×440 mm** (X×Y×Z)
- Massa total do Fusion: **112,4 kg** (corpos visíveis: 112,4 kg)

| Material físico | Corpos | Massa (kg) | Volume (dm³) |
|---|---:|---:|---:|
| Polipropileno | 29 | 62,05 | 69,02 |
| Aço | 3 | 50,38 | 6,42 |

| Componente | Medidas do corpo (mm) | Material | Qtd. |
|---|---|---|---:|
| PÉS 8MM | 480×440×208 | Aço | 2 |
| TRAVESSA AÇO | 1895×100×50 | Aço | 1 |
| 100*50*476 | 476×100×50 | Polipropileno | 29 |

**Peças em aço/inox:** PÉS 8MM (480×440×208 mm) ×2 — Aço; TRAVESSA AÇO (1895×100×50 mm) ×1 — Aço

## Banco 9A — peça 100×50×1500 (não há montagem)

- Documento: **100*50*1500** v1 (pasta 1500) → `banco-9a-peca-100x50x1500.json`
- Caixa envolvente (corpos visíveis): **1500×100×50 mm** (X×Y×Z)
- Massa total do Fusion: **7,3 kg** (corpos visíveis: 7,3 kg)

| Material físico | Corpos | Massa (kg) | Volume (dm³) |
|---|---:|---:|---:|
| PERFIL PLÁSTICO RECICLADO 23º | 1 | 7,28 | 7,50 |

| Componente | Medidas do corpo (mm) | Material | Qtd. |
|---|---|---|---:|
| 100*50*1500 | 1500×100×50 | PERFIL PLÁSTICO RECICLADO 23º | 1 |

## Banco 9A — peça 100×50×580 15º (não há montagem)

- Documento: **100*50*580 15º** v1 (pasta 1500) → `banco-9a-peca-100x50x580-15.json`
- Caixa envolvente (corpos visíveis): **500×50×100 mm** (X×Y×Z)
- Massa total do Fusion: **2,3 kg** (corpos visíveis: 2,3 kg)

| Material físico | Corpos | Massa (kg) | Volume (dm³) |
|---|---:|---:|---:|
| PERFIL PLÁSTICO RECICLADO 23º | 1 | 2,29 | 2,37 |

| Componente | Medidas do corpo (mm) | Material | Qtd. |
|---|---|---|---:|
| 100*50*580 15º | 500×100×50 | PERFIL PLÁSTICO RECICLADO 23º | 1 |

## Banco 11A

- Documento: **BANCO 11a** v1 (pasta BANCO 11A) → `banco-11a.json`
- Caixa envolvente (corpos visíveis): **1925×1984×450 mm** (X×Y×Z)
- Massa total do Fusion: **118,5 kg** (corpos visíveis: 118,5 kg)

| Material físico | Corpos | Massa (kg) | Volume (dm³) |
|---|---:|---:|---:|
| Polipropileno | 60 | 118,54 | 131,86 |

| Componente | Medidas do corpo (mm) | Material | Qtd. |
|---|---|---|---:|
| 130*30*600 | 589×130×30 | Polipropileno | 4 |
| 50*50*1155 | 1155×50×50 | Polipropileno | 4 |
| 50*50*1315 | 1315×50×50 | Polipropileno | 4 |
| 50*50*1475 | 1475×50×50 | Polipropileno | 4 |
| 50*50*835 | 835×50×50 | Polipropileno | 4 |
| 50*50*995 | 995×50×50 | Polipropileno | 4 |
| 70*70*230 | 230×70×70 | Polipropileno | 8 |
| 70*70*260 | 260×70×70 | Polipropileno | 8 |
| 70*70*370 | 370×70×70 | Polipropileno | 8 |
| 70*70*445 | 445×70×70 | Polipropileno | 8 |
| 80*40*1185 | 1185×80×40 | Polipropileno | 2 |
| 80*40*1285 | 1285×80×40 | Polipropileno | 2 |

## Banco 13A (13.1A com costas) — 1900

- Documento: **BANCO 13.1A  COM COSTAS - 1900** v8 (pasta BANCO 13A) → `banco-13a-1900.json`
- Caixa envolvente (corpos visíveis): **1914×524×1150 mm** (X×Y×Z)
- Massa total do Fusion: **91,9 kg** (corpos visíveis: 91,9 kg)

| Material físico | Corpos | Massa (kg) | Volume (dm³) |
|---|---:|---:|---:|
| PERFIL PLÁSTICO RECICLADO 23º | 5 | 49,21 | 50,73 |
| Polipropileno | 18 | 42,72 | 47,52 |

| Componente | Medidas do corpo (mm) | Material | Qtd. |
|---|---|---|---:|
| 100*50*1900 | 1900×98×50 | PERFIL PLÁSTICO RECICLADO 23º | 3 |
| 120x50x1900 | 1900×120×50 | PERFIL PLÁSTICO RECICLADO 23º | 2 |
| 120*50*364 | 364×117×47 | Polipropileno | 3 |
| 120*50*403+300 CHUMBADA MAQ QD | 700×118×50 | Polipropileno | 1 |
| 120*50*403+300 CHUMBADA MAQ QD | 700×119×50 | Polipropileno | 2 |
| 120*50*518 | 518×117×47 | Polipropileno | 3 |
| 120*50*850+300 CHUMBADA MAQ QD | 1150×118×50 | Polipropileno | 3 |
| 50*30*390 | 390×48×29 | Polipropileno | 6 |

## Banco 13A (13.1A com costas) — 1500

- Documento: **BANCO 13.1A  COM COSTAS - 1500** v13 (pasta BANCO 13.1A COM COSTAS 1500MM) → `banco-13a-1500.json`
- Caixa envolvente (corpos visíveis): **1500×524×1150 mm** (X×Y×Z)
- Massa total do Fusion: **68,9 kg** (corpos visíveis: 68,9 kg)

| Material físico | Corpos | Massa (kg) | Volume (dm³) |
|---|---:|---:|---:|
| PERFIL PLÁSTICO RECICLADO 23º | 5 | 38,82 | 40,02 |
| Polipropileno | 12 | 28,52 | 31,72 |
| PERFIL PRETO | 1 | 1,53 | 1,70 |

| Componente | Medidas do corpo (mm) | Material | Qtd. |
|---|---|---|---:|
| 100*50*1500 PRO10 | 1500×98×50 | PERFIL PLÁSTICO RECICLADO 23º | 2 |
| 100*50*1500 PRO10 v3 | 1500×98×50 | PERFIL PLÁSTICO RECICLADO 23º | 1 |
| 120*50*1500 PRO10 | 1500×120×50 | PERFIL PLÁSTICO RECICLADO 23º | 2 |
| 100*50*368 | 368×98×49 | PERFIL PRETO | 1 |
| 120*50*1150 PRO10 - CNC | 1150×119×50 | Polipropileno | 2 |
| 120*50*364 PRO10 | 364×117×47 | Polipropileno | 2 |
| 120*50*518 PRO10 | 518×117×47 | Polipropileno | 2 |
| 120*50*703 PRO10 - CNC | 703×119×50 | Polipropileno | 2 |
| 50*30*390 | 390×48×29 | Polipropileno | 4 |

## Conjunto 2A

- Documento: **CONJUNTO 2** v3 (pasta CONJUNTO 2A) → `conjunto-2a.json`
- Caixa envolvente (corpos visíveis): **1700×1700×700 mm** (X×Y×Z)
- Massa total do Fusion: **179,4 kg** (corpos visíveis: 179,4 kg)

| Material físico | Corpos | Massa (kg) | Volume (dm³) |
|---|---:|---:|---:|
| perfis reciclados | 95 | 154,45 | 163,61 |
| 60Sn40Pb | 2 | 17,20 | 2,00 |
| PERFIL PLÁSTICO RECICLADO 23º | 8 | 7,76 | 8,00 |

| Componente | Medidas do corpo (mm) | Material | Qtd. |
|---|---|---|---:|
| 100*100*100 | 100×100×100 | 60Sn40Pb | 2 |
| 100*100*100 | 100×100×100 | PERFIL PLÁSTICO RECICLADO 23º | 8 |
| 100X50X300 | 300×100×50 | perfis reciclados | 28 |
| 100X50X400 | 400×100×50 | perfis reciclados | 16 |
| 100X50X600 | 600×100×50 | perfis reciclados | 4 |
| 100X50X700 | 700×100×50 | perfis reciclados | 2 |
| 100X50X800 | 800×100×50 | perfis reciclados | 8 |
| 100x50x200 | 200×100×50 | perfis reciclados | 4 |
| 100x50x400 | 400×100×50 | perfis reciclados | 4 |
| 100x50x500 | 500×100×50 | perfis reciclados | 5 |
| 50X50X300 | 280×50×50 | perfis reciclados | 8 |
| 50x50x50 | 50×50×50 | perfis reciclados | 4 |
| 50x50x50 v1(Simetria) | 50×50×50 | perfis reciclados | 4 |
| 70X40X340 | 340×70×40 | perfis reciclados | 8 |

**Materiais a verificar (não corrigidos):**
- 100*100*100 (100×100×100) ×2 em **60Sn40Pb** (liga de soldar) — material errado

## Conjunto 5A

- Documento: **CONJUNTO** v1 (pasta CONJUNTO 5A) → `conjunto-5a.json`
- Caixa envolvente (corpos visíveis): **1510×1450×813 mm** (X×Y×Z)
- Massa total do Fusion: **147,3 kg** (corpos visíveis: 147,3 kg)

| Material físico | Corpos | Massa (kg) | Volume (dm³) |
|---|---:|---:|---:|
| Polipropileno | 31 | 147,30 | 163,84 |

| Componente | Medidas do corpo (mm) | Material | Qtd. |
|---|---|---|---:|
| 100*50*1500 | 1500×100×50 | Polipropileno | 12 |
| 100*50*200 | 200×100×50 | Polipropileno | 2 |
| 100*50*780 Chanfre | 780×100×50 | Polipropileno | 1 |
| 120*50*1450 | 1450×120×50 | Polipropileno | 4 |
| 120*50*950 v7 | 950×120×50 | Polipropileno | 1 |
| 120*50*950 v7 (1) | 950×120×50 | Polipropileno | 1 |
| 120*50*950 v7 (2) | 950×120×50 | Polipropileno | 1 |
| 120*50*950 v7 (3) | 950×120×50 | Polipropileno | 1 |
| 50*50*271 chanfre 30 | 271×50×50 | Polipropileno | 4 |
| 50*50*652 | 652×50×50 | Polipropileno | 2 |
| 70*70*780 Angulo | 780×70×70 | Polipropileno | 2 |

## Pérgula 2A

- Documento: **PÉRGULA 2A** v6 (pasta PÉRGULA 2A) → `pergula-2a.json`
- Caixa envolvente (corpos visíveis): **3640×3202×3020 mm** (X×Y×Z)
- Massa total do Fusion: **515,0 kg** (corpos visíveis: 515,0 kg)

| Material físico | Corpos | Massa (kg) | Volume (dm³) |
|---|---:|---:|---:|
| PERFIL PLÁSTICO RECICLADO 23º | 8 | 390,53 | 402,61 |
| PERFIL PLÁSTICO RECICLADO 23º 10% fibras | 5 | 124,49 | 131,04 |

| Componente | Medidas do corpo (mm) | Material | Qtd. |
|---|---|---|---:|
| 15X15X2400+500 PRO10 | 2900×146×146 | PERFIL PLÁSTICO RECICLADO 23º | 4 |
| 160*80*3200 | 3200×156×78 | PERFIL PLÁSTICO RECICLADO 23º | 4 |
| 120X60X3640 | 3640×120×60 | PERFIL PLÁSTICO RECICLADO 23º 10% fibras | 5 |

## Pérgula 3A

- Documento: **PÉRGULA 3A** v12 (pasta PÉRGULA 3A) → `pergula-3a.json`
- Caixa envolvente (corpos visíveis): **3240×3240×2920 mm** (X×Y×Z)
- Massa total do Fusion: **752,9 kg** (corpos visíveis: 752,9 kg)

| Material físico | Corpos | Massa (kg) | Volume (dm³) |
|---|---:|---:|---:|
| PERFIL PLÁSTICO RECICLADO 23º 10% fibras | 32 | 401,59 | 382,46 |
| BETÃO C37 / C45 | 4 | 351,36 | 146,40 |

| Componente | Medidas do corpo (mm) | Material | Qtd. |
|---|---|---|---:|
| PÉRGULA 3A | 500×300×250 | BETÃO C37 / C45 | 4 |
| 120*60*300 PRO 10 | 300×120×60 | PERFIL PLÁSTICO RECICLADO 23º 10% fibras | 16 |
| 120*60*3240 PRO 10 | 3240×120×60 | PERFIL PLÁSTICO RECICLADO 23º 10% fibras | 8 |
| 120X60X2300 (+ 500 CHUMBADA) PRO 10 | 2800×120×60 | PERFIL PLÁSTICO RECICLADO 23º 10% fibras | 8 |

**Materiais a verificar (não corrigidos):**
- PÉRGULA 3A (500×300×250) em **BETÃO C37 / C45** — maciço de fundação modelado; entra na massa total

## Pérgula 4A (4.1.1A ripado 3×3)

- Documento: **PERGULA 4.1.1A 3X3** v24 (pasta 4.1.1RIPADO) → `pergula-4a.json`
- Caixa envolvente (corpos visíveis): **3000×3000×3070 mm** (X×Y×Z)
- Massa total do Fusion: **550,2 kg** (corpos visíveis: 550,2 kg)

| Material físico | Corpos | Massa (kg) | Volume (dm³) |
|---|---:|---:|---:|
| Polipropileno | 19 | 330,31 | 367,42 |
| PERFIL PLÁSTICO RECICLADO 23º | 28 | 219,90 | 226,70 |

| Componente | Medidas do corpo (mm) | Material | Qtd. |
|---|---|---|---:|
| 70*40*2900 | 2900×70×40 | PERFIL PLÁSTICO RECICLADO 23º | 28 |
| 100*100*2400 (+500 CHUMBADA) | 2800×100×100 | Polipropileno | 4 |
| 100*100*3000 | 3000×100×100 | Polipropileno | 5 |
| 100*100*3000 suporte lateral - 1º travessa | 3000×100×100 | Polipropileno | 2 |
| 100*100*600 45º | 600×100×100 | Polipropileno | 4 |
| 100*100*741 45º | 741×100×100 | Polipropileno | 4 |

## Pérgula 5A

- Documento: **PÉRGULA 5A - 9000X3000X2500** v1 (pasta PÉRGULA 5A) → `pergula-5a.json`
- Caixa envolvente (corpos visíveis): **9300×3100×3150 mm** (X×Y×Z)
- Massa total do Fusion: **956,5 kg** (corpos visíveis: 956,5 kg)

| Material físico | Corpos | Massa (kg) | Volume (dm³) |
|---|---:|---:|---:|
| Polipropileno | 50 | 956,54 | 1 064,00 |

| Componente | Medidas do corpo (mm) | Material | Qtd. |
|---|---|---|---:|
| 100X100X2500 +400 | 2900×100×100 | Polipropileno | 8 |
| 100x100x3100 | 3100×100×100 | Polipropileno | 22 |
| 50X50X3000 | 3000×50×50 | Polipropileno | 20 |

## Vedação 5A (módulo 1 m × 1 m)

- Documento: **vedação 5A - Módulo 1mx1m** v5 (pasta Módulo 1M - H= 1000mm) → `vedacao-5a.json`
- Caixa envolvente (corpos visíveis): **996×72×970 mm** (X×Y×Z)
- Massa total do Fusion: **19,7 kg** (corpos visíveis: 19,7 kg)

| Material físico | Corpos | Massa (kg) | Volume (dm³) |
|---|---:|---:|---:|
| Polipropileno | 6 | 14,15 | 15,74 |
| PERFIL PLÁSTICO RECICLADO | 2 | 4,96 | 5,54 |
| Aço inoxidável AISI 304 | 4 | 0,56 | 0,07 |

| Componente | Medidas do corpo (mm) | Material | Qtd. |
|---|---|---|---:|
| BARRA 40X3 150MM | 150×40×3 | Aço inoxidável AISI 304 | 4 |
| 70*40*990 | 990×70×40 | PERFIL PLÁSTICO RECICLADO | 2 |
| 85*32*970 | 970×85×32 | Polipropileno | 6 |

**Peças em aço/inox:** BARRA 40X3 150MM (150×40×3 mm) ×4 — Aço inoxidável AISI 304

## Vedação 7A (2,0 m — 7,5 ml)

- Documento: **vedação 7A 2.0mt - 7,5ml** v15 (pasta VEDAÇÃO 7A) → `vedacao-7a.json`
- Caixa envolvente (corpos visíveis): **300×7886×3558 mm** (X×Y×Z)
- Massa total do Fusion: **9 194,7 kg** (corpos visíveis: 9 194,7 kg)

| Material físico | Corpos | Massa (kg) | Volume (dm³) |
|---|---:|---:|---:|
| BETÃO C37 / C45 | 1 | 8 665,86 | 3 610,77 |
| PERFIL PLÁSTICO RECICLADO WUUD PRETO 23º | 35 | 528,81 | 545,17 |

| Componente | Medidas do corpo (mm) | Material | Qtd. |
|---|---|---|---:|
| vedação 7A 2.0mt - 7,5ml | 7886×1530×300 | BETÃO C37 / C45 | 1 |
| 100*50*3800 | 3800×97×48 | PERFIL PLÁSTICO RECICLADO WUUD PRETO 23º | 24 |
| 120x50x2020+350 -25º 12 CAIXAS 2.0mt livre | 2378×118×50 | PERFIL PLÁSTICO RECICLADO WUUD PRETO 23º | 11 |

**Materiais a verificar (não corrigidos):**
- vedação 7A 2.0mt - 7,5ml (7886×1530×300) em **BETÃO C37 / C45** — maciço de fundação modelado; entra na massa total

## Vedação 12A

- Documento: **VEDAÇÃO 12A** v5 (pasta VEDAÇÃO 12A) → `vedacao-12a.json`
- Caixa envolvente (corpos visíveis): **10042×200×1600 mm** (X×Y×Z)
- Massa total do Fusion: **2 508,7 kg** (corpos visíveis: 2 508,7 kg)
- 84 corpos com rosca modelada (malha gigante) exportados como caixa simplificada com as mesmas medidas: VARÃO M14:1, VARÃO M14:2

| Material físico | Corpos | Massa (kg) | Volume (dm³) |
|---|---:|---:|---:|
| BETÃO C37 / C45 | 1 | 1 916,31 | 798,46 |
| PERFIL PLÁSTICO RECICLADO 23º | 42 | 592,41 | 610,73 |
| Aço | 84 | 0,00 | 0,00 |

| Componente | Medidas do corpo (mm) | Material | Qtd. |
|---|---|---|---:|
| Componente2 | 800×14×14 | Aço | 84 |
| VEDAÇÃO 12A | 10042×400×200 | BETÃO C37 / C45 | 1 |
| POSTE VEDAÇÃO 12A 160X80X1200 2 M14 | 1200×156×79 | PERFIL PLÁSTICO RECICLADO 23º | 42 |

**Peças em aço/inox:** Componente2 (800×14×14 mm) ×84 — Aço

**Materiais a verificar (não corrigidos):**
- VEDAÇÃO 12A (10042×400×200) em **BETÃO C37 / C45** — maciço de fundação modelado; entra na massa total
- 84 corpos (Componente2) com massa 0 kg no Fusion — não contam para a massa

## Vedação 13A (1500 mm)

- Documento: **VEDAÇÃO 13 A 1500** v3 (pasta 1500MM) → `vedacao-13a.json`
- Caixa envolvente (corpos visíveis): **8141×761×2500 mm** (X×Y×Z)
- Massa total do Fusion: **322,6 kg** (corpos visíveis: 322,6 kg)

| Material físico | Corpos | Massa (kg) | Volume (dm³) |
|---|---:|---:|---:|
| PERFIL PRETO | 14 | 322,63 | 358,48 |

| Componente | Medidas do corpo (mm) | Material | Qtd. |
|---|---|---|---:|
| R130X2500 | 2500×130×130 | PERFIL PRETO | 7 |
| R90X3800 | 3800×89×89 | PERFIL PRETO | 6 |
| VEDAÇÃO 13 A 1500 | 8141×761×0 | PERFIL PRETO | 1 |

**Materiais a verificar (não corrigidos):**
- VEDAÇÃO 13 A 1500 / Corpo1 (8141×761×0) em **PERFIL PRETO** — corpo sem espessura (provavelmente auxiliar de desenho)

## Vedação 14A

- Documento: **VEDAÇÃO 14A** v9 (pasta VEDAÇÃO 14 A) → `vedacao-14a.json`
- Caixa envolvente (corpos visíveis): **3220×101×1000 mm** (X×Y×Z)
- Massa total do Fusion: **123,7 kg** (corpos visíveis: 123,7 kg)

| Material físico | Corpos | Massa (kg) | Volume (dm³) |
|---|---:|---:|---:|
| PERFIL PLÁSTICO RECICLADO 23º | 30 | 87,61 | 90,32 |
| PERFIL PLÁSTICO RECICLADO 23º 10% fibras | 4 | 36,06 | 37,95 |

| Componente | Medidas do corpo (mm) | Material | Qtd. |
|---|---|---|---:|
| 100X30 990mm | 990×100×30 | PERFIL PLÁSTICO RECICLADO 23º | 24 |
| 80X40 990mm | 1000×80×40 | PERFIL PLÁSTICO RECICLADO 23º | 6 |
| POSTE 90º 100X100 - 1000mm | 1000×100×100 | PERFIL PLÁSTICO RECICLADO 23º 10% fibras | 1 |
| POSTE CONTÍNUO 100X100 - 1000mm | 1000×100×100 | PERFIL PLÁSTICO RECICLADO 23º 10% fibras | 2 |
| POSTE FINAL 100X100 - 1000mm | 1000×100×100 | PERFIL PLÁSTICO RECICLADO 23º 10% fibras | 1 |

## Floreira 1A

- Documento: **FLOREIRA 1** v4 (pasta 1A) → `floreira-1a.json`
- Caixa envolvente (corpos visíveis): **570×1490×400 mm** (X×Y×Z)
- Massa total do Fusion: **74,0 kg** (corpos visíveis: 74,0 kg)

| Material físico | Corpos | Massa (kg) | Volume (dm³) |
|---|---:|---:|---:|
| Polipropileno | 43 | 74,00 | 82,31 |

| Componente | Medidas do corpo (mm) | Material | Qtd. |
|---|---|---|---:|
| 60*40*1490 | 1490×60×40 | Polipropileno | 12 |
| 60*40*325 | 325×60×40 | Polipropileno | 8 |
| 60*40*490 | 490×60×40 | Polipropileno | 12 |
| 60*40*565 | 545×60×40 | Polipropileno | 4 |
| 70*20*1410 | 1410×70×20 | Polipropileno | 7 |

## Floreira 2A

- Documento: **FLOREIRA 2** v1 (pasta 2A) → `floreira-2a.json`
- Caixa envolvente (corpos visíveis): **571×511×570 mm** (X×Y×Z)
- Massa total do Fusion: **46,3 kg** (corpos visíveis: 46,3 kg)

| Material físico | Corpos | Massa (kg) | Volume (dm³) |
|---|---:|---:|---:|
| Polipropileno | 40 | 46,30 | 51,50 |

| Componente | Medidas do corpo (mm) | Material | Qtd. |
|---|---|---|---:|
| 60*40*305 | 305×60×40 | Polipropileno | 2 |
| 60*40*445 | 445×60×40 | Polipropileno | 2 |
| 70*20*365 | 365×70×20 | Polipropileno | 2 |
| 70*20*381 | 381×70×20 | Polipropileno | 6 |
| 90*32*507 | 507×89×31 | Polipropileno | 4 |
| 90*32*509 | 509×89×31 | Polipropileno | 4 |
| 90*32*570 | 570×89×32 | Polipropileno | 20 |

## Floreira 5A

- Documento: **FLOREIRA 50X50X50** v4 (pasta FLOREIRA 5A) → `floreira-5a.json`
- Caixa envolvente (corpos visíveis): **528×491×506 mm** (X×Y×Z)
- Massa total do Fusion: **27,4 kg** (corpos visíveis: 27,4 kg)

| Material físico | Corpos | Massa (kg) | Volume (dm³) |
|---|---:|---:|---:|
| PERFIL PLÁSTICO RECICLADO 23º | 37 | 23,02 | 23,73 |
| PERFIL PLÁSTICO RECICLADO 23º 10% fibras | 8 | 4,33 | 4,56 |

| Componente | Medidas do corpo (mm) | Material | Qtd. |
|---|---|---|---:|
| 50X30X490 | 490×50×30 | PERFIL PLÁSTICO RECICLADO 23º | 3 |
| 70X20X490 | 490×68×19 | PERFIL PLÁSTICO RECICLADO 23º | 34 |
| 70X20X435 | 435×69×19 | PERFIL PLÁSTICO RECICLADO 23º 10% fibras | 8 |

## Horta acessível 1380×800

- Documento: **MESA CULTIVO** v3 (pasta HORTA ACESSIVEL 1380X800) → `horta-acessivel-1380x800.json`
- Caixa envolvente (corpos visíveis): **958×1768×1000 mm** (X×Y×Z)
- Massa total do Fusion: **161,5 kg** (corpos visíveis: 161,5 kg)

| Material físico | Corpos | Massa (kg) | Volume (dm³) |
|---|---:|---:|---:|
| Polipropileno | 49 | 161,54 | 179,68 |

| Componente | Medidas do corpo (mm) | Material | Qtd. |
|---|---|---|---:|
| 120*50*1000 | 1000×117×47 | Polipropileno | 8 |
| 120*50*1290 | 1290×117×47 | Polipropileno | 6 |
| 120*50*630 | 630×117×47 | Polipropileno | 2 |
| 120*50*770 | 770×117×47 | Polipropileno | 6 |
| 130*30*1196 | 1196×128×29 | Polipropileno | 6 |
| 130*30*335 | 335×117×29 | Polipropileno | 3 |
| 130*30*864 | 864×128×29 | Polipropileno | 3 |
| 50*30*286 | 286×48×29 | Polipropileno | 2 |
| 50*30*420 | 420×49×29 | Polipropileno | 2 |
| 50*30*864 | 864×49×29 | Polipropileno | 1 |
| 50*50*117 | 117×49×48 | Polipropileno | 2 |
| 50*50*1196 | 1196×49×48 | Polipropileno | 2 |
| 50*50*770 | 770×50×50 | Polipropileno | 4 |
| 50*50*864 | 864×49×48 | Polipropileno | 2 |

## Papeleira 3A

- Documento: **PAPELEIRA 3** v6 (pasta PAPELEIRA 3A) → `papeleira-3a.json`
- Caixa envolvente (corpos visíveis): **676×1754×721 mm** (X×Y×Z)
- Massa total do Fusion: **167,8 kg** (corpos visíveis: 167,8 kg)

| Material físico | Corpos | Massa (kg) | Volume (dm³) |
|---|---:|---:|---:|
| Polipropileno | 106 | 167,77 | 186,61 |

| Componente | Medidas do corpo (mm) | Material | Qtd. |
|---|---|---|---:|
| 150*28*102.5 X2 | 155×102×28 | Polipropileno | 1 |
| 150*28*102.5 X2 | 155×103×28 | Polipropileno | 1 |
| 150*28*161 x2 | 161×155×28 | Polipropileno | 4 |
| 150*28*505 | 505×155×28 | Polipropileno | 1 |
| 150*28*505 (1) | 505×115×28 | Polipropileno | 1 |
| 150*28*505 (2) | 505×155×28 | Polipropileno | 1 |
| 150*28*505 115 - MACHO | 505×115×28 | Polipropileno | 1 |
| 150*28*622 | 622×155×28 | Polipropileno | 2 |
| 150*28*622 (1) | 622×155×28 | Polipropileno | 2 |
| 150*28*622 115 -MACHO | 622×115×28 | Polipropileno | 2 |
| 150*28*622 v2 115 - FEMEA | 622×115×28 | Polipropileno | 2 |
| 150*28*693 | 693×155×28 | Polipropileno | 22 |
| 150*28*693 - 142 FEMEA | 693×142×28 | Polipropileno | 2 |
| 150*28*693 - 144 MACHO | 693×144×28 | Polipropileno | 4 |
| 150*28*693 - 55 FEMEA | 693×55×28 | Polipropileno | 2 |
| 70*20*1574 | 1574×85×32 | Polipropileno | 4 |
| 70*20*494 | 494×70×20 | Polipropileno | 6 |
| 70*40*494 | 494×70×40 | Polipropileno | 4 |
| 85*32*1694 | 1694×85×32 | Polipropileno | 6 |
| 85*32*366 | 366×85×32 | Polipropileno | 6 |
| 85*32*482 | 482×85×32 | Polipropileno | 6 |
| 85*32*50 | 85×50×32 | Polipropileno | 20 |
| 85*32*550 | 550×85×32 | Polipropileno | 6 |

## Papeleira 4A

- Documento: **PAPELEIRA 4** v3 (pasta PAPELEIRA 4A) → `papeleira-4a.json`
- Caixa envolvente (corpos visíveis): **60×565×730 mm** (X×Y×Z)
- Massa total do Fusion: **70,8 kg** (corpos visíveis: 14,4 kg)
- Corpos ocultos (não exportados): 45 — componentes ocultos: 135*28*660 FÉMEA, 135*28*660 MACHO, 135*28*730 FEMEA, 135*28*730 MACHO, 150*28*205, 150*28*730, 70*20*415, 70*20*509, 85*32*287, 85*32*415, 85*32*445, 85*32*50, 85*32*535mm, 85*32*565mm, BASE, LATERAL GRANDE, LATERAL PEQUENA, SUPORTE INTERIOR, TAMPA

| Material físico | Corpos | Massa (kg) | Volume (dm³) |
|---|---:|---:|---:|
| Polipropileno | 7 | 14,41 | 16,03 |

| Componente | Medidas do corpo (mm) | Material | Qtd. |
|---|---|---|---:|
| 135*28*730 FEMEA | 730×135×28 | Polipropileno | 1 |
| 135*28*730 MACHO | 730×135×28 | Polipropileno | 1 |
| 150*28*730 | 730×155×28 | Polipropileno | 2 |
| 85*32*565mm | 565×85×32 | Polipropileno | 3 |

**Materiais a verificar (não corrigidos):**
- a maior parte do modelo está oculta (45 corpos ocultos vs 7 visíveis) — a malha e a caixa envolvente só mostram uma parte do produto

## Papeleira 9A

- Documento: **PAPELEIRA 9A** v11 (pasta PAPELEIRA 9A) → `papeleira-9a.json`
- Caixa envolvente (corpos visíveis): **3800×1031×1695 mm** (X×Y×Z)
- Massa total do Fusion: **795,1 kg** (corpos visíveis: 710,5 kg)
- Corpos ocultos (não exportados): 36 — componentes ocultos: 100*30*807.5, TAMPA
- Corpos que o Fusion não conseguiu triangular (ficaram fora da malha): 10 — 90*90*920 v2:1 / Corpo2, 90*90*920 v2:1 / Corpo3, 90*90*920 v2:2 / Corpo2, 90*90*920 v2:2 / Corpo3, 90*90*920 v2:3 / Corpo2, 90*90*920 v2:3 / Corpo3, 90*90*920 v2:4 / Corpo2, 90*90*920 v2:4 / Corpo3, 90*90*920 v2:5 / Corpo2, 90*90*920 v2:5 / Corpo3

| Material físico | Corpos | Massa (kg) | Volume (dm³) |
|---|---:|---:|---:|
| PERFIL PLÁSTICO RECICLADO 23º | 136 | 710,46 | 732,44 |

| Componente | Medidas do corpo (mm) | Material | Qtd. |
|---|---|---|---:|
| 100*30*1120 | 1120×100×30 | PERFIL PLÁSTICO RECICLADO 23º | 8 |
| 100*30*3680 | 3680×100×30 | PERFIL PLÁSTICO RECICLADO 23º | 12 |
| 100*30*3740 | 3800×100×30 | PERFIL PLÁSTICO RECICLADO 23º | 11 |
| 100*30*787.5 | 788×100×30 | PERFIL PLÁSTICO RECICLADO 23º | 48 |
| 100*30*970 | 970×100×30 | PERFIL PLÁSTICO RECICLADO 23º | 24 |
| 90*90*1250 | 1250×90×90 | PERFIL PLÁSTICO RECICLADO 23º | 5 |
| 90*90*1650 | 1650×90×90 | PERFIL PLÁSTICO RECICLADO 23º | 5 |
| 90*90*760 | 760×90×90 | PERFIL PLÁSTICO RECICLADO 23º | 10 |
| 90*90*807.5 | 807×90×90 | PERFIL PLÁSTICO RECICLADO 23º | 6 |
| 90*90*807.5 | 808×90×90 | PERFIL PLÁSTICO RECICLADO 23º | 2 |
| 90*90*920 v2 | 924×90×90 | PERFIL PLÁSTICO RECICLADO 23º | 5 |

## Resguardo contentor 800 L (5 unidades)

- Documento: **RESGUARDO CONTENTOR 800 L 5 UNIDADES** v2 (pasta 5 UNIDADES) → `resguardo-contentor-800l.json`
- Caixa envolvente (corpos visíveis): **7675×1600×1400 mm** (X×Y×Z)
- Massa total do Fusion: **535,1 kg** (corpos visíveis: 535,1 kg)

| Material físico | Corpos | Massa (kg) | Volume (dm³) |
|---|---:|---:|---:|
| PERFIL PLÁSTICO RECICLADO 23º | 63 | 535,05 | 551,60 |

| Componente | Medidas do corpo (mm) | Material | Qtd. |
|---|---|---|---:|
| 100*100*1400 | 1400×100×100 | PERFIL PLÁSTICO RECICLADO 23º | 7 |
| 100*30*1600 | 1600×100×30 | PERFIL PLÁSTICO RECICLADO 23º | 28 |
| 100*30*3800 | 3800×100×30 | PERFIL PLÁSTICO RECICLADO 23º | 28 |

## Resguardo 1A (chumbada)

- Documento: **RESGUARDO 1A CHUMBADA** v11 (pasta CHUMBADA) → `resguardo-1a.json`
- Caixa envolvente (corpos visíveis): **1350×1664×1750 mm** (X×Y×Z)
- Massa total do Fusion: **182,1 kg** (corpos visíveis: 182,1 kg)

| Material físico | Corpos | Massa (kg) | Volume (dm³) |
|---|---:|---:|---:|
| PERFIL PLÁSTICO RECICLADO 23º | 35 | 182,14 | 187,77 |

| Componente | Medidas do corpo (mm) | Material | Qtd. |
|---|---|---|---:|
| 85*32*1350 | 1350×85×32 | PERFIL PLÁSTICO RECICLADO 23º | 20 |
| 85*32*1600 | 1600×85×32 | PERFIL PLÁSTICO RECICLADO 23º | 10 |
| 90*90*1400+350 | 1750×90×90 | PERFIL PLÁSTICO RECICLADO 23º | 5 |

## Resguardo 3A

- Documento: **RESGUARDO 3A** v9 (pasta RESGUARDO CONTENTOR 3A) → `resguardo-3a.json`
- Caixa envolvente (corpos visíveis): **2546×4955×1750 mm** (X×Y×Z)
- Massa total do Fusion: **160,4 kg** (corpos visíveis: 160,4 kg)

| Material físico | Corpos | Massa (kg) | Volume (dm³) |
|---|---:|---:|---:|
| Polipropileno | 20 | 160,42 | 178,44 |

| Componente | Medidas do corpo (mm) | Material | Qtd. |
|---|---|---|---:|
| 85*32*1350 | 1350×85×32 | Polipropileno | 10 |
| 90*90*1400+(350) | 1750×90×90 | Polipropileno | 10 |

## Resguardo 120 L

- Documento: **resguardo 120L** v16 (pasta RESGUARDO 120L) → `resguardo-120l.json`
- Caixa envolvente (corpos visíveis): **700×900×1380 mm** (X×Y×Z)
- Massa total do Fusion: **110,9 kg** (corpos visíveis: 108,7 kg)
- Corpos ocultos (não exportados): 6 — componentes ocultos: 50*30*250, FIXAÇÃO CHUMBADA
- Corpos que o Fusion não conseguiu triangular (ficaram fora da malha): 3 — 100*30*930:1 / Corpo2, 100*30*930:1 / Corpo3, 100*30*930:1 / Corpo4

| Material físico | Corpos | Massa (kg) | Volume (dm³) |
|---|---:|---:|---:|
| PERFIL PLÁSTICO RECICLADO 23º | 60 | 108,67 | 112,03 |

| Componente | Medidas do corpo (mm) | Material | Qtd. |
|---|---|---|---:|
| 100*30*600 | 600×100×30 | PERFIL PLÁSTICO RECICLADO 23º | 6 |
| 100*30*695 | 695×100×30 | PERFIL PLÁSTICO RECICLADO 23º | 6 |
| 100*30*700 | 700×100×30 | PERFIL PLÁSTICO RECICLADO 23º | 7 |
| 100*30*700 CHANFRE | 700×100×30 | PERFIL PLÁSTICO RECICLADO 23º | 2 |
| 100*30*930 | 924×100×30 | PERFIL PLÁSTICO RECICLADO 23º | 1 |
| 50*50*1000 | 1000×50×50 | PERFIL PLÁSTICO RECICLADO 23º | 2 |
| 50*50*120 | 120×50×50 | PERFIL PLÁSTICO RECICLADO 23º | 2 |
| 50*50*695 | 695×50×50 | PERFIL PLÁSTICO RECICLADO 23º | 1 |
| 50x50x1350 | 1350×50×50 | PERFIL PLÁSTICO RECICLADO 23º | 6 |
| 70*20*1000 | 1000×70×20 | PERFIL PLÁSTICO RECICLADO 23º | 5 |
| 70*20*120 | 120×70×20 | PERFIL PLÁSTICO RECICLADO 23º | 5 |
| 70x20x1350 | 1350×70×20 | PERFIL PLÁSTICO RECICLADO 23º | 17 |

## Compostor 1A 3×1000 L — poste centro (montagem vazia)

- Documento: **Poste Centro 100x100x1000mm** v1 (pasta COMPOSTOR 1A 3X1000L PLÁSTICO) → `compostor-1a-peca-poste-centro.json`
- Caixa envolvente (corpos visíveis): **100×100×1000 mm** (X×Y×Z)
- Massa total do Fusion: **62,0 kg** (corpos visíveis: 62,0 kg)

| Material físico | Corpos | Massa (kg) | Volume (dm³) |
|---|---:|---:|---:|
| Aço | 1 | 62,02 | 7,90 |

| Componente | Medidas do corpo (mm) | Material | Qtd. |
|---|---|---|---:|
| Poste Centro 100x100x1000mm | 1000×100×100 | Aço | 1 |

**Peças em aço/inox:** Poste Centro 100x100x1000mm (1000×100×100 mm) ×1 — Aço

**Materiais a verificar (não corrigidos):**
- Poste Centro 100x100x1000mm (1000×100×100) ×1 em **Aço** — nome de perfil, material metálico (devia ser plástico?)

## Compostor 1A 3×1000 L — poste lateral (montagem vazia)

- Documento: **Poste Lateral 100x100x1000mm** v3 (pasta COMPOSTOR 1A 3X1000L PLÁSTICO) → `compostor-1a-peca-poste-lateral.json`
- Caixa envolvente (corpos visíveis): **100×100×1000 mm** (X×Y×Z)
- Massa total do Fusion: **67,5 kg** (corpos visíveis: 67,5 kg)

| Material físico | Corpos | Massa (kg) | Volume (dm³) |
|---|---:|---:|---:|
| Aço | 1 | 67,51 | 8,60 |

| Componente | Medidas do corpo (mm) | Material | Qtd. |
|---|---|---|---:|
| Poste Lateral 100x100x1000mm | 1000×100×100 | Aço | 1 |

**Peças em aço/inox:** Poste Lateral 100x100x1000mm (1000×100×100 mm) ×1 — Aço

**Materiais a verificar (não corrigidos):**
- Poste Lateral 100x100x1000mm (1000×100×100) ×1 em **Aço** — nome de perfil, material metálico (devia ser plástico?)

## Compostor simples 1A (800×800×1000)

- Documento: **COMPOSTOR SIMPLES 1A** v4 (pasta COMPOSTOR 800X800X1000) → `compostor-simples-1a.json`
- Caixa envolvente (corpos visíveis): **800×800×774 mm** (X×Y×Z)
- Massa total do Fusion: **54,2 kg** (corpos visíveis: 54,2 kg)

| Material físico | Corpos | Massa (kg) | Volume (dm³) |
|---|---:|---:|---:|
| PERFIL PLÁSTICO RECICLADO 23º | 22 | 54,19 | 55,87 |

| Componente | Medidas do corpo (mm) | Material | Qtd. |
|---|---|---|---:|
| 130*30*800 | 800×126×29 | PERFIL PLÁSTICO RECICLADO 23º | 18 |
| 50*30*800 | 800×50×29 | PERFIL PLÁSTICO RECICLADO 23º | 4 |
