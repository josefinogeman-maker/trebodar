# Isover Vario Xtra: sd vs relative humidity, and how it behaves in the Resö roof

Scope: Isover Vario Xtra (Saint-Gobain Sweden AB, Isover), a moisture-adaptive vapour retarder. The roof: unventilated 30° roof with SE and NW slopes, unpainted Zn-Mg steel on vapour-tight bitumen underlay on 23 mm råspont, about 400–500 mm mineral wool or loose fill, Vario Xtra, then gypsum. Resö, Bohuslän (~58.8°N).

Labels used for every number:
- **[OFFICIAL]**: manufacturer datasheet, DoP or EPD.
- **[GRAPH]**: read by me from a published graph.
- **[EST]**: my own estimate or calculation.

Files produced:
- CSV: `/home/vron/agent-jobs/39q3/research_notes/Unventilated Isover roof assessment/vario_xtra_sd_curve.csv`
- Chart: `/home/vron/agent-jobs/39q3/reports/vario_xtra_sd_curve.png`
- Scripts:
  - `/home/vron/agent-jobs/39q3/scripts/digitize_wufi_curve.py` finds the axes.
  - `/home/vron/agent-jobs/39q3/scripts/vario_xtra_analysis.py` digitises the curve, writes the CSV, runs the scenarios and draws the chart.
- Digitised source image: `/home/vron/agent-jobs/39q3/work_img/lund/emb-000.png`. It was extracted losslessly from the thesis PDF with `pdfimages`.

---

## 1. What the official documents (datasheet, DoP, EPD, test reports) state

### Takeaway
Isover never publishes a full sd(RH) curve for Vario Xtra. Every official document gives only:
- the two end points, about **sd ≈ 25 m at "low RH" and ≈ 0.3 m at "high RH"**, without saying which RH;
- a single "static" EN 1931 value of **10–12 m**.

For the full curve, every datasheet points to the WUFI material database. I found no public EN ISO 12572 test report from MPA, FIW, Fraunhofer or RISE.

