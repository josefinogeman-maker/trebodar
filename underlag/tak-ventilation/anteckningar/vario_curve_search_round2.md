# Isover Vario Xtra / XtraSafe / KM Duplex UV: sd vs mean RH curves (round 2)

Scope: find the full sd(RH) curve of Isover Vario Xtra (and siblings), as data points, from public sources. This round reused the files an earlier, interrupted run had downloaded, made about 12 targeted web searches and fetches, and downloaded 6 new documents into `downloads/r2_*`.

Labels:
- **[OFFICIAL]**: approval, datasheet or manufacturer document.
- **[GRAPH]**: read by me from a published graph, using pixel scripts where noted.
- **[EST]**: my own inference or calculation.

Files:
- CSV (rewritten, round-1 columns kept): `/home/vron/agent-jobs/39q3/research_notes/Unventilated Isover roof assessment/vario_xtra_sd_curve.csv`
  - A wide 0–100 % grid, with one column per source.
  - A long block listing every exact source point.
- Chart (3 panels, log sd): `/home/vron/agent-jobs/39q3/reports/vario_xtra_sd_curve.png`
- Scripts in `/home/vron/agent-jobs/39q3/scripts/`:
  - `r2_build_curves.py` writes the CSV and the chart.
  - `r2_kuenzel_bild3.py`, `r2_isover_se_kmduplex_z.py`, `r2_intello_curve.py` and `r2_membrain_curve.py` are the digitisers.
  - The patent figure was digitised with the earlier `patent_fig2_digitize.py`; I re-checked its axis calibration against the figure.
- Rendered images: `/home/vron/agent-jobs/39q3/work_img/r2/`
- Round-1 backups: `/tmp/vario_csv_round1_backup.csv`, `/tmp/vario_png_round1_backup.png`.
- Caution: re-running the round-1 `vario_xtra_analysis.py` would overwrite the CSV with the old layout.

---

## 1. Is a Vario Xtra–specific sd(RH) curve publicly available?

### Takeaway
**No.** No public document gives an sd(RH) curve, or more than two points, for the product sold as "Isover Vario Xtra" (SE/IE/EE/FR).

The closest data is **official three-point sd data for the German sibling Vario XtraSafe**. It comes from the DIBt general building approval (abZ) **Z-9.1-872**, which also prescribes how to build a design curve from those points. A second source is the WUFI dataset screenshot labelled "Isover Vario Xtra Safe" (round 1).

The DIBt data also explains Isover's "0.3 m at high RH". It is the **80/93 % cup value (mean ≈ 86.5 % RH)**, not the 50/93 % wet cup. This corrects a round-1 inference.

