# Site physics and practical execution: unventilated (compact) 30° roof with unpainted ZM steel, Resö (Tanum, Bohuslän)

Scope: site-specific physical inputs (solar, surface optics, climate, corrosion) and practical execution issues (råspont moisture, airtightness, hybrids, monitoring) for the proposed compact roof: unpainted ZM steel / vapour-tight bitumen underlay / 23 mm råspont / insulation (no gap) / Isover Vario Xtra / gypsum. Three side-by-side gables, 30° pitch, slopes facing SE and NW.

Labels used: **[MEASURED/OFFICIAL]** = published data or computed directly from an official dataset (PVGIS); **[ESTIMATE]** = my own calculation or engineering inference; **[VENDOR]** = manufacturer/seller claim.

Scripts (all run with `python3 -I`): `/home/vron/agent-jobs/39q3/scripts/pvgis_reso.py`, `/home/vron/agent-jobs/39q3/scripts/pvgis_tmy.py`, `/home/vron/agent-jobs/39q3/scripts/roof_surface_balance.py`. Raw downloads: `/home/vron/agent-jobs/39q3/downloads/pvgis_pvcalc/`, `/home/vron/agent-jobs/39q3/downloads/pvgis_tmy/`, `/home/vron/agent-jobs/39q3/downloads/magnelis_book/`.

---

## 1. Surface optics of unpainted ZM vs weathered ZM vs dark paint, and what it means for inward drying and condensation

### Takeaway
New unpainted zinc-based coatings are "moderately absorbing, very low-emitting" (solar absorptance ~0.6–0.65, thermal emittance ~0.04–0.13). Weathering raises both (galvanised literature: ~0.80 / ~0.28). An energy-balance estimate shows that a low-emittance bare metal roof gets **about as hot as, or hotter than, a dark painted roof in calm sun**, but stays hotter at night: undercooling under clear sky is roughly **2–5 times smaller** than for any painted roof. For this case that mostly helps (less underside condensation, less night-time wetting of the råspont), and summer inward drying is not clearly worse than for the dark roofs Isover/pro clima calculations assume. **No measured data exist for ZM/Magnelis optics specifically**, so these numbers carry real uncertainty.