### Cited Findings
- **Swedish produktblad "ISOVER VARIO XTRA"** (footer "Saint-Gobain Sweden AB, Isover 2024-05"; PDF created 2024-05-20) [OFFICIAL]:
  - Ånggenomgångsmotstånd is "Zv = ca 800 x 10³ s/m vid låg relativ luftfuktighet, Sd = ca 25 m" and "Zv = ca 12 x 10³ s/m vid hög relativ luftfuktighet, Sd = ca 0,3 m".
  - Thickness 0.22 mm. Material: "Non-wovenförstärkt polyamidbaserad folie". CE-marked to EN 13984.
  - Text: in winter, with low indoor RH, the resistance rises "till en hög nivå"; in summer, heat drives moisture inward and the resistance falls.
  - Not recommended for permanently humid rooms. Short humidity peaks in dwelling bathrooms and kitchens do not affect it.
  - Source: [Produktblad, via Byggtjänst Byggkatalogen](https://bk-prod-app-d8gjamg5febdchf0.westeurope-01.azurewebsites.net/files/documents/dokument/707/produktblad-isover-vario-xtra.pdf)
- **Byggkatalogen product entry** (page updated 2025-02-26) [OFFICIAL, manufacturer-supplied text]:
  - "μ mellan 40 vid hög fuktighet och 27000 vid låg fuktighet"
  - "ca Sd = 0,3 m vid hög luftfuktighet och 25 m vid låg luftfuktighet"
  - "Detaljerade fuktegenskaper med bl a μ-kurva finns i materialdatabasen i WUFI Pro 5.3 från Fraunhofer Institutet"
  - Material EVOH/PP/PA; thickness 0.22 mm.
  - Source: [Byggkatalogen – ISOVER Vario Xtra](https://byggkatalogen.byggtjanst.se/produkt/byggmaterial/tatskikt-tatningslist-och-tejp/fuktskyddsskikt/isover-vario-xtra-variabel-angbroms/17258)
- **Swedish Declaration of Performance / Prestandadeklaration "VarioXtra_002"** (Billesholm, 2019-03-25) [OFFICIAL]:
  - EN 13984:2013, Type B; AVCP system 3; notified body 1301 (TSUS, Bratislava).
  - **Water vapour transmission (EN 1931): "12m (-3m/+8m)"**
  - Durability of water vapour transmission after ageing: Pass.
  - Nail tear ≥ 65 N; tensile ≥ 140 / ≥ 117 N/50 mm; reaction to fire E.
  - The DoP gives no RH-dependent values.
  - Source: [DoP VarioXtra_002 (xlbygg.se copy)](https://www.xlbygg.se/media/page_attachments/11235889.pdf)
- **Isover Sweden brochure "System för lufttäthet och fuktsäkerhet"** (PDF dated 2023-06-07) repeats the produktblad end points: Zv ≈ 800×10³ s/m and sd ≈ 25 m at low RH; Zv ≈ 12×10³ s/m and sd ≈ 0.3 m at high RH. Thickness 0.22 mm. [OFFICIAL] — [Beijer copy](https://media-prod.beijerflow.com/media/medias/docus/257/718583.pdf) and [Byggkatalogen copy](https://bk-prod-app-d8gjamg5febdchf0.westeurope-01.azurewebsites.net/files/documents/dokument/707/system-fr-lufttthet-och-fuktskerhet-3.pdf)
- **Isover Byggisolering Produktguide 2026** (PDF dated 2026-03-12) [OFFICIAL]:
  - Repeats "ca 800 x 10³ s/m vid låg och ca 12 x 10³ s/m vid hög relativ luftfuktighet".
  - Its EPD line contains an apparent typo: "Sd-värde av 0,3 till 0,25 m".
  - Source: [Produktguide 2026](https://dam.pim-cps.saint-gobain.com/MAM/assets/1/F1A03FCFA4804B54B5E70973558FD5CE/doc/A801C5DFDF8844829E83565F29AC08E6/Isover_Byggisolering_Produktguide_2026.pdf)
- **EPD for Vario Xtra** gives "Dynamic diffusion equivalent air layer thickness (Sd value): 0.3 ≤ Sd ≤ 25m" and thickness 220 µm. [OFFICIAL] — [EPD via Byggkatalogen](https://bk-prod-app-d8gjamg5febdchf0.westeurope-01.azurewebsites.net/files/documents/dokument/707/epd-isover-vario-xtra-variabel-ngbroms1.pdf); also listed as [EPD-IES-0001141 on environdec](https://www.environdec.com/library/epd1141)
- **Isover Ireland "Vario Xtra" technical data** (Status February 2017, "Vario Xtra 2.1") [OFFICIAL]:
  - Dynamic sd "0.3 ≤ sd ≤ 20 (humidity variable)" to EN ISO 12572.
  - Static sd "10.0" to EN 1931, "for the calculation method according to Glaser".
  - Material: "Modified multilayer film polyamide based reinforced with specialty non-woven", PP non-woven lamination.
  - Footnote: "The water vapour diffusion resistance in dependence of the average relative air humidity is deposited in the relevant simulation software (e.g. WUFI® …)".
  - Source: [PDS Isover Ireland Vario Xtra](https://dam.pim-cps.saint-gobain.com/MAM/assets/1/F98B1BD3E734436C97DC0432DE783752/doc/14EA73EAF71C46F59DAA849BA6E9FA41/PDS-ISOVER-IRELAND-VarioXtra-Datasheet.pdf)
- **Germany: Isover G+H "Vario XtraSafe"**, the current German sibling product [OFFICIAL]. Datasheets dated Stand 21.03.24 and Stand 26.09.25:
  - "Dynamische diffusionsäquivalente Luftschichtdicke 0,3 ≤ sd ≤ 25,0 (feuchtevariabel), DIN EN ISO 12572"
  - "Statische … 11,04 m, DIN EN 13984"
  - "Wasserdampf-Durchlässigkeit ca. 70,0 bis 1,0 g/(m²·d), DIN EN ISO 12572"
  - Material "Modifiziertes Polyamid mit Polyolefinschicht und mit Spezialvlies verstärkt"; polyester velcro fleece underneath.
  - Footnote: the variable sd "kann nur mit einem dynamischen Berechnungsprogramm erfasst werden… Der Wasserdampfdiffusionswiderstand in Abhängigkeit der mittleren relativen Luftfeuchtigkeit ist in den einschlägigen Simulationssoftwares (z.B. WUFI®…) hinterlegt".
  - Warning: "Das Heizen im winterlichen Rohbau kann durch Konvektion zu kritischen Auffeuchtungen der Bausubstanz führen".
  - Sources: [Datenblatt Stand 21.03.24 (heinze)](https://www.heinze.de/m2/61/65361/etc/09/48323209.pdf); [Datenblatt Stand 26.09.25 (Saint-Gobain DAM)](https://dam.pim-cps.saint-gobain.com/MAM/assets/1/94FAA31F1B1A4B1F98818E178A10D65A/doc/AF153FBCC4544B898F53605287BEBB8C/Vario_XtraSafe.pdf); [dataholz copy 21.3.2024](https://www.dataholz.eu/fileadmin/dataholz/media/baustoffe/PDB_vario-xtrasafe_21.3.2024.pdf)
- **Swedish Projekteringsanvisning – isover vario xtra** (PDF created 2024-06-10) contains **no sd(RH) curve**. I checked both the text and the rendered page images. What it does contain:
  - a WUFI Pro 6.5 graph of temperature and RH under the råspont (east-facing roof, Göteborg);
  - the simulation assumptions;
  - a lathund (quick-reference table);
  - construction-moisture rules.
  - Source: [Projekteringsanvisning (Saint-Gobain DAM)](https://dam.pim-cps.saint-gobain.com/MAM/assets/1/3B62981E2F1545C6BDCA662FD96434C3/doc/D24C5418ECCB4680839CC904B313D68E/Projekteringsanvisning_isover_vario_xtra.pdf)

### Inferences
- **The official end points look like the two standard EN ISO 12572 cup tests at 23 °C** [EST]. The German "ca. 70 to 1.0 g/(m²·d)" lines up exactly with the sd 0.3 and 25 m end points:
  - At 23 °C, p_sat = 2808 Pa.
  - Dry cup 0/50 % (mean RH 25 %): Δp = 1404 Pa. With sd = 25 m the flux is 0.97 g/(m²·d), which is the stated "1.0".
  - Wet cup 50/93 % (mean RH 71.5 %): Δp = 1207 Pa. With sd = 0.3 m the flux is 69.5 g/(m²·d), which is the stated "70".
  - So "low RH" is most likely about 25 % mean RH and "high RH" about 71.5 % mean RH.
  - This is a consistency check, not a stated test condition. Isover does not name the cup climates in any document I found.
- **The static value (10–12 m) is a single number for Glaser-type calculations.** It should not be read as the winter in-service value.
- **The upper limit is stated three ways:**
  - Sweden: ~25 m (2023–2026 documents).
  - Ireland 2017: ≤ 20 m. AIBau (Stand 3/2014, see section 7) lists XtraSafe max as 27 m.
  - Treat the true winter value as "about 20–28 m". The difference does not matter for this roof.

### Gaps
- No public EN ISO 12572 test report (laboratory, report number, cup climates) was found. The DoP covers only EN 1931.
- The isover.se and isover.de product pages, and the French CSTB DTA 20/14-335 PDF ("Vario / Vario Xtra / Stopvap toiture"), returned HTTP 403 to automated fetches. The French DTA might contain sd at several RH values but could not be read. Its URL: https://www.isover.fr/sites/mac3.isover.fr/files/assets/MAM/assets/1/685AD1FEF78548F8B83F459A58385E12/doc/E3AEE6EA036C42EEA193E58EBB3FC0CE/DTA_20_14335_V1_VARIO_VARIO_XTRA_STOPVAP_TOITURE.pdf
- isover.no, isover.dk and isover.fi were not reached within the search budget.
- I did not get the WUFI database file itself (it is distributed with the WUFI software, not online).

---

## 2. The sd(RH) curve: data points

### Takeaway
The only published picture of the actual curve that I found is a **WUFI database screenshot labelled "Isover Vario Xtra Safe"**, reproduced in a 2017 LTH (Lund University) master's thesis (Fig. 3).

Its end points (μ ≈ 28,000 dry and μ = 40 wet) match the μ range Isover Sweden quotes for Vario Xtra from the WUFI database (27,000 and 40).

The curve stays almost flat at about 25 m up to ~40 % RH. It drops to ~12 m at 50 %, ~6 m at 55–62 %, ~1.5 m at 70 %, ~0.7 m at 80 %, and reaches its floor (μ = 40) from 90 % upward.

### Cited Findings
- Eriksson, O. (2017), *Fuktsäkerhet i parallelltak* (Examensarbete TVBH-5097, Avdelningen för Byggnadsfysik, LTH, Lund), section 2.6.1, Figur 3: "Diffusionsmotstånd som en funktion av relativ fuktighet för Isover Vario Xtra Safe. Bild hämtad från Wufi."
  - y-axis: μ ("Diffusionsmotstånd för vattenånga [-]"), log scale 10 to 100,000.
  - x-axis: RH 0 to 1.
  - The thesis text describes Vario Xtra as a polyamide foil with a non-woven carrier for low or normal humidity.
  - Source: [LUP student paper 8921414](https://lup.lub.lu.se/student-papers/record/8921413/file/8921414.pdf) (printed page 9, PDF page 21)
- Isover Sweden (Byggkatalogen text, 2025): μ = 40 at high humidity and 27,000 at low humidity; the μ-curve is in the WUFI Pro 5.3 database. [OFFICIAL] — [Byggkatalogen](https://byggkatalogen.byggtjanst.se/produkt/byggmaterial/tatskikt-tatningslist-och-tejp/fuktskyddsskikt/isover-vario-xtra-variabel-angbroms/17258)

### Digitised table [GRAPH]

**How it was read.**
- The embedded 344×279 px WUFI screenshot was extracted losslessly from the PDF.
- Axes were calibrated from the detected gridlines: RH 0 at x = 82 px, 0.2 steps every 50.2 px; μ = 10⁵ at y = 42 px, 43.9 px per decade.
- The centre of the purple line was taken in every pixel column, then interpolated in log-μ.

**Uncertainty.**
- Line thickness ±1.5 px gives about ±8 % in μ on the flat parts.
- About ±0.5 % in RH horizontally.
- In the steep parts (62–72 % and 80–90 % RH), ±0.5 % RH becomes roughly ±20–40 % in μ.
- Treat all values as ±10 % on flat parts and up to ±40 % on steep parts.

**Converting μ to sd.** The WUFI calculation thickness is not shown. sd = μ × 1 mm is an **assumption [EST]**. It gives a maximum of 28 m, close to Isover's "~25 m". The last column rescales so that the maximum is exactly 25 m.

| Mean RH (%) | μ (digitised) | sd if d = 1 mm (m) | sd scaled to 25 m max (m) |
|---|---|---|---|
| 0–25 | 28,400 | 28.4 | 25.0 |
| 30 | 26,950 | 27.0 | 23.7 |
| 35 | 25,570 | 25.6 | 22.5 |
| 40 | 24,260 | 24.3 | 21.4 |
| 45 | 18,690 | 18.7 | 16.5 |
| 50 | 12,270 | 12.3 | 10.8 |
| 55 | 6,880 | 6.9 | 6.1 |
| 60 | 5,890 | 5.9 | 5.2 |
| 65 | 3,740 | 3.7 | 3.3 |
| 70 | 1,500 | 1.5 | 1.3 |
| 75 | 980 | 0.98 | 0.86 |
| 80 | 660 | 0.66 | 0.59 |
| 85 | 170 | 0.17 | 0.15 |
| 90 | 43 | 0.043 | 0.038 |
| 95–100 | 40 | 0.040 | 0.036 |

**Approximate break points** (RH, μ) [GRAPH]: (0, 28,400), (0.27, 28,400), (0.42, ~23,600), (0.50, ~12,000), (0.57–0.62, ~5,900 plateau), (0.72, ~1,100), (0.79, ~800), (0.90, 40), (1.0, 40).

**Official anchor points** [OFFICIAL]:
- sd ≈ 25 m at "low RH" (Zv 800×10³ s/m).
- sd ≈ 0.3 m at "high RH" (Zv 12×10³ s/m).
- Static sd (EN 1931) 12 m (−3/+8) in the SE DoP; 10.0 m (IE 2017); 11.04 m (DE XtraSafe).

### Inferences
- **The screenshot and the official end points do not agree at the wet end.**
  - If "high RH" means the 50/93 wet cup (mean 71.5 %; see section 1), Isover's 0.3 m is about **4 times more open** than the WUFI curve gives at 71.5 % (~1.3 m).
  - In the reverse direction, the WUFI floor (μ 40, i.e. 0.04 m at 1 mm) is lower than the official 0.3 m.
  - No single calculation thickness reconciles μ 40 → 0.3 m with μ 27,000 → 25 m: the ratio is 675 for μ but 83 for sd.
  - Possible explanations: the WUFI dataset is a different or older measurement; it is a local-RH function rather than a cup-mean function; or it is deliberately conservative.
  - Consequence: summer drying numbers based on the WUFI curve are probably on the **conservative (slow-drying) side**. The winter "closed" behaviour (≥ 20 m below ~40 % RH) is consistent across all sources.
- **Product identity.** The curve is labelled "Vario Xtra Safe" (German product). The Swedish Vario Xtra is described as PA/EVOH film on a PP non-woven (0.22 mm, 80 g/m²); XtraSafe is "modified polyamide with polyolefin layer" on a polyester velcro fleece.
  - Similar static sd (10–12 m vs 11.04 m) and identical μ end points suggest the same functional film with a different carrier fleece.
  - This is my inference, not confirmed by Isover.

### Gaps
- No manufacturer-published sd vs mean-RH graph with points at 30/40/50/60/70/80/90 % was found.
- The exact WUFI dataset version and thickness for the Swedish "Vario Xtra" entry are unknown.
- Theses from Chalmers, NTNU and DTU that might list a Vario Xtra input table were not found within the search budget.

---

## 3. Which RH controls sd: "mean RH" convention

### Takeaway
Manufacturers quote sd against the **mean (average) RH on the two faces of the membrane**: Isover's "mittlere relative Luftfeuchtigkeit" and pro clima's "mittlere umgebende Luftfeuchte". The cup test works the same way:
- dry cup 23-0/50 → mean 25 %;
- wet cup 23-50/93 → mean 71.5 %.

### Cited Findings
- Isover DE XtraSafe datasheet: resistance "in Abhängigkeit der mittleren relativen Luftfeuchtigkeit". The Ireland datasheet says "average relative air humidity". — [heinze 48323209](https://www.heinze.de/m2/61/65361/etc/09/48323209.pdf); [IE PDS](https://dam.pim-cps.saint-gobain.com/MAM/assets/1/F98B1BD3E734436C97DC0432DE783752/doc/14EA73EAF71C46F59DAA849BA6E9FA41/PDS-ISOVER-IRELAND-VarioXtra-Datasheet.pdf)
- pro clima states INTELLO's sd at given "mittlere relative Luftfeuchtigkeit" (60 % → ~4 m; 70 % → ~2 m). Its graph axis is "mittlere umgebende Luftfeuchte [%]". — [pro clima System INTELLO brochure (PDF dated 2016-02-01)](https://de.proclima.com/media/downloads/IntelloSystem_1.pdf)

### Inferences
- **Mean RH = (RH on the room-side face + RH on the insulation-side face) / 2** [EST, following the manufacturers' convention].
- **Both faces are at almost the same temperature.** The membrane sits on the warm side behind gypsum (R ≈ 0.15 m²K/W including R_si) of a ≈ 12 m²K/W roof. Its temperature in January is therefore ≈ 20.5 °C with 21 °C indoors.
- **RH on the insulation-side face is set by the vapour pressure in the insulation.** That vapour pressure is almost uniform across the open insulation (insulation sd ≈ 0.5 m, much less than the membrane's 25 m in winter). It is governed by the moisture state of the cold råspont.
- **WUFI uses the RH of the membrane element itself.** For a one-element membrane this is close to the mean.

### Gaps
- I did not verify the EN ISO 12572 test-climate table (sets A/B/C) against the standard text in this session. The 0/50 and 50/93 climates are standard practice, and the flux check in section 1 supports them.

---

## 4. Winter behaviour in the Resö roof

### Takeaway
In normal winter use the membrane stays **closed (sd ≈ 25–28 m)**. Estimated mean RH is ~27 % at 35 % indoor RH and ~35 % at 50 % indoor RH.

The outward vapour flux into the roof is then only **~0.3–0.5 g/(m²·day)**. Over a whole heating season that is ~40–80 g/m², i.e. about **0.4–0.8 percentage points of moisture content** in 23 mm råspont.

### Cited Findings
- Isover's WUFI simulation (east-facing roof, Göteborg, diffusion-tight exterior) shows RH under the råspont at about **54–60 % in winter**, temperature roughly −8 to +15 °C. RH falls to about 40–56 % in summer as the råspont reaches ~45–53 °C peaks [GRAPH: read from the Projekteringsanvisning p. 3 figure, ±2 % RH].
  - Isover: "Norrvända tak får lite högre fuktnivå och södertak lägre fuktnivå, men får i princip samma årscykel."
  - Simulation inputs: WUFI Pro 6.5; råspont dry at 70 % RH in October; EN 13788 humidity class 1 (+2 g/m³) and class 2 (+4 g/m³); 20 °C indoors; no air leakage; metal roof absorptance 0.60 and emissivity 0.4.
  - Source: [Projekteringsanvisning](https://dam.pim-cps.saint-gobain.com/MAM/assets/1/3B62981E2F1545C6BDCA662FD96434C3/doc/D24C5418ECCB4680839CC904B313D68E/Projekteringsanvisning_isover_vario_xtra.pdf)
- Isover's description of the yearly cycle: "råsponten fuktas upp lite under vinterperioden till följd av en svag fuktdiffusion genom folien. På våren och sommaren torkar solen råsponten och fukten tar sig tillbaka genom folien till inomhusmiljön." — same source.
- Isover cites Jensen (LTH 2010) for indoor moisture supply: exhaust air max 3 g/kg on some days, 1.5–2 g/kg as a winter average. It considers EN 13788 class 2 (4 g/m³) reasonable for dwellings. — same source.

### Scenario results [EST] (from `vario_xtra_analysis.py`)

Common assumptions:
- Membrane at 20.6 °C.
- Råspont at +3 °C, with insulation-side RH there as listed. The 58 % comes from the Isover Göteborg figure.
- Insulation sd 0.5 m; gypsum and paint sd 0.15 m.
- Vapour permeability of still air δ₀ = 2.0×10⁻¹⁰ kg/(m·s·Pa).
- sd taken from the digitised curve with d = 1 mm.

| Case | Indoor | p_in (Pa) | p in insulation (Pa) | RH at membrane outer face | Mean RH | sd (m) | Δp out (Pa) | Flux (g/m²·d), + = into roof |
|---|---|---|---|---|---|---|---|---|
| W1 normal January | 21 °C / 35 % | 870 | 439 | 18 % | 27 % | 28 | 431 | +0.26 |
| W2 humid household | 21 °C / 50 % | 1243 | 470 | 19 % | 35 % | 26 | 773 | +0.51 |
| W3 construction moisture | 18 °C / 75 % | 1547 | 568 | 28 % | 52 % | 10 | 979 | +1.55 |
| W4 severe construction moisture | 18 °C / 85 % | 1753 | 644 | 32 % | 58 % | 5.9 | 1110 | +2.9 |

Sensitivity for a fixed Δp of 270 Pa [EST]:

| Membrane sd | Flux (g/m²·d) | Per 120 days (g/m²) |
|---|---|---|
| 25 m | 0.18 | 22 |
| 12 m | 0.37 | 44 |
| 6 m | 0.70 | 84 |
| 2 m | 1.8 | 211 |
| 0.3 m | 4.9 | 589 |

Råspont 23 mm × ~450 kg/m³ ≈ 10 kg/m² dry wood, so 1 %-point of moisture content ≈ 100 g/m² [EST].

### Inferences
- **The membrane is in its closed state all winter.** It is on the warm side, so both faces are at ≈ 20 °C. The insulation-side face therefore sees a low RH (≈ 15–30 %) even though the råspont itself sits at ~55–60 % or higher.
  - Mean RH stays below ~40 %, the range where the curve is flat at ≈ 25 m.
  - Even at a high indoor 50 % RH, mean RH is ≈ 35 % and the membrane is still closed.
- **Diffusion is not the main winter risk; air leakage is.** At the computed rates the råspont gains well under 1 %-point over a winter. Isover's simulations assume no air leakage and stress air-tightness. Air-tightness is a separate topic; not researched here.
- **Coastal Bohuslän helps.** Mild winters (outdoor ~0 to +2 °C) give smaller indoor/outdoor vapour-pressure differences than inland Sweden.
  - The very humid outdoor air does not matter: the exterior is vapour-tight (bitumen underlay plus metal), so outdoor RH does not enter by diffusion.

### Gaps
- Real råspont winter RH and temperature for a Zn-Mg roof at Resö are not measured. The values are taken from Isover's Göteborg east-roof simulation.
- Night-sky undercooling of a metal roof with emissivity ~0.4 (unpainted) vs 0.9 (wet or weathered) was not modelled.

---

## 5. Summer behaviour: inward drying, SE vs NW, reverse diffusion and summer condensation

### Takeaway
In summer, sun on the roof heats the råspont (peaks ~45–53 °C in Isover's Göteborg simulation). This drives vapour from the wood inward. The membrane's outer face then reaches **~90–100 % RH at midday**, mean RH reaches **~75–82 %**, and sd falls to **~0.6–1 m on the WUFI curve, or ~0.3 m by the official end point**. The roof then dries inward at a rate of **~13–33 g/(m²·day) during sunny hours**.

Daily means are near zero or slightly outward at night. The drying therefore comes in pulses: roughly **5–8 g/m² of net inward drying per sunny SE day**, which is ~10 times the winter wetting rate.

The NW slope gets about half the peak drive. It still has a clear net drying surplus in a sunny summer, but less margin.

### Cited Findings
- Isover produktblad: "På sommaren är situationen den motsatta. Värmen utifrån gör att fukt drivs ut ur konstruktionen, inåt i huset. Den variabla ångbromsen minskar då sitt ånggenomgångsmotstånd så att fukt kan vandra in mot inomhusmiljön." It also says it reduces the risk of "sommarkondens". — [Produktblad 2024-05](https://bk-prod-app-d8gjamg5febdchf0.westeurope-01.azurewebsites.net/files/documents/dokument/707/produktblad-isover-vario-xtra.pdf)
- Isover Projekteringsanvisning on orientation and colour:
  - "Takytor som vetter mot norr har svårast att torka ut under sommaren."
  - Metal roofs lie between dark and light ones; light roofs are problematic.
  - Low-pitched north roofs often work well because the sun heats them directly in high summer.
  - Shading reduces drying; the inside must stay diffusion-open (ordinary paint or paper wallpaper only).
  - Source: [Projekteringsanvisning](https://dam.pim-cps.saint-gobain.com/MAM/assets/1/3B62981E2F1545C6BDCA662FD96434C3/doc/D24C5418ECCB4680839CC904B313D68E/Projekteringsanvisning_isover_vario_xtra.pdf)
- AIBau (BBSR-funded research report, March 2014): moisture-variable retarders let the construction dry towards the interior in summer, because of their relative diffusion-openness at higher indoor humidity. The interior lining must also be diffusion-open "um diese Funktion nicht zu unterbinden". Typical behaviour: sd up to ~10 m below 40 % RH and below 1 m above ~75 % RH. — [AIBau Abschlussbericht unbelüftete Holzdächer](https://aibau.de/wp-content/uploads/2019/06/Abschlussbericht_unbelueftete_Holzdaecher_-_AIBau.pdf)

### Scenario results [EST] (from `vario_xtra_analysis.py`)

Membrane and indoor conditions as listed. Insulation-side vapour pressure is taken as the råspont value. This is an upper bound: in reality part of the drop occurs across the insulation.

| Case | Råspont (assumed) | Indoor | RH at membrane outer face | Mean RH | sd (m) | Flux (g/m²·d), − = inward drying |
|---|---|---|---|---|---|---|
| S1 SE slope, daily mean | 27 °C / 50 % | 23 °C / 60 % | 63 % | 61 % | 5.9 | −0.3 (≈ balance) |
| S2 SE slope, sunny midday | 45 °C / 45 % | 24 °C / 60 % | ≥ 100 % (140 % uncapped → condensation potential) | 80 % | 0.66 | −33 (−27 if capped at saturation on the membrane) |
| S3 NW slope, daily mean | 21 °C / 55 % | 22 °C / 60 % | 51 % | 56 % | 6.6 | +0.5 |
| S5 NW slope, sunny afternoon | 35 °C / 50 % | 23 °C / 60 % | 97 % | 79 % | 0.84 | −13 |
| S4 clear summer night | 12 °C / 75 % | 22 °C / 60 % | 40 % | 50 % | 12 | +0.7 |

- With the official sd 0.3 m instead of the curve value at the peaks: SE −23 g/(m²·d) (saturation-capped case) and NW −20 g/(m²·d). At the peak, the insulation and gypsum (≈ 0.65 m) then become a significant share of the total resistance.
- Rough sunny-day budget for the SE slope: ~6 h at ≈ −25 to −33 g/(m²·d) plus ~18 h at ≈ +0.5 to +0.7 g/(m²·d) gives **≈ −6 to −8 g/m² per sunny day**.
- If there are 50–70 such days, the inward drying capacity is roughly 300–500 g/m². Winter wetting in normal use is ~40–80 g/m².

### Inferences
- **The membrane opens in summer because of humidity on its outer face.** Indoor summer RH (~50–65 %) alone would give a mean RH of only ~55–60 %, i.e. sd ~6 m. What drives mean RH to 75–85 % is vapour pushed from the sun-heated råspont onto the membrane's outer face.
  - That is the self-regulating "reverse diffusion" mechanism Isover describes.
- **NW slope (30°, 58.8°N).** It gets less direct sun, but at 30° pitch it still receives substantial summer radiation: afternoon and evening sun from the WNW–NW in June–July, and high solar altitude.
  - The råspont therefore still warms well above room temperature on clear days. Estimated peak ~35 °C vs ~45–50 °C on the SE slope (my assumption).
  - Drying pulses are roughly half as strong and the drying season is shorter. NW is the governing slope for this design.
  - Isover's lathund gives its north / east-west / south results for 45° roofs (12 Swedish locations including Göteborg). A NW 30° roof lies between its "north" and "east/west" rows.
- **Summer condensation on the membrane is possible but brief.**
  - At sunny midday the vapour pressure from the hot råspont (~4,000+ Pa) can exceed saturation at the ≈ 24 °C membrane (~3,000 Pa). A film of condensate can then form on the insulation side of the membrane, typically for a few hours.
  - Why it normally does not cause harm:
    1. The membrane is then at its most open (sd ≲ 0.3–0.7 m), so the vapour passes on into the room instead of accumulating.
    2. The daily mean vapour pressure is roughly balanced (S1), so whatever condenses re-evaporates in the afternoon and evening.
    3. The total moisture available is only the small winter gain in the råspont (tens of g/m²).
  - A fixed-sd PE vapour barrier would trap this moisture. That is why Isover warns against substituting Vario Xtra with fixed or high-sd products: "Ångbromsar med fast ånggenomgångsmotstånd eller med variabla ångmotstånd som ligger på för hög nivå fungerar inte i denna konstruktionstyp" ([Projekteringsanvisning](https://dam.pim-cps.saint-gobain.com/MAM/assets/1/3B62981E2F1545C6BDCA662FD96434C3/doc/D24C5418ECCB4680839CC904B313D68E/Projekteringsanvisning_isover_vario_xtra.pdf)).
- **The inner lining must not block the drying path.** Any vapour-tight interior finish (vinyl wallpaper, tight paints, foil-backed boards) would cut the summer drying path.

### Gaps
- Real råspont temperatures and RH under unpainted Zn-Mg steel on the Resö SE and NW slopes are unknown. My peak values are assumptions guided by Isover's Göteborg east-roof figure.
- Fresh Zn-Mg has low solar absorptance and low emissivity. Isover itself uses absorptance 0.60 and emissivity 0.4 for "metalliska, icke patinerade" roofs. Whether this coating weathers like zinc was not checked.
- These are steady-state snapshots, not a transient WUFI run. A proper project-specific WUFI or Delphin simulation for Resö climate and the NW slope would be needed to confirm.

---

## 6. High indoor humidity during construction (and other high-RH situations)

### Takeaway
Construction moisture is the scenario that defeats a moisture-adaptive membrane in winter. Sources include screed or slab drying, wet gypsum compound, paint, and heating without ventilation.

At 18 °C and 75–85 % indoor RH the mean RH rises to ~52–58 %, sd falls to **~6–10 m**, and the outward flux rises **~6–11 times** to ~1.5–3 g/(m²·day).

Over a month that is 50–90 g/m² into a cold råspont, i.e. **+0.5–0.9 %-points of moisture content per month**. This comes on top of any already-wet timber, and convection through leaks makes it much worse.

Isover's rules:
- Keep indoor RH **below 60 %** after the membrane is installed.
- Heat only modestly (~5 °C above outdoor, 12–15 °C working temperature) and dehumidify or ventilate.
- Never leave the house heated without dehumidification ("ångbastu").
- No gas heaters.

### Cited Findings
- Isover Projekteringsanvisning, "Hantera byggfukten" [OFFICIAL]:
  - "Håll miljön inomhus under 60 % RF resterande delen av byggtiden. Det går normalt bra med en mer bekväm arbetstemperatur på ca 12–15 °C…"
  - "Man får aldrig lämna byggnaden uppvärmd och utan avfuktning/ventilation. Då blir det 'ångbastu' och stor diffusion genom folien/isoleringen vilket leder till kondens och fuktackumulering i konstruktionen."
  - Avoid gas heaters, because combustion releases water vapour.
  - Heat to ~5 °C above outdoor and dehumidify; 20 °C or more early on gives uncontrolled evaporation.
  - The råspont must be dry at the start: "det är en förutsättning att fuktkvoten i virket är låg från början".
  - Blown loose fill must be dry; never wet it for antistatic effect.
  - Do the pressure test and leak search immediately after installing the membrane.
  - Source: [Projekteringsanvisning](https://dam.pim-cps.saint-gobain.com/MAM/assets/1/3B62981E2F1545C6BDCA662FD96434C3/doc/D24C5418ECCB4680839CC904B313D68E/Projekteringsanvisning_isover_vario_xtra.pdf)
- Isover DE XtraSafe datasheet: "Das Heizen im winterlichen Rohbau kann durch Konvektion zu kritischen Auffeuchtungen der Bausubstanz führen". It refers to the leaflet "Vario® Anwendungen in winterlichen Rohbau". — [heinze 48323209](https://www.heinze.de/m2/61/65361/etc/09/48323209.pdf)
- AIBau (2014) product table lists Isover Vario KM Duplex UV with the manufacturer note "Problem: winterlicher Rohbau und Heizestriche". — [AIBau report](https://aibau.de/wp-content/uploads/2019/06/Abschlussbericht_unbelueftete_Holzdaecher_-_AIBau.pdf)
- pro clima recommendations, for context:
  - a retarder should still have sd ≥ 2 m at 60 % mean RH (INTELLO ≈ 4 m);
  - it should be protected against construction-site humidity at 70 % mean RH (INTELLO ≈ 2 m).
  - Source: [pro clima INTELLO system brochure](https://de.proclima.com/media/downloads/IntelloSystem_1.pdf)

### Inferences
- **Vario Xtra (WUFI curve) against pro clima's 60 % criterion.** It has ~5.9 m at 60 % mean RH and ~1.5 m at 70 % [GRAPH].
  - It therefore passes the "≥ 2 m at 60 %" criterion more clearly than INTELLO.
  - It is somewhat more open at 70 % mean RH, so it is somewhat more sensitive to sustained construction humidity of ≥ 80 % indoors.
  - If Isover's 0.3 m end point really applies at 71.5 % mean RH, the construction-moisture sensitivity is higher still.
  - Isover's < 60 % RH rule keeps mean RH ≲ 45 %, where sd ≥ ~18 m.
- **Practical recommendation [EST].**
  - Install the membrane only after screed and slab drying are largely complete, or dehumidify hard.
  - Log indoor RH and temperature during the build.
  - Check råspont moisture content (target ≲ 16 %, ideally ≤ 14 %) before closing.
  - Run mechanical ventilation as soon as possible.
  - Avoid winter heating without dehumidification.

### Gaps
- The German leaflet "Vario Anwendungen im winterlichen Rohbau" was not retrieved.

---

## 7. Comparison with predecessor Vario KM Duplex UV and pro clima Intello / Intello Plus (context)

### Takeaway
Vario Xtra has a wider range than its predecessor KM Duplex UV: max ~25 m vs ~5 m. That wider range is what lets Isover recommend it for compact roofs in the Swedish climate.

It is in the same class as pro clima INTELLO / INTELLO PLUS (0.25 to > 25 m). On the WUFI curves INTELLO falls off more gradually (it drops from ~25 % RH upward), while Vario Xtra holds ~25 m up to ~40 % RH and then falls steeply between 45 and 90 %.

### Cited Findings
- AIBau product table (Stand 3/2014), max sd / min sd [m]:
  - Isover Vario KM Duplex UV: 5 / 0.2 (PA, PP fleece).
  - Isover Vario XtraSafe: 27 / 0.3 (PA-PO, polyester fleece).
  - pro clima INTELLO and INTELLO plus: 25 / 0.25 (PE-C).
  - pro clima DB+: 4 / 0.6.
  - Source: [AIBau 2014](https://aibau.de/wp-content/uploads/2019/06/Abschlussbericht_unbelueftete_Holzdaecher_-_AIBau.pdf)
- pro clima INTELLO / INTELLO PLUS:
  - "feuchtevariabler Faktor 100-fach", "sd-Wert von 0,25 m bis über 25 m".
  - In winter "sd-Wert von über 25 m (Feuchtetransport pro Woche weniger als 7 g/m²)".
  - In summer "0,25 m … Feuchtetransport von über 500 g/m² pro Woche".
  - ~4 m at 60 % and ~2 m at 70 % mean RH.
  - Source: [pro clima System INTELLO (2016)](https://de.proclima.com/media/downloads/IntelloSystem_1.pdf)
- The WUFI screenshot of pro clima Intello in Eriksson (2017), Fig. 4:
  - μ ≈ 33,000 flat to ~25 % RH, then a roughly straight log-linear decline (~13,000 at 40 %, ~3,500 at 60 %, ~1,700 at 72 %), floor ≈ 300 from 90 % RH [GRAPH, coarse, ±15 %].
  - Source: [Eriksson 2017](https://lup.lub.lu.se/student-papers/record/8921413/file/8921414.pdf)
- Isover Sweden: Vario Xtra is "den senaste generationen av vario-folier … speciellt framtagen för kallt klimat som i Sverige". — [Projekteringsanvisning](https://dam.pim-cps.saint-gobain.com/MAM/assets/1/3B62981E2F1545C6BDCA662FD96434C3/doc/D24C5418ECCB4680839CC904B313D68E/Projekteringsanvisning_isover_vario_xtra.pdf)
- A German moisture-variable vapour retarder requirement for flat roofs, attributed to DIN 68800-2 and quoted in a building-physics presentation: "sd ≥ 3 m bei ≤ 45 % rel. Luftfeuchte und 1,5 m ≤ sd ≤ 2,5 m bei ≤ 70 % rel. Luftfeuchte". These values come from a secondary source and were not verified against the standard. — [Hückstädt et al., SSBS18 "Bauphysik im Holzbau – Flachdach"](https://www.schnittstelle-baustelle.de/media/downloads/SSBS18_Bauphysik_im_Holzbau-Flachdach.pdf)

### Inferences
- **Winter, below ~40 % mean RH:** Vario Xtra and INTELLO are equivalent (≈ 25 m).
- **At 45–60 % mean RH** (humid winters, construction humidity): Vario Xtra stays tighter (~6–19 m) than INTELLO (~4–8 m).
- **Above ~80 % mean RH:** the WUFI curves show Vario Xtra becoming more open than INTELLO (WUFI floors μ 40 vs 300).
- KM Duplex UV (max ~5 m) would let roughly 5 times more vapour into the roof in winter than Vario Xtra. That is why Isover says that products with different properties cannot be substituted.

### Gaps
- No official KM Duplex UV sd(RH) curve was retrieved; only max/min from AIBau 2014.
- Isover's KM Duplex information note for compact roofs (cited in isolerarna_fuktinfo) was not retrieved.