### Cited Findings
- **DIBt abZ Z-9.1-872, "Feuchtevariable Dampfbremsbahn Vario® XtraSafe"** [OFFICIAL]
  - Holder: Saint-Gobain Isover G+H AG.
  - Versions:
    - 16 Feb 2018 (file I 53-1.9.1-23/17, first approval);
    - 9 Aug 2018 (I 53-1.9.1-16/18);
    - 26 Apr 2023 (I 53-1.9.1-46/22), valid 17 Feb 2023 – 17 Feb 2028.
  - Product: "mehrschichtige Verbundfolie mit klettbarem Spezialvlies", **thickness 0.23 ± 0.05 mm**, 80 ± 10 g/m².
  - Table 1 (sd per EN ISO 12572, 23 °C), identical in all three versions:

    | Cup climate | Mean RH | Initial sd (Ausgangswert) | Aged sd (Alterungswert) | Tolerance |
    |---|---|---|---|---|
    | 0/50 % | 25 % | 23 m | 28 m | ±20 % |
    | 50/93 % | 71.5 % (2023 text: "72 %") | 0.8 m | 1.6 m | ±20 % |
    | 80/93 % | 86.5 % (2018 text: "90 %"; 2023 text: "87 %") | 0.28 m | 0.53 m | ±40 % |

  - Equivalent μ at 0.23 mm thickness [EST]: initial ≈ 100,000 / 3,500 / 1,200.
  - Section 3.1 design rule: hygrothermal simulation per DIN EN 15026 must be run **with both the initial and the aged values**.
    - "Die sd-Werte werden als Funktion über die relative Luftfeuchte dargestellt indem zwischen den drei Einzelwerten linear interpoliert wird. Eine horizontale Extrapolation erfolgt zwischen 0 % relative Luftfeuchte und dem Trockenbereichswert bei 25 % … Analog … zwischen der mittleren relativen Feuchte des höchsten Feuchtebereichswerts und dem Punkt bei 100 %."
  - Sources: [Z-9.1-872 of 16.02.2018](https://www.dibt.de/pdf_storage/2018/Z-9.1-872(1.9.1-23!17).pdf); [of 09.08.2018](https://www.dibt.de/pdf_storage/2018/Z-9.1-872(1.9.1-16!18).pdf); [of 26.04.2023](https://www.dibt.de/pdf_storage/2023/Z-9.1-872(1.9.1-46!22).pdf), pp. 3–4 and 6–7.
- **Isover Sweden and Isover datasheets** give only "Zv ≈ 800×10³ s/m, sd ≈ 25 m at low RH" and "Zv ≈ 12×10³ s/m, sd ≈ 0.3 m at high RH" for Vario Xtra (round 1). [OFFICIAL]
  - The Estonian datasheet (updated 02.03.2021) repeats the same two points. — [ISOVER Vario® Xtra (ET), puumarket copy](https://puumarket.ee/wp-content/uploads/isover_varior_xtra-et.pdf)
- **The German Vario/PV brochure (2026)** says: "Das neue Fraunhofer-Kurvenmodell bildet das Verhalten unserer feuchtevariablen Folie Vario® XtraSafe bereits realitätsnah ab" and "Der richtige Umschlag von offen zu dicht ist wichtiger als eine möglichst große sd-Spreizung." It gives no curve or parameters. — [ISOVER Vario und PV (baulinks, 14.10.2026), p. 5](https://www.baulinks.de/bkd_file/isover/Isover_Vario_und_PV_20261014.pdf)
- **The current Swedish system brochure** (PDF dated 2023) has no Z(RH) chart for Vario Xtra, only the two end points (checked p. 14 and image list). The **Feb 2015** edition still lists only Vario KM Duplex UV. — [Byggkatalogen copy 2023](https://bk-prod-app-d8gjamg5febdchf0.westeurope-01.azurewebsites.net/files/documents/dokument/707/system-fr-lufttthet-och-fuktskerhet-3.pdf); [Wayback 2015-10-10 copy](http://web.archive.org/web/20151010163307/http://www.isover.se:80/files/Isover_SE/Om_Isover/Kontakta_oss/Broschyrer_Bygg/System%20for%20lufttatning.pdf)

### Inferences
- **Isover's "≈ 25 m / ≈ 0.3 m" match the DIBt points** [EST]:
  - 25 m ≈ initial 23 m (or aged 28 m) at 25 % RH;
  - 0.3 m ≈ initial 0.28 m in the **80/93 cup (≈ 86.5 % mean RH)**.
- **This corrects round 1.**
  - Round 1 assumed "high RH" meant the 50/93 cup (71.5 %). That is wrong; at 71.5 % the approved sd is **0.8 m (initial) to 1.6 m (aged)**.
  - The round-1 "summer drying with official 0.3 m" sensitivity case is therefore optimistic for mean RH below ~85 %.
  - The round-1 "70 g/(m²·d) ↔ 0.3 m" flux consistency check was a coincidence, not proof of the cup climate.
- **Below ~65 % the WUFI curve and the DIBt design curve agree.** At 50 % RH: WUFI 12.3 m vs DIBt 11.1 m. At 60 %: 5.9 m vs 6.3 m.
- **Above 85 % they diverge.** WUFI falls to 0.04 m (μ 40 × 1 mm) while DIBt holds 0.28 m (aged 0.53 m). For summer drying peaks the WUFI dataset is the more open, i.e. less conservative, choice.

### Gaps
- The WUFI material database entry (exact μ(RH) table, thickness, dataset version) is not online.
- The Fraunhofer "Kurvenmodell" (2026, behind the PV study) has no public parameters. The brochure cites a 2026 paper, "Hygrothermische Simulation von Steildächern mit Solaranlagen", which I did not retrieve.
- The French CSTB DTA 20/14-335 (Vario / Vario Xtra / Stopvap toiture) could not be read. Both the earlier copy and a fresh Wayback copy (`downloads/r2_fr_dta`) are truncated at exactly 1 MiB with no trailer. It may contain sd at several RH values.

---

## 2. All curves found, as data points

### Takeaway
**Ten point sets plus three manufacturer graphs** were found and digitised.

Official, measured multi-point data exists for:
- Vario XtraSafe (DIBt, 3 points × initial/aged);
- Vario KM Duplex UV (DIBt, 3 × 2);
- pro clima INTELLO (DIBt) and DB+ (DIBt);
- the original PA film (Fraunhofer 1995 and 2001);
- Saint-Gobain's patent films (PA6 "Vario" vs PA666/EVOH blend).

All numbers are in the CSV long block. Tables below are per source.

### Cited Findings

**(a) Vario XtraSafe, DIBt Z-9.1-872** — see section 1.
- Design-curve values (initial / aged, linear interpolation per DIBt rule) [EST from OFFICIAL points]:

  | RH | Initial sd | Aged sd |
  |---|---|---|
  | 30 % | 20.6 m | 25.2 m |
  | 40 % | 15.8 m | 19.5 m |
  | 50 % | 11.1 m | 13.8 m |
  | 60 % | 6.3 m | 8.1 m |
  | 70 % | 1.52 m | 2.45 m |
  | 75 % | 0.68 m | 1.35 m |
  | 80 % | 0.51 m | 0.99 m |
  | 85 % | 0.33 m | 0.64 m |
  | ≥ 86.5 % | 0.28 m | 0.53 m |

**(b) Vario KM Duplex UV, DIBt abZ Z-9.1-871** [OFFICIAL]
- Holder: Saint-Gobain Isover G+H AG.
- Versions: 16 Feb 2018 (I 53-1.9.1-33/13, first approval); 9 Aug 2018 (I 53-1.9.1-15/18); 26 Apr 2023 (I 53-1.9.1-45/22).
- Product: "mehrschichtige Verbundfolie", **0.20 ± 0.05 mm**, 80 ± 10 g/m².
- EN ISO 12572, 23 °C:

  | Cup climate | Mean RH | Initial sd | Aged sd |
  |---|---|---|---|
  | 0/50 % | 25 % | 4.0 m | 5.4 m |
  | 50/93 % | 72 % | 0.53 m | 0.85 m |
  | 80/93 % | 86.5 % (2018: "90 %"; 2023: "87 %") | 0.20 m | 0.39 m |

- Tolerance ±20 % (±40 % at the wet point). Same design rule as (a).
- Sources: [Z-9.1-871 16.02.2018](https://www.dibt.de/pdf_storage/2018/Z-9.1-871(1.9.1-33!13).pdf); [09.08.2018](https://www.dibt.de/pdf_storage/2018/Z-9.1-871(1.9.1-15!18).pdf); [26.04.2023](https://www.dibt.de/pdf_storage/2023/Z-9.1-871(1.9.1-45!22).pdf)
- Datasheets for comparison [OFFICIAL]:
  - DE: "0,3 ≤ sd ≤ 5,0 (feuchtevariabel)", static sd 2.04 m — [baustoffshop copy](https://baustoffshop.de/media/pdf/isover/KM_Duplex_UV.pdf), [heinze 48323327](https://heinze.de/m2/61/65361/etc/27/48323327.pdf)
  - CZ technical sheet 2024: 0.3–5, static 2 m — [isover.cz TL 2024](https://www.isover.cz/dokumenty/technicke-listy/tl-2024-isover-vario-km-duplex-uv-cz.pdf)
  - ES: 0.3–5, "Glaser … 2,5" — [isover.es FT](https://www.isover.es/documents/ficha-tecnica/ft-vario-km-duplex-uv-isover-es.pdf)
  - EPD (heinze 48323534): "0.3 ≤ Sd ≤ 4m", 220 µm, "PA film" + "PP non woven" — [EPD](https://heinze.de/m2/61/65361/etc/34/48323534.pdf)

**(c) Vario KM Duplex UV, Isover Sweden chart "Ånggenomgångsmotstånd"** [GRAPH]
- Source chart: Z (s/m, linear axis) vs "Relativ luftfuktighet (%)", ~2012. Reproduced in Georgsdottir (LTH Helsingborg, 2012), Fig. 10, p. 19, citing isover.se "System för lufttätning", retrieved 2012-03-26.
- How it was read: the embedded image was extracted losslessly; the yellow-line centre was taken per pixel column. Conversion sd = Z × 25×10⁻⁶ m, which is Isover's own ratio (Z 200×10³ ↔ sd 5 m).
- Uncertainty: ±2,000 s/m (±0.05 m) and ±1 % RH.

  | RH % | 15 | 20 | 25 | 30 | 35 | 40 | 45 | 50 | 55 | 60 | 65 | 70 | 75 | 80 | 85 | 90 |
  |---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
  | Z (10³ s/m) | 172 | 155 | 140 | 127 | 116 | 103 | 91 | 79 | 67 | 56 | 45 | 33 | 24 | 21 | 21 | 19 |
  | sd (m) | 4.30 | 3.88 | 3.50 | 3.17 | 2.90 | 2.58 | 2.28 | 1.97 | 1.66 | 1.40 | 1.12 | 0.83 | 0.61 | 0.52 | 0.52 | 0.48 |

- The same thesis (Fig. 7) reproduces Isover's product table: "Vid låg relativ luftfuktighet: Zv=200 x 10³ s/m, Sd=5 m; Vid hög: Zv=12 x 10³ s/m, Sd=0,3 m", thickness 0.22 mm, "Non-wovenförstärkt polyamidfolie".
  - Note the chart's wet end (~0.48 m) is above the table's 0.3 m.
  - Source: [Georgsdottir 2012, LUP](https://lup.lub.lu.se/student-papers/search/publication/2797821)
- The Feb 2015 Swedish brochure: Vario KM Duplex UV "har ett Z-värde på cirka 30 000 s/m vid något öppnare struktur" (≈ 0.75 m). — [Wayback 2015 copy](http://web.archive.org/web/20151010163307/http://www.isover.se:80/files/Isover_SE/Om_Isover/Kontakta_oss/Broschyrer_Bygg/System%20for%20lufttatning.pdf)

**(d) WUFI dataset "Isover Vario Xtra Safe"** (round 1, Eriksson 2017, Fig. 3) [GRAPH]
- Unchanged values: μ 28,400 (≤ 25 %), 24,300 (40), 12,300 (50), 5,900 (60), 1,500 (70), 660 (80), 170 (85), 40 (≥ 90).
- New grid points, log-interpolated: 71.5 % → μ ≈ 1,320; 86.5 % → μ ≈ 110.
- Source: [Eriksson 2017](https://lup.lub.lu.se/student-papers/record/8921413/file/8921414.pdf)

**(e) Fraunhofer IBP, Künzel 2001, Bild 3** [GRAPH]
- Paper: "Problemlösungen für schwierige bauphysikalische Sanierungen: Variable Dampfbremse – Fallbeispiele" (talk at the 10. e.u.[z.] Baufachtagung, Hannover, 18–19 Oct 2001), p. 6.
- Figure caption: "Abhängigkeit des Diffusionssperrwertes (sd-Wert) der feuchteadaptiven Dampfbremsfolie auf Polyamidbasis von der relativen Luftfeuchte (oben: Messung bei 23°C)". The film is the PA retarder marketed as Vario KM; its thickness is not stated.
- Text: "Sperrwert zwischen ca. 4 m im trockenen Zustand und 0,1 m bei sehr hoher Feuchte".
- Ring markers located by script; ±0.05 m, ±0.5 % RH. The 90 % point overlaps the axis: ±0.05 m.

  | Mean RH % | 16.4 | 26.4 | 41.4 | 62.4 | 71.4 | ~90 |
  |---|---|---|---|---|---|---|
  | sd (m) | 4.72 | 4.61 | 3.91 | 1.11 | 0.46 | ~0.10 |

- The lower panel of the same figure gives sd vs temperature in the dry range: ~5.2 m at 10 °C, 4.7 m at 20 °C, 3.9 m at 30 °C, 2.9 m at 40 °C [GRAPH ±0.1 m].
- Source: [Fraunhofer publica](https://publica-rest.fraunhofer.de/server/api/core/bitstreams/dd49dffa-e39d-4b36-a3be-401c5ea05567/content)
- The same curve with the same description appears in Künzel, WTA-Journal 1/03, Bild 4. — [wufi.de](https://wufi.de/literatur/K%C3%BCnzel%202003%20-%20Richtiger%20Einsatz%20von%20Dampfbremsen.pdf)

**(f) IBP-Mitteilung 268 (1995), Künzel & Kaufmann, "Feuchteadaptive Dampfbremse für Gebäudedämmungen", Bild 1** [GRAPH]
- Measured "gemäß DIN 52 615 im Trocken- (3/50 % r.F.) und im Feuchtbereich (50/93 % r.F.) sowie … (33/50 % und 50/75 % r.F.)" on a film "mit einer Dicke von 50 µm". The text also says the product was "zum Patent angemeldet".
- Read from a 200-dpi render; ±0.1 m.

  | Mean RH % | 26.5 | 41.5 | 62.5 | 71.5 |
  |---|---|---|---|---|
  | sd (m) | 4.98 | 4.33 | 1.12 | 0.45 |

- Source: [IBP-Mitteilung 268](https://www.ibp.fraunhofer.de/content/dam/ibp/ibp-neu/de/dokumente/ibpmitteilungen/1-400/201-300/268_IBPmitteilung.pdf)

**(g) Saint-Gobain Isover patent US 9,719,246 B2**, "Vapour-barrier membrane based on a PA666/EVOH blend" [GRAPH]
- Dates: PCT filed 27 Feb 2013; granted 1 Aug 2017.
- Fig. 2: sd (log) vs "average relative humidity", per EN ISO 12572:2001.
  - Circles: PA666/EVOH 70/30 film, 50 µm.
  - Diamonds: "a Vario membrane … of the same thickness, consisting of a PA6 homopolymer".
- Text: at 27.5 % RH the blend is "S≈12 m", four times the known membrane's "S≈3 m". At 75 % RH both are "about 0.2 to 0.3 m". The patent names "Vario KM and Vario KM Duplex" as its PA6 products.
- Markers digitised; axis re-verified against the figure; ±5 % in sd, ±0.5 % RH.

  | Film | Mean RH % → sd (m) |
  |---|---|
  | PA666/EVOH 70/30, 50 µm | 14.2 → 40.4; 20.7 → 23.0; 27.2 → 12.1; 52.3 → 3.97; 57.3 → 3.38; 62.5 → 3.11; 63.7 → 3.06; 67.1 → 2.76; 71.9 → 0.28; 74.9 → 0.23; 80.1 → 0.20; 89.7 → 0.10 |
  | "Vario" PA6, 50 µm | 14.1 → 3.86; 20.7 → 3.72; 27.3 → 3.00; 36.2 → 2.38; 41.3 → 2.26; 46.3 → 1.70; 57.5 → 1.58; 59.9 → 1.32; 62.5 → 0.99; 63.7 → 0.92; 74.9 → 0.23 |

- Fig. 1 (text): dry-cup sd rises from ≈ 4 m (pure PA666) to > 100 m (pure EVOH); wet-cup sd from 0.2 to 0.5 m.
- Stated aim: "particularly well-suited to wetter and colder climates".
- Source: [Google Patents US9719246B2](https://patents.google.com/patent/US9719246B2/en); [PDF](https://patentimages.storage.googleapis.com/4e/60/ea/4e6cc7a3462a00/US9719246.pdf)

**(h) pro clima INTELLO / INTELLO PLUS, DIBt abZ Z-9.1-853** [OFFICIAL]
- Version of 26 Jan 2016; thickness 0.25 mm (PLUS 0.4 mm).

  | Cup climate | Mean RH | Initial sd | Aged sd |
  |---|---|---|---|
  | 0/50 % | 25 % | 34 m | 55 m |
  | 50/93 % | 71.5 % | 1.7 m | 2.0 m |
  | 85/95 % | 90 % | 0.30 m | 0.30 m |

- Source: [Z-9.1-853](https://dibt.de/pdf_storage/2016/Z-9.1-853(1.9.1-4!16).pdf)
- pro clima brochure graph (50–100 % mean RH, linear) [GRAPH ±0.15 m]: 62 % → 4.9 m; 66 % → 3.3; 70 % → 2.4; 72 % → 2.0; 76 % → 1.4; 80 % → 0.94; 84 % → 0.55; 88 % → 0.25; 90 % → 0.15; 95 % → ~0.06; 100 % → ~0.04.
  - Text in the same brochure: "bei 60 % … ca. 4 m"; "bei 70 % … 2 m".
  - The graph reads slightly above the text at 70 % (2.4 m vs 2 m).
  - Source: [pro clima System INTELLO, p. 7](https://de.proclima.com/media/downloads/IntelloSystem_1.pdf)

**(i) pro clima DB+, DIBt abZ Z-9.1-852** [OFFICIAL]
- Version of 24 Jul 2015; 0.23 mm, 190 g/m².

  | Cup climate | Mean RH | Initial sd | Aged sd |
  |---|---|---|---|
  | 0/50 % | 25 % | 4.9 m | 2.8 m |
  | 50/93 % | 71.5 % | 1.8 m | 1.4 m |
  | 83/97 % | 90 % | 0.45 m | 0.40 m |

- Source: [Z-9.1-852](https://dibt.de/pdf_storage/2015/Z-9.1-852(1.9.1-44!13).pdf)

**(j) CertainTeed MemBrain** (Saint-Gobain North America)
- Facts from the "MemBrain – Technical Notes" (PDF metadata 30 Apr 2026) [OFFICIAL]:
  - 2-mil nylon film: "looks like polyethylene, but is actually nylon-based"; "Originally developed, tested and commercialized in Europe".
  - "1 perm or less using ASTM E96, dry cup method"; "greater than 10 perms (… ASTM E96, wet cup …)".
  - "~1 perm during the winter … ~20 perm" in summer; "<1 to 35 perms".
- The schematic chart on p. 13 (perm vs "wall cavity humidity") was digitised [GRAPH, low confidence]. Conversion: sd = 3.41 m / perm, using δ_air(23 °C) ≈ 1.95×10⁻¹⁰ kg/(m·s·Pa) and 1 US perm = 57.2 ng/(s·m²·Pa).

  | RH % | 40 | 45 | 50 | 55 | 60 | 65 | 70 | 75 | 80 | 85 | 90 |
  |---|---|---|---|---|---|---|---|---|---|---|---|
  | Perm | 1.23 | 1.86 | 2.70 | 3.73 | 5.05 | 6.67 | 8.73 | 11.4 | 14.8 | 20.2 | 27.2 |
  | sd (m) | 2.78 | 1.83 | 1.26 | 0.92 | 0.68 | 0.51 | 0.39 | 0.30 | 0.23 | 0.17 | 0.13 |

  - Below ~35 % the curve is hidden behind the other lines.
  - Source: [MemBrain Technical Notes (buildsite)](https://www.buildsite.com/pdf/certainteed/MemBrain-Technical-Notes-2953551.pdf), p. 13
- A CertainTeed patent (US 10,612,251 B2, priority 2017) gives only **claimed target ranges** for its facing membrane, naming MemBrain as an example. They are not measured MemBrain data:
  - ≤ ~1 perm at 25 % RH;
  - ≤ 2.5–5 perm at 45 %;
  - 6–12 perm at 75 %;
  - ≥ 20 perm at 95 % (ASTM E96, 23 °C).
  - Source: [Google Patents US10612251B2](https://patents.google.com/patent/US10612251B2/en)

**Look-alike approvals** [OFFICIAL]
- **Superglass "Superbran Trio"**, Z-9.1-884 (25 Sep 2018): 0.20 mm, 80 g/m², sd **4.0 / 0.53 / 0.20 m (aged 5.4 / 0.85 / 0.39)**. Identical to KM Duplex UV. — [Z-9.1-884](https://www.dibt.de/pdf_storage/2018/Z-9.1-884(1.9.1-10!18).pdf)
- **ALUJET "Climajet SD VARIO"**, Z-9.1-891 (27 Jun 2019): 34 / 1.7 / 0.30 m (aged 55 / 2.0 / 0.30). Identical to INTELLO. — [Z-9.1-891](https://www.dibt.de/pdf_storage/2019/Z-9.1-891(1.9.1-14!19).pdf)

### Inferences
- **Three-point official data is the only measured, product-specific data available for XtraSafe and KM Duplex UV.** Between the points the shape is not published. The DIBt linear interpolation is a regulatory convention, not a measurement. The Fraunhofer and patent data show the real curves are S-shaped, with a step around 60–72 %.
- **The PA666/EVOH patent film has the sharpest switch** (≈ 3 m flat at 52–67 %, then 0.3 m at 72 %). Its 50 µm dry value (12 m at 27 %) is about half of XtraSafe's 23 m. A thicker or multilayer active layer in the product would explain the difference [EST].
- **The identical DIBt tables strongly suggest OEM relabelling** [EST]: Superbran Trio = KM Duplex UV film, and ALUJET Climajet SD VARIO = INTELLO.

### Gaps
- No independent (third-party) multi-RH measurement of MemBrain was found. Fechner et al. (Energy Procedia 132, 2017, "Advanced modelling of vapor resistance of moisture dependent vapor retarder", three membranes) returned 403 and was not read.
- Newer INTELLO data (ETA 2020) was not checked.

---

## 3. Product lineage: same membrane or different?

### Takeaway
Two distinct film generations:
1. **PA6 film**: Fraunhofer prototype 1995 → Vario KM → KM Duplex → **KM Duplex UV**, ≈ 4–5 m dry, ≈ 0.2–0.5 m wet. CertainTeed MemBrain is very likely the same PA6 concept.
2. **New multilayer film**: **Vario XtraSafe (DE)** and **Vario Xtra (SE/IE/EE/FR)**, ≈ 23–28 m dry. Swedish documents describe it as EVOH/PP/PA, which is consistent with Saint-Gobain's PA666/EVOH patent.

Xtra and XtraSafe probably share the functional film with different carrier fleeces. That is moderately supported, not confirmed.

### Cited Findings
- **Origin of the PA6 film:**
  - IBP 1995: the PA "feuchteadaptive Dampfbremse" was developed at IBP and "zum Patent angemeldet". — [IBP-Mitt. 268](https://www.ibp.fraunhofer.de/content/dam/ibp/ibp-neu/de/dokumente/ibpmitteilungen/1-400/201-300/268_IBPmitteilung.pdf)
  - Künzel 2001 cites "Künzel, H.M. und Kasper, F.-J.: Von der Idee einer feuchteadaptiven Dampfbremse bis zur Markteinführung. Bauphysik 20 (1998), H. 6". — [Künzel 2001](https://publica-rest.fraunhofer.de/server/api/core/bitstreams/dd49dffa-e39d-4b36-a3be-401c5ea05567/content)
- **Patent statement on the PA6 products:** "The applicant has for many years sold vapor retarder membranes based on polyamide 6 under the trade names Vario KM and Vario KM Duplex … resistance … in winter conditions … could, however, be advantageously increased with a view to use under more severe climatic conditions." — [US9719246B2](https://patents.google.com/patent/US9719246B2/en)
- **Materials:**
  - KM Duplex UV EPD: PA film + PP non-woven, 220 µm — [EPD](https://heinze.de/m2/61/65361/etc/34/48323534.pdf)
  - XtraSafe DE datasheet: "Modifiziertes Polyamid mit Polyolefinschicht", polyester Klett-fleece (round 1).
  - DIBt: "mehrschichtige Verbundfolie mit klettbarem Spezialvlies", 0.23 mm, 80 g/m².
  - Vario Xtra SE: Byggkatalogen material "EVOH/PP/PA", 0.22 mm, μ 40–27,000 "i materialdatabasen i WUFI Pro 5.3" (round 1).
  - IE 2017: "Modified multilayer film polyamide based", 0.3–20 m, static 10 m (round 1).
- **Estonian datasheet (2021):** Vario Xtra is "uus täiustatud versioon" that differs from "oma eelkäijast, ISOVER Vario® Duplex kilest" by a much larger range of vapour permeability ("Sd-väärtused on vahemikus 0,3 kuni 25 m"). — [ET datasheet](https://puumarket.ee/wp-content/uploads/isover_varior_xtra-et.pdf)
- **France:** "Membrane Vario® Xtra", DoP 0003-02, thickness 300 µm, "Sd varie … entre 0,4 et 25 m". — [Envain fiche](https://www.envain-materiaux.fr/ressources/images/articles/ficheTechnique/membrane_vario_xtra.pdf); [Samse fiche](https://private.samse.fr/catalogueWs/Fiche_technique/Fiche_technique_875377.pdf)
- **Timeline:**
  - The Isover SE Feb 2015 brochure lists only KM Duplex UV — [Wayback](http://web.archive.org/web/20151010163307/http://www.isover.se:80/files/Isover_SE/Om_Isover/Kontakta_oss/Broschyrer_Bygg/System%20for%20lufttatning.pdf)
  - Vario Xtra is in Swedish use by 2017 (Eriksson 2017 cites "Isover 2017. Produktinformation för Isover Vario Xtra").
  - XtraSafe is listed in the AIBau table of 3/2014 (round 1).
- **DIBt flyer** (VAR-DIN68800-2/FLY-001/003-JOH/1624): "Vario® XtraSafe – die Klettbare für noch mehr Sicherheit, sd = 0,3 – 25 m"; "Vario® KM Duplex UV – die Klimamembran für alle Standardaufgaben, sd = 0,3 – 5 m". — [heinze 48342154](https://heinze.de/m2/61/65361/etc/54/48342154.pdf)
- **MemBrain:** 2-mil nylon, "originally developed, tested and commercialized in Europe". — [MemBrain Technical Notes](https://www.buildsite.com/pdf/certainteed/MemBrain-Technical-Notes-2953551.pdf)

### Inferences
- **KM Duplex UV vs Xtra/XtraSafe: different films.** The dry sd differs by a factor of about 5–6 (4 m vs 23 m), with similar thickness and mass [EST, high confidence].
- **Vario Xtra (SE) vs XtraSafe (DE): very likely the same functional film** [EST, moderate confidence]. Evidence:
  - Isover Sweden's quoted μ end points (27,000 / 40) for Vario Xtra equal the WUFI dataset labelled "Vario Xtra Safe".
  - Same 0.3–25 m range; 0.22 vs 0.23 mm; static sd 10–12 vs 11.04 m.
  - Differences: carrier fleece (PP vs polyester Klett), market wording (EVOH/PP/PA vs PA + polyolefin), IE's 0.3–20 m and FR's 300 µm / 0.4–25 m.
  - The FR and IE variants may differ in lamination. That changes little in sd, because the fleeces are vapour-open.
- **Link to the PA666/EVOH patent: plausible but unconfirmed** [EST]. It rests on the EVOH content in the SE material description, the patent's "wetter and colder climates" aim, and Isover's "speciellt framtagen för kallt klimat".
- **MemBrain ≈ the PA6 film of KM Duplex** [EST]. A 2-mil (≈ 50 µm) nylon film at ≈ 1 perm dry (≈ 3.4 m) matches the patent's 50 µm "Vario" PA6 film (3.0 m at 27 %). It is **not** comparable to Vario Xtra in winter.

### Gaps
- No Isover statement explicitly says "Vario Xtra = Vario XtraSafe film". No Vario Xtra DoP lists the film composition.
- The launch year of Vario Xtra in Sweden (between 2015 and 2017) and of XtraSafe in Germany (≤ 2014) is not confirmed by a primary source.

---

## 4. Best estimate for Vario Xtra and confidence

### Takeaway
Use the **DIBt Z-9.1-872 XtraSafe points** as the primary official estimate, run with both the initial and the aged set as the approval prescribes:

| Point | Mean RH | Initial sd | Aged sd |
|---|---|---|---|
| Dry | 25 % | 23 m | 28 m |
| Wet cup | 71.5 % | 0.8 m | 1.6 m |
| 80/93 cup | 86.5 % | 0.28 m | 0.53 m |

Use the **WUFI "Vario Xtra Safe" curve** for the shape between 30 and 85 %.

Confidence:
- Winter (25–35 % mean RH): **high**. sd ≈ 18–28 m; all sources agree within ±20 %.
- Summer peaks (70–85 %): **moderate**. sd is somewhere in **0.2–2.5 m**; the sources differ by a factor of 2–4 there.

### Cited Findings
- Values read from the CSV columns (sources as in sections 1–2):

  | Mean RH | DIBt XtraSafe initial | DIBt XtraSafe aged | WUFI (d = 1 mm) | DIBt KM Duplex UV initial | DIBt INTELLO initial |
  |---|---|---|---|---|---|
  | 25 % | 23 m | 28 m | 28.4 m | 4.0 m | 34 m |
  | 35 % | 18.2 m | 22.3 m | 25.6 m | 3.3 m | 27 m |
  | 50 % | 11.1 m | 13.8 m | 12.3 m | 2.1 m | 16.6 m |
  | 60 % | 6.3 m | 8.1 m | 5.9 m | 1.4 m | 9.7 m |
  | 70 % | 1.5 m | 2.5 m | 1.5 m | 0.64 m | 2.7 m |
  | 80 % | 0.51 m | 0.99 m | 0.66 m | 0.34 m | 1.06 m |
  | 85 % | 0.33 m | 0.64 m | 0.17 m | 0.23 m | 0.68 m |
  | 90 % | 0.28 m | 0.53 m | 0.04 m | 0.20 m | 0.30 m |

### Inferences
- **For the Resö roof** (round-1 scenarios W1–W4 and S1–S5) [EST]:
  - Winter conclusions stand. Mean RH ≤ 40 % gives sd ≈ 16–28 m on every Xtra-type source.
  - Construction-moisture cases (mean RH 52–58 %) give ≈ 6–11 m on both DIBt and WUFI.
  - Summer midday drying (mean RH ~75–82 %): use **sd ≈ 0.5–1.0 m (DIBt initial–aged at 80 %)**, not the official "0.3 m". Drying peaks are then roughly 30–50 % lower than the round-1 "0.3 m" case, and close to the round-1 WUFI-curve case (0.66 m at 80 %).
- **Ageing makes the membrane tighter, not more open** (+20–100 % sd at all RH). The approval requires simulations with both sets. For summer-drying-critical roofs (NW slope), the aged set is the conservative one.
- **Contrast** [EST]:
  - KM Duplex UV is about 5–6 times more open in winter (4–5 m), so it is unsuitable as a substitute in this roof.
  - INTELLO is about 1.3–1.5 times tighter than XtraSafe across 25–80 % and has a similar wet end (0.3 m at 90 %).
  - MemBrain (≈ 3.4 m dry) behaves like KM Duplex UV, not like Vario Xtra.

### Gaps
- A Vario Xtra (SE)-specific EN ISO 12572 test at several RH levels was not found.
- The WUFI database file itself was not found.
- The exact current WUFI dataset (and whether it was updated to the "Fraunhofer-Kurvenmodell") is unknown. Isover or the WUFI database would have to supply it; per the constraints, I made no contact.