### Cited Findings
- New galvanised metal: solar absorptance ≈0.65, thermal emittance ≈0.13. Weathered galvanised: absorptance ≈0.80, emittance ≈0.28 — [Solar-AC FAQ absorptivity/emissivity table](http://www.solarmirror.com/fom/fom-serve/cache/43.html) (secondary compilation) [MEASURED, secondary]
- LBNL: galvanised steel solar absorptance >0.6 and IR emittance about 0.1 (cool-roof context) — [LBNL-41294 preprint](https://escholarship.org/content/qt4r6526jf/qt4r6526jf_noSplash_ce53c21bacca045a700495eaf4ec4dea.pdf?t=p2ashy) [MEASURED, secondary]
- PNNL/FSEC field test: an unfinished galvanised roof measured emittance ≈0.04 vs Galvalume ≈0.28. The authors expected galvanised roofs to lose solar reflectance over time as the zinc oxidises — [Parker et al., PNNL/BASC](https://basc.pnnl.gov/sites/default/files/resource/ParkerD21-6.pdf) [MEASURED]
- Engineering Toolbox lists galvanised steel at ε 0.23 (new) and 0.88 (aged/"oxidised"). This conflicts with the other sources, and the 0.88 figure probably refers to heavily corroded or dirty surfaces — [Engineering Toolbox emissivity table](https://www.engineeringtoolbox.com/emissivity-coefficients-d_447.html) (conflicting secondary)
- ArcelorMittal: "Magnelis® has a naturally dark grey aspect." The brochure describes the cut-edge mechanism: red rust at cut edges first, then within "several weeks" of rain and condensation a Zn-Mg film migrates over the edge, and after more than a year the red rust disappears and white rust (zinc corrosion products) increases — [ArcelorMittal Magnelis book, p. 9 and cut-edge figure](https://industry.arcelormittal.com/repository2/fce/Brochures/Magnelis_book_EN.pdf) [VENDOR]
- Undercooling (sky-facing surfaces colder than air through long-wave loss) causes condensation, problems in well-insulated ventilated parts, and more metal corrosion. Dew formation limits how far the temperature drops — ["Undercooling: theory and consequences" (ResearchGate)](https://www.researchgate.net/publication/254935000_Undercooling_theory_and_consequences); [FSEC NightCool report](https://www.fsec.ucf.edu/en/publications/pdf/FSEC-CR-1692-07.pdf)
- For sky-exposed structures, ordinary paint has high emittance and low-emittance coatings reduce night-sky subcooling (telescope context) — [arXiv 2010.01978](https://arxiv.org/pdf/2010.01978)

### Inferences
- **[ESTIMATE] Energy balance** (`roof_surface_balance.py`): steady state, α·G = h_c(T_s−T_a) + εσ(T_s⁴−T_sky⁴), inward loss neglected. Inputs: G = 800 W/m² on the SE slope, T_a = 20 °C, sky 20 K below air.

  | Surface (α / ε) | calm, h_c=8 | moderate wind, h_c=15 | windy coast, h_c=25 |
  |---|---|---|---|
  | New ZM/galv (0.60/0.10) | 74 °C | 50 °C | 38 °C |
  | Weathered ZM, assumed (0.75/0.25) | 78 °C | 54 °C | 42 °C |
  | Dark painted (0.90/0.88) | 64 °C | 50 °C | 41 °C |
  | Light painted (0.40/0.85) | 38 °C | 32 °C | 28 °C |

  Night, clear sky, T_a = 5 °C, sky 25 K below air. Undercooling T_s−T_a:

  | Surface | h_c=3 (calm) | h_c=8 | h_c=15 |
  |---|---|---|---|
  | New ZM | −3.1 K | −1.3 K | −0.7 K |
  | Weathered ZM | −6.4 K | −2.9 K | −1.6 K |
  | Dark or light painted | −13 K | −7.7 K | −4.9 K |

- **Summer inward drying of the råspont:** inward drying is driven by high råspont temperatures (vapour pressure peaks in sun). Bare ZM is predicted to reach daytime peaks similar to dark paint (higher in calm weather, similar in wind). So the "dark roof" assumption in Isover/pro clima variable-vapour-retarder calculations is **not clearly optimistic** for bare ZM, unlike a light-painted roof (which would be clearly worse for drying). The big caveat is the NW slope, which gets about 25% less May–Sep irradiation (see Q2). The NW slope, not surface colour, is the main limit on drying.
- **Night-time and winter:** the low emittance cuts night-sky undercooling a lot. In compact roofs, undercooling-driven accumulation at the outer råspont surface is a main winter and spring risk, so a bare ZM roof should accumulate less moisture than a painted roof. This advantage shrinks as the coating weathers (ε rises) and when the surface gets dirty or salt-crusted.
- **Patina:** "patinates fairly quickly" is plausible from the vendor statements (dark grey starting appearance, white corrosion products building up over months to years). But no source found gives α/ε values for patinated ZM. The weathered-galvanised figures (α≈0.80, ε≈0.28) are the best available proxy. Use a sensitivity range of α 0.6–0.85 and ε 0.05–0.35 in any WUFI run.
- In a WUFI run, use the Magnelis-specific α/ε rather than WUFI's "dark/red/grey roof" default (α 0.9 / ε 0.9). Using the default overstates night undercooling and so is conservative for winter. It does not distort summer drying much.

### Gaps
- No measured solar absorptance or thermal emittance found for **Magnelis/ZM (Zn-Al-Mg)**, new or weathered, and no rate of change in marine exposure. A cheap on-site check is possible: an IR thermometer reading a bare sheet against a painted reference strip, though handheld IR instruments read low-ε surfaces poorly.
- No published WUFI or field study found specifically on bare/low-ε metal roofing over a compact timber roof. The searches did not reach the RISE/Lund compact-roof papers. Other researchers' downloads, e.g. `lund_eriksson2017`, `orn_geving2013` and `sbuf12321`, may contain this.

---

## 2. Incident solar radiation on the 30° SE and NW slopes at Resö (PVGIS)

### Takeaway
**[MEASURED/OFFICIAL, PVGIS-SARAH2 2005–2020].** The **SE slope receives ~1160 kWh/m²·yr and the NW slope ~770 kWh/m²·yr (66% of SE)**. In May–Sep the gap narrows (NW 580 vs SE 778 kWh/m², 75%). In Nov–Feb the NW slope gets almost nothing (4–15 kWh/m²·month), so it has very little winter and spring solar drying.

### Cited Findings
Coordinate note: PVGIS rejects lat 58.80 / lon 11.20 as "over the sea", so lat 58.80 / lon 11.18 was used (elevation 13 m, on Resö). Data: PVGIS v5.2, PVGIS-SARAH2 radiation, ERA5 meteo. Values are monthly in-plane irradiation H(i)_m in kWh/m² — [PVGIS API PVcalc](https://re.jrc.ec.europa.eu/api/v5_2/PVcalc?lat=58.80&lon=11.18&peakpower=1&loss=14&outputformat=json&raddatabase=PVGIS-SARAH2&angle=30&aspect=-45) (change `angle`/`aspect` per row; SE=−45, NW=135, S=0, horizontal angle=0)

| Plane | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | **Year** | **May–Sep** |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SE 30° (aspect −45) | 19.6 | 38.0 | 94.0 | 138.3 | 173.0 | 181.6 | 177.2 | 145.4 | 101.2 | 57.4 | 23.1 | 13.8 | **1162** | **778** |
| NW 30° (aspect 135) | 6.0 | 15.0 | 46.2 | 87.3 | 130.8 | 147.4 | 141.4 | 102.4 | 58.2 | 24.7 | 8.2 | 3.9 | **772** | **580** |
| S 30° | 23.9 | 43.4 | 104.9 | 148.8 | 181.3 | 187.8 | 184.7 | 154.0 | 110.3 | 65.0 | 27.6 | 17.0 | **1249** | **818** |
| Horizontal | 10.4 | 25.0 | 71.8 | 120.0 | 163.9 | 178.0 | 171.9 | 132.4 | 82.8 | 40.2 | 13.7 | 6.5 | **1017** | **729** |
| SW 30° (ref) | 19.8 | 37.0 | 94.8 | 141.1 | 177.2 | 185.6 | 182.2 | 148.3 | 102.2 | 56.8 | 23.4 | 13.7 | 1182 | 796 |
| NE 30° (ref) | 6.0 | 15.2 | 45.7 | 84.6 | 125.4 | 141.6 | 134.3 | 99.2 | 57.3 | 25.0 | 8.2 | 3.9 | 746 | 558 |

- ERA5 monthly mean 2 m air temperature 2010–2020 at the same point (PVGIS MRcalc), °C: Jan 0.1, Feb 0.2, Mar 2.7, Apr 6.6, May 11.4, Jun 15.1, Jul 17.1, Aug 16.3, Sep 13.3, Oct 9.0, Nov 5.0, Dec 2.5; **annual ≈8.3 °C** — [PVGIS MRcalc](https://re.jrc.ec.europa.eu/api/v5_2/MRcalc?lat=58.80&lon=11.18&horirrad=1&avtemp=1&outputformat=json&startyear=2010&endyear=2020) [MEASURED/reanalysis]

### Inferences
- NW/SE ratio by month: Dec 0.28, Jan 0.31, Mar 0.49, Jun 0.81, Sep 0.58. Moisture that builds up in the NW råspont over winter has only about 4 months (May–Aug) of meaningful solar drive to dry out. This is the key asymmetry for the risk assessment: **the NW slope is the critical one, and WUFI/pro clima checks should be run for the NW orientation**, not for south or "average".
- The NW slope still gets about 80% of the horizontal-plane irradiation in May–Aug. It is not a "north roof" in the summer sense, but it is close to a north roof from October to March.
- Because of the three side-by-side gables, any valley-facing slope parts may also be shaded by the neighbouring gable at low sun angles (morning/evening, winter). PVGIS horizon data does not capture this. **[ESTIMATE]** NW-facing parts near valleys will get less than the table shows in winter.

### Gaps
- No self-shading of neighbouring gables was modelled (would need geometry).
- The PVGIS TMY long-wave field IR(h) at this point returned implausible values (mean ~12 W/m², negatives down to −67), so it could **not** be used to estimate sky temperature or clear-night frequency. Treat that field as unreliable.

---

## 3. Local climate and exposure (Bohuslän outer coast)

### Takeaway
Resö has a mild, humid, windy maritime climate: annual mean air temperature ~8–9 °C, mean RH ~79%, mean 10 m wind ~5 m/s (strongest Oct–Mar), annual precipitation ~850 mm with an autumn maximum. Winters are mild, so the interior-to-exterior vapour drive is smaller than inland. But the outdoor air is damp almost all year, so a compact roof has less summer drying margin. Wind gives sustained pressure differences, so air leaks matter more than at sheltered sites. Atmospheric corrosivity for zinc on the outer Swedish west coast is typically **C3, locally C4** close to the shore.

### Cited Findings
- PVGIS TMY at 58.80 N, 11.18 E (ERA5-based typical months, 2005–2020) [MEASURED/reanalysis], computed in `pvgis_tmy.py` — [PVGIS TMY API](https://re.jrc.ec.europa.eu/api/v5_2/tmy?lat=58.80&lon=11.18&outputformat=json):

  | Month | T (°C) | RH (%) | Wind, 10 m (m/s) |
  |---|---|---|---|
  | Jan | −2.3 | 85 | 5.8 |
  | Feb | 2.9 | 90 | 6.3 |
  | Mar | 3.9 | 81 | 5.3 |
  | Apr | 8.2 | 75 | 3.7 |
  | May | 15.3 | 64 | 3.5 |
  | Jun | 14.8 | 79 | 4.5 |
  | Jul | 20.0 | 70 | 3.4 |
  | Aug | 16.4 | 74 | 4.8 |
  | Sep | 13.7 | 78 | 4.0 |
  | Oct | 10.7 | 86 | 6.6 |
  | Nov | 3.5 | 84 | 6.1 |
  | Dec | 1.8 | 82 | 5.9 |
  | **Year** | **9.0** | **79** | **5.0** |

  TMY months are individual real months chosen as typical, e.g. Jul 2018 was an unusually hot month. ERA5 is grid-cell reanalysis, which over a coastal cell blends land and sea. Treat it as indicative, not station data.
- Väderöarna A (SMHI station, 58.58 N, 11.07 E, ~25 km S of Resö), as presented on a third-party site: monthly precipitation from 48 mm (April) to 97 mm (October), **annual ≈854 mm**; January max ≈3.0 °C, August max ≈19.2 °C. The normal period is not stated — [dagensperspektiv.se Smögen weather page](https://dagensperspektiv.se/vader/smogen/) (secondary, unverified period)
- SMHI publishes 1991–2020 normal-value series (temperature, precipitation) per station — [SMHI normalvärden 1991–2020](https://www.smhi.se/data/temperatur-och-vind/temperatur/dataserier-med-normalvarden-for-perioden-1991-2020?l=null) (station table not retrieved)
- Väderöarna A station observations (wind/RH, live) — [vackertväder.se Väderöarna A](https://www.vackertvader.se/v%C3%A4derstation/v%C3%A4der%C3%B6arna-a); [kustväder.se Väderöarna](https://www.kustvader.se/v%C3%A4der%C3%B6arna)
- Corrosion: Nordic Galvanizers report zinc corrosion rates of **1.5–2 µm/yr in several Swedish coastal areas, = C3**, with Bohus-Malmön (Bohuslän coast) and Brest given as C3 examples. The most aggressive coastal sites reach about 2.5 µm/yr (C4), depending on wind and chloride exposure — [Nordic Galvanizers, "Varmförzinkat stål i kustmiljöer"](https://nordicgalvanizers.com/2022/01/04/varmforzinkat-stal-i-kustmiljoer-fungerar-det/?lang=sv)
- ISO 9223 zinc first-year corrosion rate bands: C3 >0.7–2.1 µm/yr, C4 >2.1–4.2 µm/yr — [Henstol: corrosivity categories and Z/ZM coatings](https://henstol.pl/en/knowledge-base/corrosivity-categories-zinc-coating/); [Zinkinfo Benelux](https://www.zinkinfobenelux.com/en/technical-info-sheet-10/)
- Magnelis expected coating design life (time until undamaged coating is consumed), ArcelorMittal: **ZM310 (25 µm/side): C3 30 to >50 yr; C4 15–30 yr; C5 8–15 yr.** ZM430: C3 40 to >50; C4 20–40; C5 10–20 — [ArcelorMittal Magnelis book, p. 19](https://industry.arcelormittal.com/repository2/fce/Brochures/Magnelis_book_EN.pdf) [VENDOR]
- Lindab's guarantee excludes steel closer than 300 m from sea with high salinity (guarantee context for GreenCoat products) — via search summary of [Lindab documents](https://www.lindab.se/globalassets/commerce/lindabwebproductsdoc/assets/production/mge0mwzjmgmtzmu4zc00nmuwlthim2ytodcxmdy4ymzkntk0/5250182415183917907/profiled_sheeting_assembly_se.pdf?v=1739665982) (exact clause not verified in the document)

### Inferences
- **[ESTIMATE] Corrosivity:** an exposed site on Resö is most likely **C3–C4**. If it is within a few hundred metres of open sea with surf/spray and no shelter, assume C4. With ZM310 that gives **15–30 yr** design life for an unpainted roof on the vendor's own figures, against 30 to >50 yr at C3. That affects lifetime more than any moisture question. ZM430/ZM620 or a painted ZM-based product would improve it. (Unsourced background, verify: Skagerrak surface water is considerably more saline than the Baltic, so Baltic-coast corrosion experience may not transfer.)
- **Condensation drive:** mean Jan–Feb outdoor temperature is about 0–3 °C (vs −5 to −10 °C inland in Norrland), so the winter interior-to-exterior vapour pressure difference is moderate. But outdoor RH sits at 80–90% from October to March, and the rain maximum is in autumn. The råspont therefore starts winter close to its equilibrium with damp air (about 16–20% moisture content) and has little margin.
- **Summer drying:** July/August RH of about 70–75% and mean temperature around 16–17 °C mean the outdoor air dries less than inland Swedish summers do. Inward drying through Vario Xtra relies on solar-heated råspont (Q1/Q2), which is weaker on the NW slope.
- **Wind and air leakage:** a 5 m/s mean (6–6.6 m/s Oct–Feb) at an exposed site with no trees gives frequent wind pressures of roughly 10–30 Pa on the envelope, up to about 100+ Pa in storms (q = ½ρv²: 10 m/s ≈ 60 Pa; 15 m/s ≈ 140 Pa; real roof pressure coefficients vary). **[ESTIMATE]** Combined with stack effect in a 1.5-storey house (warm air at the top of the roof slope), any leak in the Vario Xtra layer will be driven harder and longer than at a sheltered inland site. Interior air can then deposit moisture straight onto the cold råspont underside. In a compact roof that is a much bigger risk than vapour diffusion.
- **Wind-driven rain during construction:** with an autumn rain maximum (about 90–100 mm/month Sep–Nov) and strong onshore winds, any råspont left uncovered even for a day or two in autumn can take up a lot of water. Schedule roofing for late spring/summer, and lay the underlay the same day as the råspont.

### Gaps
- Official SMHI 1991–2020 normals for Väderöarna/Måseskär/Strömstad (temperature, RH, wind, driving rain) were not retrieved. The SMHI open-data API (opendata-download-metobs.smhi.se) would provide them.
- No driving-rain index (ISO 15927-3) found for the site.
- No local measured chloride deposition / ISO 9223 classification for Resö found. The search reached no RISE/KIMAB corrosion map.
- The clear-night frequency could not be estimated (the PVGIS IR field was unreliable).

---

## 4. Condensation under metal roofing, ZM underside and white rust, and the role of the vapour-tight underlay

### Takeaway
Any metal sheet exposed to the night sky can drop below dew point, ventilated or not. In a ventilated roof, condensate on the underside of the sheet drips onto the underlay. In a compact roof where the steel sits directly on bitumen underlay over råspont, there is (ideally) no air volume to condense from. That is good, but any water that gets in (leaks, wind-driven rain at laps, condensed construction moisture) dries only slowly. Manufacturers (Plannja) stress good ventilation as a premise and advise against anti-condensation felt on insulated roofs. No ZM-specific rule requiring a ventilated underside was found. The bitumen underlay protects the råspont from water from above. It does not protect it from moisture coming from below.

### Cited Findings
- Plannja: good ventilation is "an important premise for function". Its FAQ says anti-condensation coating/felt (kondensskydd) is **not recommended for insulated roofs or where sufficient ventilation cannot be achieved** — [Plannja FAQ](https://www.plannja.se/konsument/support/faq)
- Plannja installation guide 2026 (pannplåt): lay on tongue-and-groove boards or plywood ≥17 mm with underlay of at least **YAP 2200** or Plannja Acticon Coverall. On battens: batten width ≥70 mm, c/c ≤500 mm — [Plannja monteringsanvisning 2026](https://www.plannja.se/docs/default-source/documents-se/montering-uppdelade-2020/se-plannja-montering-pannplat-2026-1.pdf?sfvrsn=17639080525318400000)
- A TEO publication argues that condensation under sheet metal is primarily a design fault and that the underlay felt is "only there as protection during construction", not a condensation protection — [Plåt och kondens – TEO (mirror)](https://nanopdf.com/download/plt-och-kondens-teo_pdf) (older document, mirror site)
- ArcelorMittal positions Magnelis for roofs and profiles in aggressive environments such as marine areas, and as "high humidity"-resistant. Cut edges self-heal through Zn-Mg film migration "subjected to rain and condensation". The brochure claims a large improvement in white-rust resistance over galvanised (salt-spray context) — [ArcelorMittal Magnelis book, pp. 9, 51, 57](https://industry.arcelormittal.com/repository2/fce/Brochures/Magnelis_book_EN.pdf) [VENDOR]
- MetFloor data sheet: Magnelis ZM310 rated >30 yr for **C4 interior** (frequent condensation) — [Northern Steel Decking MetFloor-Magnelis sheet](https://northernsteeldecking.co.uk/wp-content/uploads/2019/06/MetFloor-Magnelis-ZM310-Data-Sheet.pdf) [VENDOR]
- BEVEGO Magnelis sheet: keep the material dry and prevent condensation during transport and storage — [BEVEGO E35 Magnelis](http://bevego.scene7.com/is/content/BEVEGO/PDF%20katalog/Byggpl%C3%A5t/Magnelis%20Pl%C3%A5t/E35%20-%20EN.pdf) [VENDOR]
- Building-science comment: if a roof assembly has an air space under metal roofing, expect condensation on the underside of the metal under some weather conditions — [GreenBuildingAdvisor, Night Sky Radiation](https://www.greenbuildingadvisor.com/article/night-sky-radiation)
- Swedish contractor blogs (low-quality, marketing-oriented, but consistent) recommend an unbroken ventilated gap of 25–50 mm from eaves to ridge, built with battens, and a diffusion-open underlay on battened roofs — e.g. [Plåtslagare Hägersten blog](https://platslagare-hagersten.se/blogg/kondens-under-plattaket-sa-loser-du-problemet-med-ratt-underlag-ventilation-och-isolering/) (low-authority)

### Inferences
- **[ESTIMATE] Underside of the sheet in the compact build-up:** with standing-seam or panel sheet laid directly on bitumen underlay, there are only small air pockets (profile ribs, seams). Condensation there is limited by the small air volume. The low-ε bare ZM undercools much less than painted steel (Q1), further cutting dew frequency. Residual moisture trapped between the sheet and underlay is the white-rust risk. Wet storage stain on the underside comes from stacking or trapped water, not from airflow alone. ZM's better white-rust resistance (vendor claim) helps.
- **White rust and "does ZM need a ventilated underside?":** no source requires it. The general guidance is that zinc coatings need cycles of wetting and drying to form a stable carbonate patina, and that persistent wetness without air access gives white rust. **Bare (unpainted) ZM is therefore more sensitive than painted sheet to a permanently damp underside.** Check this with the specific roofing supplier (e.g. which Swedish supplier rolls the ZM sheet, and their warranty for direct-on-underlay installation at a coastal site).
- **Does the vapour-tight underlay protect the råspont?** It protects from above: rain, condensate dripping from the metal, wind-driven rain through seams. But the råspont then sits between two vapour-retarding layers (bitumen outside, Vario Xtra inside). It can dry only inward, through the insulation and Vario Xtra, and only when warmed by the sun. The underlay also stops the råspont from drying outward in spring and autumn. That is the core trade-off of the compact roof, and it makes the build-moisture and airtightness questions (Q5, Q6) decisive.
- **Leaks:** a leak in a compact roof does not show up as drips inside quickly. Water spreads in the råspont/insulation interface. This argues for monitoring (Q8), especially at valleys and penetrations.

### Gaps
- Lindab, Plannja, ArcelorMittal and Rheinzink guidance specific to **unpainted ZM directly on råspont + bitumen underlay without a ventilated gap** was not found. Rheinzink-style structured underlays (e.g. separating/drainage mats under standing seam) are standard practice for zinc roofing in Germany. Their applicability to ZM steel and Swedish practice was not verified.
- No data found on how often underside condensation occurs for low-ε sheet laid directly on underlay.

---

## 5. Råspont moisture during construction

### Takeaway
Industry limits: **target moisture content ≤16%** (råspont as delivered, dried per SS-EN 14298) and **surface moisture content ≤18% when the underlay/sealing layer is applied** (AMA Hus HSD/GSN, TräGuiden, Icopal). For a compact roof, where the råspont can dry only slowly inward, aim lower (**≤15–16% throughout the thickness**) and close up only after verified dry readings. Measure with a resistance meter with insulated hammer electrodes, correcting for species and temperature.

### Cited Findings
- Surface moisture content at enclosure ≤18% (AMA Hus HSD/GSN). Råspont target moisture content ≤16%, drying quality per SS-EN 14298 — [Mataki projekteringsunderlag listtak](https://mataki.se/teknik/yttertak/listtak/projekteringsunderlag); [Trebolit listtak](https://trebolit.se/listtak); [Tätskiktsgarantier, Riktlinjer för taktäckningar 2015](https://storagetatskiktsg.blob.core.windows.net/files/media/wptl0dc2/tatskiktsgarantier-riktlinjer-2015-web.pdf)
- Wood that has become wet must be dried or discarded, and this confirmed and documented, before the sealing layer is installed — [Tätskiktsgarantier Riktlinjer 2015](https://storagetatskiktsg.blob.core.windows.net/files/media/wptl0dc2/tatskiktsgarantier-riktlinjer-2015-web.pdf) (via search summary)
- Råspont that is too wet can cause wrinkling (veckbildning) of the roofing and damage — [Mataki](https://mataki.se/teknik/yttertak/listtak/projekteringsunderlag)
- Retail råspontlucka spec: target moisture content 16–18% — [Byggmax råspontlucka](https://www.byggmax.se/r%C3%A5spontlucka-p08254361) [VENDOR] (higher than the AMA/garanti limit)
- Measurement: the oven-dry method is the reference. On site, use a resistance moisture meter with **insulated hammer electrodes**. Such meters cannot measure above fibre saturation (~30%). Field accuracy is about ±2.6 percentage points — [TräGuiden](https://www.traguiden.se/om-tra/materialet-tra/traets-egenskaper-och-kvalitet/fuktegenskaper1/tra-och-fukt/) (via search summary); [Svenskt Trä, Fuktkvot](https://www.svenskttra.se/trafakta/allmant-om-tra/tra-och-fukt/)
- Hammer electrodes should be ≥25 mm long for building timber. Capacitive meters are for quick scanning only, with suspect points verified by resistance meter — [RISE/Riksbyggen "Fukt i trä för byggindustrin"](https://ri.diva-portal.org/smash/get/diva2:961338/FULLTEXT01.pdf)

### Inferences
- **[ESTIMATE] Measurement practice for 23 mm råspont:** insulated pins driven to about 1/4–1/3 thickness (≈6–8 mm) give the "average" moisture content. Uninsulated pins or shallow readings mostly give the surface value. Set the meter for spruce/pine and correct for temperature (resistance meters typically read about 1 percentage point high per ~10 °C below 20 °C; use the meter's built-in correction). Take readings on several boards per roof face, including the NW faces and board ends near eaves and valleys. Document with photos and dates.
- **Rain before underlay:** a short shower on the face of planed råspont mostly wets the surface (top few mm) and can dry in a day or so of sun and wind. Prolonged or driven rain, standing water at valleys, or water entering tongue-and-groove joints can push the moisture content above 20–25%, which may take weeks to dry. In a compact roof, that water would otherwise have to leave inward through the Vario Xtra over at least one summer. **Do not lay the underlay on wet råspont.** Use same-day underlay or temporary tarpaulins, and lay the bitumen underlay in sections as boarding proceeds.
- Check delivered moisture content on arrival. Store råspont off the ground, covered, ventilated. Retail stock specified at "16–18%" may already exceed what a compact roof should be closed in with.
- The whole insulation package (mineral wool) should also be dry. Wet wool installed under a compact roof adds water that can only leave inward.

### Gaps
- No Swedish guidance found giving a **specific lower moisture content limit for compact roofs** (beyond the generic ≤18% surface / ≤16% target). Isover's own compact-roof instructions may give one; other researchers have Isover material (`se_produktguide2026`, `ie_vario_guide`).
- No quantitative drying-time data found for 23 mm råspont after rain wetting under Bohuslän conditions.
- The temperature-correction figure above is from general meter practice, not from a retrieved source.

---

## 6. Airtightness: targets, Vario Xtra sealing, testing, service cavity

### Takeaway
In a compact roof, airtightness of the Vario Xtra layer matters more than diffusion. Convective leakage can carry orders of magnitude more moisture than diffusion and deposits it straight on the cold råspont. Typical Swedish project requirement: q50 ≤0.5 l/s·m² (passive-house practice ≈0.3). For a compact roof at an exposed windy site, aim for ≤0.3 l/s·m² and verify with a blower-door test plus leak search **before** gypsum. Strongly recommended: a service/installation cavity (battens inside the Vario Xtra) so that no electrical boxes or cables penetrate the membrane.

### Cited Findings
- A common Swedish project requirement: air leakage at 50 Pa (q50) not to exceed **0.5 l/s·m²**. SS-EN 13829 (now superseded by SS-EN ISO 9972) is used for pressure testing — [Upphandlingsmyndigheten, Lufttäthet basnivå](https://www.upphandlingsmyndigheten.se/kriterier/bygg-och-fastighet/lokaler-ombyggnad/entreprenad---utforandeentreprenader/lufttathet---utforandeentreprenader/basniva/) (via search summary)
- Test when the envelope is complete but before finishes hide leaks. A pressure test gives only a total. Leaks must be located with a separate leak search (smoke / thermal camera) — [Björklidens provtryckning](https://www.bjorklidens.se/tjanster/provtryckning/); [LTH thesis, Lufttätning av utfackningsväggar på JM](https://lup.lub.lu.se/luur/download?func=downloadFile&recordOId=7852338&fileOId=8961846)
- Isover recommends placing the membrane inside the innermost framing layer, i.e. a separate installation layer — [Isover, System för luft- och fukttätning 2016-09](https://www.isover.se/documents/broschyr/system-for-luft-o-fukttatning-2016-09.pdf)

### Inferences
- **[ESTIMATE] Why q50 matters more here:** a single unsealed gap of a few mm along a wall–roof junction, under sustained wind suction on the leeward slope plus stack effect, can deliver hundreds of grams of water per day to the råspont underside in winter. Diffusion through a sound Vario Xtra is grams per m² per month.
- **Practical checklist (compact roof):**
  - Continuous Vario Xtra with all laps taped with Isover's system tape (Vario KB1 / Vario Multitape-type products).
  - Membrane joined to the walls' air/vapour barrier with system tape or sealant (Vario DS / DoubleFit-type) onto clean, primed substrates.
  - Purlins, beams and steel penetrating the membrane wrapped and taped.
  - Pipe and vent penetrations with prefabricated collars.
  - Ridge and valley junctions (three gables mean inside valley lines and wall/gable intersections) detailed in drawings before building.
  - No recessed downlights in the roof plane.
  - Run the blower-door test at both positive and negative pressure. Do the leak search at −50 Pa with thermal camera/smoke **after the membrane and service cavity battens are installed and before gypsum**.
  - Re-test at completion.
- **Service cavity:** 45 mm battens inside the Vario Xtra (insulated or not) hold all electrical work. Cost is small compared with the risk.
- Exposed site with no trees: consider a higher-quality wind-tightness detail at eaves and the gable tops too. That protects the insulation from wind-washing, a separate issue from the interior air barrier.

### Gaps
- Exact current Isover Sweden tape and sealant product names and their approved substrates were not verified here. The Isover documents in `downloads/` (e.g. `se_produktguide2026`, `se_brochure2016`) should be checked.
- No Swedish source found that specifies a **stricter** q50 for compact roofs specifically. The ≤0.3 target is my recommendation (passive-house practice), not a code requirement.

---

## 7. Hybrid options and the three-gable geometry

### Takeaway
The site and geometry favour options that keep a ventilated or drainage layer **directly under the metal** while keeping the råspont warm or dry-able. The three side-by-side gables create two long valleys (ränndalar). Valleys are where a traditional ventilated cold-side roof is hardest: air can enter at eaves but cannot exit at the valley, and the ventilated bays between rafters end blind at the valley rafters. A fully compact roof avoids that problem entirely, which is a real advantage, but it puts all the burden on build moisture and airtightness. Options (c), (d) and (e) give most of the risk reduction for moderate extra cost.

### Cited Findings
- Plannja accepts pannplåt on battens (batten width ≥70 mm, c/c ≤500 mm) as well as on råspont + YAP 2200-class underlay — [Plannja monteringsanvisning 2026](https://www.plannja.se/docs/default-source/documents-se/montering-uppdelade-2020/se-plannja-montering-pannplat-2026-1.pdf?sfvrsn=17639080525318400000)
- Plannja: good ventilation is a premise for function, and anti-condensation felt is not recommended on insulated roofs or without ventilation — [Plannja FAQ](https://www.plannja.se/konsument/support/faq)
- Swedish practice for ventilated roofs: an unbroken gap from eaves to ridge, built with battens or air-gap boards, not blocked by insulation — [Plåtslagare Hägersten blog](https://platslagare-hagersten.se/blogg/kondens-under-plattaket-sa-loser-du-problemet-med-ratt-underlag-ventilation-och-isolering/) (low-authority)

### Inferences (all [ESTIMATE] – engineering assessment, not from sources)

**(a) Ventilate the NW slopes, compact on the SE slopes**
- Pro: puts the extra margin where Q2 shows the drying deficit (NW gets 66% of SE annually and about 30% in winter).
- Con: two systems on one roof means double detailing. With three gables, every valley has an SE slope on one side and an NW slope on the other. The NW ventilation channels end at the valley, so the valley cannot act as an outlet. You would need ventilation through the ridge only, with eaves inlets. NW-slope channels that end at a valley rafter (jack rafters) are dead-ended.
- Verdict: possible, but complex. Mixed systems invite mistakes at the transitions. Not recommended unless the roof plan has continuous NW slopes from eaves to ridge with no valley interruption.

**(b) Ventilated roof (the "alternative" build-up) but with Vario Xtra instead of a PE vapour barrier**
- Pro: Vario Xtra adds inward drying capacity for the insulation and gives a good, tested airtight layer. Low risk.
- Con: the valley ventilation problem stays. The bays next to valleys get poor flow, and those are exactly where snow and water collect. Needs ventilated valley details (offset counter-battens, valley vents) or accepting reduced-flow zones. Thicker build-up at the same U-value, plus the wind barrier board.
- Verdict: the robust "standard" choice. Valley detailing is the main design task.

**(c) Compact insulation + vapour-open board/underlay + counter-battens/ventilated layer directly under the metal**
- Build-up: metal on battens or råspont, then counter-battens (ventilated 25–45 mm layer), then a diffusion-open roof underlay or open-diffusion sheathing (e.g. wood-fibre or gypsum wind board) directly on the rafters, full-fill insulation, Vario Xtra.
- Pro: removes the vapour-tight bitumen layer from the cold side, so the råspont/sheathing can dry outward into the ventilated layer. Underside condensation from the metal drains in the ventilated gap. Counter-battens can run straight from eaves to ridge; at valleys the gap drains and vents along the valley board with a vent at the ridge. It is easier to vent than a traditional cold attic because the gap sits above the sheathing, not between rafters. This is the standard central-European "belüftetes Steildach" build-up.
- Con: needs a separate råspont/batten layer for the metal type (standing seam usually needs full boarding, which here sits above the ventilated layer). Extra ~50–70 mm of roof thickness and more labour. Valley gaps still need careful detailing.
- Verdict: **probably the best risk/cost balance for an exposed site with unpainted metal.** It also gives the metal a ventilated underside, which suits bare ZM's need for wet-dry cycling (Q4).

**(d) Exterior insulation board on top of the råspont (warm-deck principle)**
- Rigid PIR/wood-fibre/mineral board (e.g. 50–100 mm) over the råspont and under the underlay and metal, with sufficient R-value outside the råspont that it stays above the dew point of indoor air most of the winter.
- Pro: directly fixes the compact roof's weak point (cold råspont), and valleys stay compact and simple.
- Con: extra cost. Fixing the metal through the insulation needs long screws or battens. Changes eaves/verge heights and flashings. Diffusion-tight PIR gives no drying route, so a vapour-open wood-fibre board with a ventilated layer above it combines (c) and (d). The ratio of outer to inner R-value has to be designed (hygrothermal calculation).
- Verdict: technically strong, more expensive. Most attractive if roof thickness is not constrained and the build-up is being re-specified anyway.

**(e) Metal on battens over a diffusion-open underlay, ventilated (no råspont under the metal)**
- Pro: the cheapest and most ventilated solution for profiled or "pannplåt" sheet. Condensate on the underside drains on the underlay.
- Con: standing-seam bandtäckning normally needs a continuous deck. Battens make for a noisier roof in rain and hail, and the sheet is more exposed to wind uplift at an exposed coastal site (check fixing design). Valleys need a continuous board under the valley gutter anyway.
- Verdict: good for profiled sheet. Check that the chosen ZM profile is approved on battens.

**Three side-by-side gables, general**
- Compact roof: valleys are just roof surfaces meeting. No airflow requirement, so detailing comes down to waterproofing (valley gutter on boarding with extra underlay strips). That is a real simplification and probably why the compact option was proposed.
- Ventilated roof: inlets at all eaves, continuous ridge outlets on each of the three ridges, and at valleys either a ventilated valley (gap above the boarding running along the valley to the ridge) or acceptance of dead-ended bays. Option (c), with the gap above the sheathing, handles this better than traditional rafter-bay ventilation.
- Valleys also collect snow and wind-driven rain, and see slow drying. In a compact roof they are the highest-risk zone for leaks that cannot be detected, so put moisture sensors there (Q8).

### Gaps
- No cost data (SEK/m²) found for options (a)–(e). Ask a local plåtslagare and timber framer for quotes.
- No source-based comparison of these hybrids under Swedish west-coast climate. A WUFI 2D or 1D run per option, with NW orientation, would quantify this.

---

## 8. Monitoring: wireless moisture/temperature sensors for råspont

### Takeaway
Commercial wireless wood-moisture sensors suited to embedding in a roof deck exist in the Nordic market. **Tector (formerly Woodsense, Denmark)** is the most directly relevant: it measures wood moisture content, temperature and RH, runs on LoRaWAN with a 10-year battery, and has a starter kit of 3 sensors from **DKK 5,000** (older price). LTU (Luleå) has evaluated it together with Wiiste and others. Typical coverage recommended for flat roofs is one sensor per 30–60 m². For this roof, 4–8 sensors (NW slopes, valleys, near penetrations) is a reasonable target.

### Cited Findings
- Woodsense/Tector: wireless sensor measuring wood moisture content inside the timber plus temperature and RH. LoRaWAN, 10-year battery, mounted with two screws, QR registration. Platform alerts on mould and critical moisture conditions — [Woodsense](https://woodsense.com/?no_redirect=true); [Tector (formerly Woodsense)](https://woodsense.com/no) [VENDOR]
- Starter kit "starting at 5.000 DKK", 3 sensors — [Woodsense](https://woodsense.com/?no_redirect=true) [VENDOR, page age uncertain]
- Danish guidance (flat roofs): one sensor per 30–60 m² for good coverage — [Bygtek, "Fang fugten på de flade tage"](https://bygtek.dk/artikel/trae/fang-fugten-p-de-flade-tage)
- LTU/WoodCenter North evaluated five commercial moisture sensors for timber structures. Woodsense and Wiiste are similar, with Woodsense smaller and Wiiste able to measure at two depths — [LTU project page](https://www.ltu.se/en/research/centres-of-excellence-and-collaborations/woodcenter-north/project/project/2023-12-11-evaluation-of-moisture-sensors-for-wooden-structures)
- Handheld alternatives for construction-phase checks: Flir MR55 (Bluetooth) ~2,990 SEK; Flir MR59 ~3,851 SEK; Tramex pin meter with 30 mm pins ~2,554 SEK — [Proffsmagasinet fuktmätare](https://www.proffsmagasinet.se/maskiner-verktyg/matinstrument/fuktmatare); [testra.se](https://testra.se/test/fuktmatare-tra-bast-i-test-2026) (retail, prices vary)
- Generic wireless RH/temperature sensors (not wood-moisture) cost about 700–1,100 SEK, e.g. NIBE THS 10 at 734 SEK — [Rörbutiken](https://rorbutiken.se/produkt/nibe-ths-10-tradlos-temperatur-fuktgivare/). An RH/T logger placed in the insulation at the underside of the råspont can be a cheap proxy, but needs radio range through the metal roof.

### Inferences
- **[ESTIMATE] Placement:** sensors screwed into the underside of the råspont from inside before insulation, at about 1–2 per NW slope, 1 at each valley's low end, 1 on an SE slope as reference, 1 near the biggest penetration. That makes about 5–8 sensors, so roughly 2–3 starter kits, or about DKK 10–15k plus subscription. This is an estimate; get a current quote.
- **Radio:** the metal roof plus foil-faced elements shield radio, so LoRaWAN or other radio has to reach a gateway inside the house through gypsum (generally fine). Confirm gateway/coverage, since Resö may have weak public LoRaWAN coverage, so plan for an own gateway.
- **Alarm thresholds:** wood moisture content >20% sustained, or RH >80–85% at the råspont underside for weeks at temperatures above 5 °C, is the usual mould-risk indicator (consistent with Swedish mould-risk practice). Data from the first 2 winters will show whether the compact roof is drying.
- Fuktcom, Omnisense, HumiGuard and Sensative were named in the brief but were not found or verified in these searches.

### Gaps
- No Swedish SEK price list found for Tector/Woodsense, Wiiste, Omnisense or HumiGuard. Subscription costs unknown.
- The LTU evaluation results (accuracy figures) were not retrieved.
