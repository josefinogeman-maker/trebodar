# Foreign (non-Swedish) rules and design guidance for unventilated full-rafter-insulated pitched roofs with variable-sd vapour retarders, with focus on metal roofing

Context for the report writer: the proposed build-up (outside to inside) is unpainted ZnMg-coated steel sheet, then a vapour-tight bitumen underlay, then 23 mm råspont boarding, then insulation filling the full rafter depth, then Isover Vario Xtra, then gypsum. It sits at 30° on SE and NW slopes, on the exposed Bohuslän coast. Every claim below is labelled as one of three kinds: **[STANDARD/OFFICIAL]**, **[TRADE RULE]** (craft association), or **[MANUFACTURER]**. Research papers are labelled **[RESEARCH]**. My own interpretation appears only under "Inferences".

Local copies of the sources, all untrusted, are under /home/vron/agent-jobs/39q3/downloads/:
- din4108-3/ holds the full text of DIN 4108-3:2018-10.
- wko_spengler/ holds the Austrian Fachregel Bauspenglerarbeiten 2014.
- ssbs18/ holds the Schnittstelle Baustelle slides.
- intellosystem/ and proclima_ld_innen/ hold pro clima material.
- proclima_diskurs_flachdach/ holds a further pro clima publication.
- rheinzink_konstr/ holds the Rheinzink design guide.
- sintef_tg_retningslinjer/ and sintef_tg_airguard_smart2/ hold SINTEF documents.
- phonix_ptm_fugt/ holds the Danish Phønix PTM guide.
- ibp_wksb1998_blechdach/ and ibp_kuenzel2000/ hold Fraunhofer papers.
- suissetec_SPEN152/ and suissetec_SPEN181/ hold Suissetec Merkblätter, which turned out not to be relevant.

---

## 1. Germany – DIN 4108-3 (2018-10, superseded by 2024-03): status of an unventilated timber roof with metal covering on boarding

### Takeaway
DIN 4108-3 does **not** treat the proposed build-up as verification-free ("nachweisfrei"). The standard explicitly excludes "insulated, non-ventilated timber roofs with metal roof covering … on boarding without ventilation of the underlay" from the simplified Glaser (period-balance) method. It refers them to Annex D, which requires a hygrothermal simulation to DIN EN 15026. Under that annex the timber must stay at or below 20 M-% moisture content, with specified climate, indoor-load and air-leakage inputs.

### Cited Findings
- **[STANDARD]** The scope section of DIN 4108-3:2018-10 lists cases where the Glaser method does not apply. One of them is: "gedämmte, nicht belüftete Holzdachkonstruktionen mit Metalldachdeckung oder mit Abdichtung auf Schalung oder Beplankung ohne Hinterlüftung der Abdichtungs-/Deckunterlage". The standard adds: "Für die oben genannten Fälle wird auf Anhang D verwiesen", and "siehe auch DIN 68800-2:2012-02, 7.5". Green/gravel roofs are excluded on the same list. — [DIN 4108-3:2018-10, full text hosted by Hamburg (IS-ARGEBAU copy)](https://www.hamburg.de/resource/blob/190580/ba6208715afebd88d891ad0aa4422036/din4108-3-data.pdf)
- **[STANDARD]** The same standard limits the Glaser method for roofs that are mostly shaded or have a very light surface: "eingeschränkt anwendbar bei Dachkonstruktionen die überwiegend verschattet sind oder eine sehr helle Oberfläche aufweisen (Absorptionsgrad < 0,6)". For these, the evaporation period must use the climate conditions for walls. — [DIN 4108-3:2018-10](https://www.hamburg.de/resource/blob/190580/ba6208715afebd88d891ad0aa4422036/din4108-3-data.pdf)
- **[STANDARD]** "Bauteile, die durch innen- und außenseitige Schichten … mit sd > 2 m begrenzt sind, haben ein geringes Trocknungspotential … Risiko, dass eingetragene Feuchte (z. B. konvektive Feuchte, erhöhte Einbaufeuchte, Regenfeuchte) nicht schnell genug wieder austrocknet". The standard notes that the period-balance method does not capture these effects. — [DIN 4108-3:2018-10](https://www.hamburg.de/resource/blob/190580/ba6208715afebd88d891ad0aa4422036/din4108-3-data.pdf)
- **[STANDARD]** The verification-free unventilated roofs in clause 5.3.3.2 fall into the following groups. None of them covers metal laid directly on boarding with no air gap.
  - Bild 4/Tabelle 3 covers rafter-insulated roofs whose covering is still ventilated above the underlay, i.e. a "belüftete Dachdeckung … oder nicht belüftete Dachdeckung mit darunterliegender belüfteter Luftschicht". The sd pairs are sd,e ≤ 0.1 m with sd,i ≥ 1.0 m; 0.1 < sd,e ≤ 0.3 m with sd,i ≥ 2.0 m; and 0.3 < sd,e ≤ 2.0 m with sd,i ≥ 6·sd,e.
  - Bild 7 requires sd,i ≥ 10 m with sd,e ≤ 0.5 m.
  - Bild 8 covers roofs with a waterproofing membrane. It requires sd,i ≥ 100 m, and "Zwischen der Schicht sd,i und der Dachabdichtung dürfen sich weder Holz noch Holzwerkstoffe befinden."
  - Source: [DIN 4108-3:2018-10, 5.3.3.2](https://www.hamburg.de/resource/blob/190580/ba6208715afebd88d891ad0aa4422036/din4108-3-data.pdf)
- **[STANDARD]** The Glaser acceptance limits are condensate ≤ 1.0 kg/m² in general, or ≤ 0.5 kg/m² at a non-capillary interface, and Mc ≤ Mev. "Bei Holzbauteilen ist ggf. eine rechnerische Trocknungsreserve einzuhalten (siehe DIN 68800-2)". Metals and foils count as non-capillary layers. — [DIN 4108-3:2018-10, 5.2.2](https://www.hamburg.de/resource/blob/190580/ba6208715afebd88d891ad0aa4422036/din4108-3-data.pdf)
- **[STANDARD] Annex D (normative), the hygrothermal simulation, sets these inputs and criteria:**
  - Outside climate: representative, site-specific hourly data, for example IBP hygrothermal reference years.
  - Solar absorptance where no product data exist (Table D.2): 0.8 for black/dark, 0.6 for grey/medium, 0.4 for white/light.
  - Long-wave emissivity: 0.9 regardless of material. "Geringere Werte, wie sie z. B. bei blanken Metalloberflächen auftreten, dürfen nur verwendet werden, wenn das Rechenergebnis dadurch feuchtetechnisch ungünstiger wird."
  - Indoor climate: the EN 15026 curve plus 5 percentage points RH as a safety margin. Occupancy counts as "high" if there is less than 15 m² per person.
  - Initial moisture: in timber/dry construction, all layers start at the sorption moisture for 80 % RH. Layers that were demonstrably pre-dried may start at 50 %.
  - Air leakage: convective moisture sources per DIN 68800-2/WTA 6-2. Without an airtightness test, use a leakage coefficient of 0.007 m³/(m²·h·Pa). With a measured q50 ≤ 3 m³/(m²·h), 0.004 may be used.
  - Timber criterion (D.7.4): "Die Holzfeuchte darf 20 % (angegeben als Massenanteil) nicht übersteigen. In der Anfangsphase (im ersten Jahr nach Einbau) ist eine Überschreitung maximal über einen Zeitraum von drei Monaten zulässig." Alternatively, use a detailed assessment per WTA 6-8, evaluated on the critical 10 mm as a daily mean.
  - Wood-based panels must dry back within 3 months.
  - The calculation must reach dynamic equilibrium, normally within 10 years.
  - Source: [DIN 4108-3:2018-10, Annex D](https://www.hamburg.de/resource/blob/190580/ba6208715afebd88d891ad0aa4422036/din4108-3-data.pdf)
- **[OFFICIAL status]** DIN Media lists DIN 4108-3:2018-10 as replaced by DIN 4108-3:2024-03. — [DIN Media, DIN 4108-3 (2018)](https://www.dinmedia.de/de/norm/din-4108-3/293137277); [DIN Media, DIN 4108-3 (2024)](https://www.dinmedia.de/de/norm/din-4108-3/373925063)
- **[TRADE PRESS]** A trade article reports that the 2024 revision expanded the boundary conditions for roofs. These include the outdoor vapour-pressure conditions for shaded roofs and for roofs with light coverings. — [ingenieur.de, "Feuchteschutz im Dach – warum der sd-Wert allein nicht reicht"](https://www.ingenieur.de/feuchteschutz-im-dach-warum-der-sd-wert-allein-nicht-reicht-e8461f85-617d-4ffd-a495-2633edb491a6/) (search snippet only; not read in full)

### Inferences
- In German terms the proposed roof is a "nicht belüftete Holzdachkonstruktion mit Metalldachdeckung auf Schalung ohne Hinterlüftung". Germany therefore requires a project-specific EN 15026 / Annex D simulation for it. There is no prescriptive sd-ratio route.
- Bare ZnMg-coated steel is likely to fall in the "very light surface" (α < 0.6) and low-emissivity category. Annex D forbids crediting low emissivity unless doing so makes the result worse. In practice, low emissivity reduces night-time undercooling but also lowers daytime heating; the sign of the net effect is not established here. See section 13.

### Gaps
- I did not obtain the 2024-03 text. I could not verify exactly how the 2024 edition changed the scope exclusion or Annex D for light/shaded roofs.
- One search snippet claimed that DIBt (in MVV TB) did not adopt Annexes B and D into building regulations. I could not confirm this from a primary source.

---

## 2. Germany – DIN 68800-2 (wood protection), "Trocknungsreserve", WTA 6-8, and the Gebrauchsklasse 0 rules for unventilated roofs

### Takeaway
DIN 68800-2 (2012-02; current 2022-02) allows unventilated, vapour-tight-outside timber roofs in Gebrauchsklasse 0 (no chemical wood protection) only under tight conditions. The verification-free pattern is defined for **flat roofs with a dark membrane**. Its conditions are: dark covering with ≥ 80 % absorptance, no shading, no surface layers, an approved variable vapour retarder with ageing verification, airtightness, kiln-dried timber ≤ 15 %, no cavities, and interior lining sd ≤ 0.5 m. Everything else, including pitched metal roofs on boarding (clause 7.5), needs calculated verification. A Glaser-based check must leave a drying reserve of 250 g/(m²·a) for roofs.

### Cited Findings
- **[STANDARD, as summarised in a seminar]** The slide deck summarises the DIN 68800-2:2012-02 Annex A example (Bild A.20, "Voll gedämmtes, nicht belüftetes Flachdach", GK 0) as "7 Regeln":
  - a dark waterproofing membrane ("Strahlungsabsorption ≥ 80%");
  - "Unverschattet", which also rules out gravel, green roof or decking;
  - only a variable vapour retarder with a building-authority approval, sd ≥ 3 m at ≤ 45 % RH and 1.5 m ≤ sd ≤ 2.5 m at ≤ 70 % RH;
  - slope ≥ 2° (3 %);
  - airtight components;
  - "Technisch getrocknete Holzprodukte (u ≤ 15 %)";
  - "Hohlraumfreier Aufbau".
  - Further requirements: interior lining sd ≤ 0.5 m, services on the room side of the airtight layer, and prefabrication recommended.
  - For deviations "ist ein Nachweis erforderlich" per DIN 4108-3 or EN 15026, with convective moisture entry per the planned q50.
  - Source: Hückstädt/Böhringer/Walter/Wolf, "Unbelüftete Dächer in Holzbauweise sicher planen und ausführen – Auswirkungen von Verschattung und Dachbelägen", [Schnittstelle Baustelle SSBS18, Bauphysik im Holzbau – Flachdach](https://www.schnittstelle-baustelle.de/media/downloads/SSBS18_Bauphysik_im_Holzbau-Flachdach.pdf)
- **[STANDARD]** DIN 68800-2:2022-02 has a specific clause 7.5: "Flach geneigte oder geneigte, voll gedämmte, nicht belüftete Dachkonstruktionen mit Metalleindeckung oder Abdichtung auf Schalung oder Beplankung" (table of contents). — [DIN TOC download, DIN 68800-2](https://www.din.de/de/mitwirken/normenausschuesse/nhm/wdc-beuth:din21:347538695/toc-3312109/download) (only the TOC was available)
- **[MANUFACTURER, quoting the standard]** pro clima (2023) describes the DIN 68800-2:2022-02 rules as follows:
  - Under a Glaser check, the drying reserves are "bei Dächern 250 g/m²a und bei Decken und Wänden 100 g/m²a", to cover residual airtightness defects.
  - The GK0 flat roof per Bild A.19 needs a slope ≥ 2°/3 %, a "dunkle Abdichtungsbahn mit einer Strahlungsabsorption ≥ 80 %, verschattungsfrei", and no surface layers.
  - It needs "Nachweis unter Berücksichtigung des Alterungsverhaltens der Dampfbrems- und Luftdichtungsbahn, siehe normativer Anhang B", plus interior linings with sd ≤ 0.5 m.
  - For "flach geneigten oder geneigten, voll gedämmten, nicht belüfteten Dachkonstruktionen mit Metalleindeckung oder Abdichtung", the ageing behaviour of the vapour retarder must be considered in the calculation.
  - pro clima also notes the limits were drawn "sehr eng" because of earlier damage with "100 m-Bahnen".
  - Source: [pro clima Diskurs Nr. 1 "Sicheres Feuchtemanagement für Flachdächer in Holzbauweise", 2023-01](https://ch.proclima.com/media-download/262/Diskurs:%20Flachdach%20Feuchtemanagement%20.pdf)
- **[STANDARD-adjacent]** Informationsdienst Holz (BauNetz Wissen, citing *Holzschutz – Bauliche Maßnahmen*, holzbau handbuch R5/T2/F2, 2nd ed. 01/2023) says of pitched unventilated roofs with metal covering or waterproofing: "Bei Konstruktionen mit außenseitigen diffusionshemmenden oder diffusionsdichten Schichten ist das Austrocknungspotenzial stark eingeschränkt". Products should be chosen on the basis of a "rechnerischen Nachweises des Tauwasserschutzes nach DIN EN 15026". Variable retarders have advantages, but "ihr Alterungsverhalten ist jedoch zu beachten". — [BauNetz Wissen / Informationsdienst Holz: Geneigte Dächer – nicht belüftete Konstruktionen mit Metalleindeckung oder Abdichtung](https://www.baunetzwissen.de/holz/fachwissen/geneigte-daecher/geneigte-daecher--nicht-belueftete-konstruktionen-mit-metalleindeckung-oder-abdichtung-8640412)
- **[TRADE RULE / guideline]** WTA Merkblatt 6-8 ("Feuchtetechnische Bewertung von Holzbauteilen – Vereinfachte Nachweise und Simulation", edition 08.2016/D) contains sections on the period-balance method, simulation, and "Verschattung" (6.1.2). Its keywords include Trocknungsreserve. DIN 4108-3 Annex D cites it as the route for detailed timber assessment. — [IRB table of contents, WTA M 6-8](https://www.irbnet.de/daten/Inhaltsverzeichnisse/wta-m_218.pdf); [DIN 4108-3:2018-10, D.7.4](https://www.hamburg.de/resource/blob/190580/ba6208715afebd88d891ad0aa4422036/din4108-3-data.pdf)

### Inferences
- The German "safe harbour" for vapour-tight-outside timber roofs relies on strong solar heating: a dark surface (≥ 0.8 absorptance), no shading and low slope, which drive inward summer drying through a variable retarder. A 30° NW-facing slope with an unpainted (light, low-emissivity) metallic surface meets none of the three solar preconditions. It would need explicit simulation, and it is the least favourable orientation.
- The 250 g/(m²·a) drying reserve is a Glaser-method criterion. It cannot be applied directly to a metal-on-boarding roof, because DIN 4108-3 excludes such roofs from Glaser. A simulation must instead show ≤ 20 M-% timber moisture.

### Gaps
- I could not access the DIN 68800-2:2022-02 text of clause 7.5. Its exact conditions for metal roofs (whether it requires a structured separating layer or a minimum slope, and which retarder properties) are not verified.
- I could not access the WTA 6-8 text, so its specific criteria (e.g. the isopleth / mould-based timber assessment) are not quoted.

---

## 3. Germany – sheet-metal craft rules (ZVSHK Klempner-Fachregeln), DIN 18339 and metal-roofing manufacturer guidance (structured separating layer, unventilated substructure)

### Takeaway
German sheet-metal craft practice has long treated unventilated metal roofs as a special case.
- The historic ZVSHK leaflet (1994) demanded a vapour barrier with sd > 100 m and dry materials.
- Later trade commentary calls an unventilated substructure a permissible "Regelabweichung" that the client should approve.
- Rheinzink (2025) states that unventilated metal roofs always require verification ("nachweispflichtig"). It recommends a structured separating layer or equivalent measures, and lists strict moisture-management conditions for variable retarders.

### Cited Findings
- **[TRADE RULE, historic]** ZVSHK Merkblatt "Unbelüftete wärmegedämmte Metall-Dächer in Klempner-Technik" (St. Augustin, September 1994) required "Besonders sorgfältige und dichte Ausführung, Verwendung einer Dampfsperre mit sd > 100 m sowie trockene Lagerung der Wärmedämmung". — as cited in [Künzel & Großkinsky, "Feuchtesicherheit unbelüfteter Blechdächer; auf die Dampfbremse kommt es an!", wksb 43 (1998) H. 42 (Fraunhofer IBP)](https://publica-rest.fraunhofer.de/server/api/core/bitstreams/3ea8c738-811e-4180-b625-97a6d926711b/content)
- **[TRADE PRESS]** A ZVSHK forum report states: "Soll es eine nicht belüftete Unterkonstruktion sein, so ist dies als Regelabweichung möglich, sollte aber vom Bauherrn aus Gründen der Rechtssicherheit genehmigt werden." Another SBZ article says the craft rules' sd ≥ 100 m demand is outdated, and that diffusion-open layers and lower-sd air barriers are the current state of the art. — [SBZ file 152428](https://www.sbz-online.de/sites/default/files/ulmer/de-sbz/document/file_152428.pdf); [SBZ file 152750](https://www.sbz-online.de/sites/default/files/ulmer/de-sbz/document/file_152750.pdf) (search snippets; not read in full; dates uncertain, 2004–2015)
- **[TRADE PRESS]** Structured separating layers ("strukturierte Trennlagen") have been used since the mid-1990s on ventilated and unventilated metal roofs, mainly at 3–15°. They create a drainage gap and allow oxygen to reach the metal underside. Their sd is below 0.02 m. The article says: "Infolge des Temperaturwechsels von Tag und Nacht kann sich unter einer Falzdeckung Kondensat bilden", and moisture can also be driven back into the construction by reverse diffusion. — [Zebe, "Mit sicherem Abstand", bba 10/2006](https://www.bba-online.de/metall/mit-sicherem-abstand/); [klempnerhandwerk.de, "Metalldeckung: 20 Jahre strukturierte Trennlagen", 2020](https://www.klempnerhandwerk.de/metalldeckung-20-jahre-strukturierte-trennlagen-07072020)
- **[MANUFACTURER – Rheinzink, ©2025]** Rheinzink "Konstruktionsempfehlungen für Dachdeckungen" makes the following points:
  - "Für unbelüftete Konstruktionen ist ein bauphysikalischer Nachweis nach DIN 4108-3 bzw. EN 15026 erforderlich." Each unventilated example is labelled "Der Dachaufbau ist nachweispflichtig", whereas the ventilated ones are "nachweisfrei, wenn die Bedingungen der Tabelle 2 der DIN 4108-3 eingehalten werden".
  - For unventilated roofs it lists: avoid construction moisture; airtightness against diffusion and convection; avoid thermal bridges through fasteners; "Verlegung einer strukturierten Trennlage oder gleichwertiger Zusatzmaßnahmen"; and careful protection against water ingress "da keine Luftschicht zur Abführung von eindringender Feuchtigkeit zur Verfügung steht". Permitted wood moisture follows DIN 68800-2.
  - For variable retarders: they "müssen rechnerisch für die jeweilige Konstruktion durch eine sogenannte hygrothermische Simulation nachgewiesen werden (EN 15026)". No wood-based panels may sit between the insulation and the variable retarder. The retarder must go in no later than the insulation. Elevated humidity must be vented, with dryers in winter.
  - Separating layer: under ZVSHK-Fachregeln (2016) a separating layer between timber boarding and zinc "grundsätzlich verzichtet werden" can be omitted, but under DIN 18339 (VOB/C 2012) structured separating layers are required at pitches up to 15°.
  - Boarding: parallel-edged, S10, d ≥ 24 mm.
  - Source: [RHEINZINK Konstruktionsempfehlungen für Dachdeckungen (2025)](https://rheinzink.de/fileadmin/redaktion/RHEINZINK_DE/Downloads/Technische-Unterlagen/Konstruktionsempfehlungen-fuer-Dachdeckungen.pdf)
- **[MANUFACTURER – PREFA]** In an unventilated (warm) roof there is no air exchange. Trapped moisture can escape only to a limited extent, so a building-physics check per national rules is recommended. A separating layer such as a structured underlay is recommended under metal. — [PREFA Planungsleitfaden Dach](https://uk.prefa.com/fileadmin/user_upload/Standarddokumente/Deutsch/Montagehinweise/Planungsleitfaden_Dach_PREFA.pdf) (via search summary; not read in full)

### Inferences
- The proposed build-up uses a vapour-tight bitumen underlay directly under the steel, with no structured mat. This is the configuration German sheet-metal practice treats as needing extra care. Any condensate that forms under the sheet from night-sky cooling, or that enters at seams, sits on the bitumen with no ventilation path. A structured mat (or a ventilated batten gap) is the usual German or Austrian mitigation.
- The current ZVSHK Fachregel text was not obtained, so the claim that an unventilated metal substructure is a "Regelabweichung" rests on secondary trade press.

### Gaps
- I did not obtain the current ZVSHK "Fachregeln des Klempnerhandwerks" (2016/2023 editions) section on "Metalldeckung auf nicht belüfteter Unterkonstruktion". Its exact current sd requirements and structured-mat requirements are not verified.
- I found no ZVDH (roofers' association) rule specific to this question.

---

## 4. Germany – Fraunhofer IBP research on unventilated, vapour-tight-outside pitched roofs and metal roofs

### Takeaway
Fraunhofer IBP field tests and simulations from 1998 to 2000 showed two things. Unventilated metal roofs can only dry trapped timber moisture inward. A moisture-adaptive retarder gave the best drying, while sd > 100 m barriers trapped moisture. Even so, IBP limited its endorsement of vapour-tight-outside pitched roofs to three cases: low-pitched roofs, steep roofs "without pronounced north orientation and without long-term shading", or proven low indoor moisture load. North-facing 50° roofs in colder German climates accumulated moisture. Recent IBP work stresses that variable retarders are not a blanket guarantee.

### Cited Findings
- **[RESEARCH – IBP field test]** The test roof was an unventilated sheet-metal roof at 50° pitch with north and south faces, on 30 mm boarding, at Holzkirchen. The timber was deliberately wetted to ≥ 30 M-%. Findings:
  - "nur durch den Einsatz der feuchteadaptiven Dampfbremsfolie auf Polyamidbasis eine zufriedenstellende Austrocknung des Daches erreicht wird".
  - High-sd barriers "können … nicht empfohlen werden, da sie die Feuchte langfristig im Dach gefangen halten". Kraft-paper retarders were also unsuitable.
  - On the north side, condensation formed behind the retarder for several days around early June (the peak of the drying phase).
  - Boarding at 15 M-% that dries to 8 M-% in summer represents about 1000 g/m² of moisture in 30 mm boarding.
  - Source: [Künzel & Großkinsky, wksb 43 (1998) H. 42, pp. 22–27](https://publica-rest.fraunhofer.de/server/api/core/bitstreams/3ea8c738-811e-4180-b625-97a6d926711b/content)
- **[RESEARCH – IBP simulation]** For "unbelüftete Steildächer mit dichtem Unterdach (z.B. Bitumenpappe auf Schalung) bzw. dichter Eindeckung (z.B. Blech- oder Schieferdeckung)", sd > 100 m is "für Holzkonstruktionen wenig geeignet". Retarders with sd 1–2 m are preferred.
  - Standard case: a north-facing, 50°, outside vapour-tight roof with sd 2 m behind gypsum. It accumulated moisture under the Holzkirchen, Hof and Stötten climates, and dried under warmer climates such as Würzburg.
  - Orientation was "mindestens ebenso deutlich" as climate. Moisture accumulation does not occur on south-facing or low-pitched roofs "so lange keine Verschattung durch Bäume oder Nachbargebäude stattfindet". West is slightly better than east.
  - Conclusion: an outside-tight pitched roof without ventilation is feasible only "bei flachgeneigten (< 20 °) Dächern; bei steilgeneigten Dachflächen ohne ausgeprägte Nordorientierung und ohne längerfristige Verschattung …; bei nachweislich geringer Feuchtelast … (bei Neubau nicht empfehlenswert)". Adaptive retarders improve safety further.
  - Source: [Künzel, "Feuchteschutz unbelüfteter Steildächer – Vereinbarkeit von DIN 68800-2 und des Neuentwurfs der DIN 4108-3 aus bauphysikalischer Sicht", Fraunhofer IBP, 2000](https://wufi.de/literatur/K%C3%BCnzel%202000%20-%20Feuchteschutz%20unbel%C3%BCfteter%20Steild%C3%A4cher.pdf)
- **[RESEARCH – IBP]** IBP-Mitteilung 268 covers the adaptive retarder. A 28° pitched roof with timber boarding and bitumen felt, with an adaptive retarder, showed no moisture accumulation; the case was north-oriented rafter insulation. — [IBP-Mitteilung 268, "Feuchteadaptive Dampfbremse für Gebäudedämmungen"](https://www.ibp.fraunhofer.de/content/dam/ibp/ibp-neu/de/dokumente/ibpmitteilungen/1-400/201-300/268_IBPmitteilung.pdf) (search snippet; not read in full)
- **[RESEARCH – IBP, recent]** An IBP field study on pitched roofs under PV, where shading of the roof surface acts like a cold, shaded covering, concludes that variable retarders "entschärfen die Situation, sind aber … keine pauschale Garantie für die feuchtetechnische Funktionalität". The temperatures on the underlay are determined mainly by shading. — [Kölsch & Zirkelbach 2025, Freilanduntersuchungen an Steildächern mit PV (DDH)](https://wufi.de/literatur/Koelsch,_Zirkelbach_2025-Temperatur_unter_PV_am_Steildach-DDH.pdf) (search snippet; not read in full)

### Inferences
- Applying the IBP criteria to the Bohuslän case:
  - The NW slope at 30° counts as "pronounced north orientation" in IBP's terms (azimuth 315°).
  - The coastal climate is cool, with moderate summer peaks and high outdoor humidity. In IBP's linear relation the critical German cases were the coldest locations (Hof, Stötten, Holzkirchen). The Swedish west coast has a lower annual mean temperature than those sites, though it is milder in winter. This suggests at least as unfavourable drying, but only a simulation with a Swedish climate file (e.g. Gothenburg) can confirm it.
- IBP's positive results were for dark or ordinary metal and fixed-sd or early adaptive retarders at 50°. They are not a blanket endorsement of light, low-emissivity metal on a north slope.

### Gaps
- I found no IBP study specifically on light or unpainted metallic-coated steel, or on a Scandinavian coastal climate.

---

## 5. Germany – manufacturer guidance: pro clima (INTELLO) and Isover (Vario Xtra / KM Duplex UV)

### Takeaway
pro clima markets INTELLO explicitly for vapour-tight-outside constructions, "Steildächern mit Blecheindeckung", under its DIBt approval and ETA. Its own technical literature still links the verification-free/GK0 case to dark, unshaded roofs, and it offers free hygrothermal verification. I could not retrieve Isover Germany's Vario system conditions for metal or vapour-tight-outside roofs because isover.de blocked automated downloads.

### Cited Findings
- **[MANUFACTURER – pro clima, 02.2016, DIG-450]** "pro clima INTELLO und DB+ sind die einzigen feuchtevariablen Luftdichtungsbahnen, für die das … DIBt eine allgemeine bauaufsichtliche Zulassung erteilt hat … Planer und Verarbeiter [können] … außen diffusionsdichte Aufbauten normgerecht realisieren, denn für diese fordert die DIN 68800-2 einen bauaufsichtlichen Verwendbarkeitsnachweis". The listed applications are "Flachdach, Metalldach, Gründach, Kiesdach, diffusionsdichtes Steildach".
  - Approval Z-9.1-853 allows use "in Bauteilen, die außen diffusionsdichte Bauteilschichten aufweisen, wie z. B. Metalleindeckungen oder Abdichtungsbahnen auf Schalungen".
  - INTELLO sd ranges from > 25 m in winter (< 7 g/m² per week) to 0.25 m in summer (> 500 g/m² per week).
  - pro clima's safety formula: "die Trocknungsreserve [muss] höher sein als die größte theoretisch mögliche Feuchtebelastung".
  - Source: pro clima brochure "System INTELLO – Maximale Sicherheit vor Bauschäden und Schimmel", © pro clima 02.2016, DIG-450 (local copy: downloads/intellosystem/doc.txt; original download URL not confirmed; product page [proclima.de/intello](https://www.proclima.de/intello))
- **[MANUFACTURER – pro clima, 2026-10, 1AR01521]** INTELLO / INTELLO PLUS have ageing verification under ETA-18/1146, "denn für diese [Konstruktionen mit feuchtevariablen Dampfbremsen] fordert die DIN 68800-2 einen Alterungsnachweis". The listed sd is "0,25 - >25 m" and the "Hydrosafe-Wert (DIN 68800-2)" is 2 m. Separately, the Sub-and-Top retrofit membrane DASATOP is restricted to underlays with sd ≤ 0.2 m, i.e. it is not for vapour-tight exteriors. — [pro clima "Luftdichtung innen" brochure](https://acms.proclima.com/media-download/326/pro%20clima%20Luftdichtung%20innen.pdf) (local copy is edition 1AR01521 2026-10; the URL is the likely host of the current edition)
- **[MANUFACTURER – pro clima, 2023]** "Warum sind nur unverschattete Konstruktionen ‚nachweisfrei' nach DIN 68800-2:2022-02, Bild A.19?" pro clima says shading, including the "Wand-Effekt" from adjacent walls, adds negative effects, and that timber in shaded constructions stays wetter. — [pro clima Diskurs Nr. 1, 2023-01](https://ch.proclima.com/media-download/262/Diskurs:%20Flachdach%20Feuchtemanagement%20.pdf)
- **[MANUFACTURER – pro clima]** pro clima offers a "kostenfreie Beurteilung des Feuchteschutzes geplanter Aufbauten" with a transient calculation per DIN 68800-2. — [SSBS18 slides](https://www.schnittstelle-baustelle.de/media/downloads/SSBS18_Bauphysik_im_Holzbau-Flachdach.pdf)
- **[MANUFACTURER – pro clima study]** pro clima's "Berechnung des Bauschadensfreiheitspotenzials" study assessed a north-facing 40° pitched roof for Holzkirchen and Davos with INTELLO. — [pro clima study (hosted by a dealer)](https://www.holz-zentrum-theile.de/media/Download-Bereich/pro%20clima/Hintergrundinformationen/Studie%20Berechnung%20des%20bauschadensfreiheitspotenzials.pdf) (search summary only; not read in full; that roof was diffusion-open outside, not verified)
- **[MANUFACTURER – Isover DE]** The Vario XtraSafe data sheet (Stand 21.03.24) describes a "Feuchtevariable Klimamembran für innen und außen … für normgerechte Ausführungen nach DIN 68800-2 mit DIBt-Zulassung", sd 0.3–25 m. — Isover data sheet via Heinze (local copy downloads/heinze_48323209/, obtained by another researcher; see [Heinze product series page](https://www.heinze.de/produktserie/vario-und-varioxtra-luftdichtheit-und-feuchteschutz-in-der-gebaeudehuelle/14700642/drucken/))
- **[MANUFACTURER – Isover DE]** In an Isover measurement series on PV-covered tiled roofs, temperatures on the underlay were determined mainly by shading, and the north slope without PV was not the most critical case. — [Isover "Vario PV – so wird Steildachsanierung sicher"](https://www.isover.de/documents/broschure/vario-pv-so-wird-steildachsanierung-sicher.pdf) (search summary only)

### Inferences
- The DIBt/ETA approval for INTELLO, and the equivalent for Vario XtraSafe, establishes product durability and suitability "in principle" for vapour-tight-outside roofs. It does not make a particular metal roof verification-free. DIN 4108-3 Annex D and DIN 68800-2 7.5 still require a project simulation.
- The homeowner specifies Vario **Xtra**, not XtraSafe. Whether Vario Xtra (as opposed to XtraSafe or KM Duplex UV) carries the DIBt approval that DIN 68800-2 requires for vapour-tight-outside constructions was not verified here. Another researcher should check this.

### Gaps
- I did not retrieve the Isover Germany Vario system-guarantee ("Systemgarantie") conditions. The Isover DE brochure if-vario-20250625 returned 403 or an HTML bot page. The guarantee's terms on orientation, shading, colour or metal roofs are unknown from this research.
- I found no published pro clima rule giving explicit orientation or colour limits for pitched metal roofs. pro clima relies on project simulation.

---

## 6. Austria – Spengler (sheet-metal) Fachregel, ÖNORM B 4119 / B 3521-1, Holzforschung Austria

### Takeaway
The Austrian sheet-metal trade rule is the most explicit of all the sources. Standing-seam and other metal roofs "are in principle to be built ventilated", and unventilated warm roofs are "as a rule not suitable" for seamed roofs. They are a special construction outside the scope of the Fachregel.

### Cited Findings
- **[TRADE RULE – Bundesinnung der Dachdecker, Glaser und Spengler, Fachregel für Bauspenglerarbeiten, Ausgabe 2014-09-01]**
  - 3.4.2: "Unbelüftete Dächer („Warmdach") – Dach ohne Belüftungsschicht. Dieser Dachaufbau ist für Falzdächer in der Regel nicht geeignet und als Sonderkonstruktion nicht Gegenstand der vorliegenden Fachregeln".
  - 6.1(1): "Falzdächer sind grundsätzlich belüftet zu planen und auszuführen („Kaltdach")". 6.1(2): "Die Hinterlüftung dient dem raschen Abtransport von schädigender Feuchtigkeit aus der Dachkonstruktion (Baufeuchte, Nutzungsfeuchte, Umgebungsfeuchte)".
  - 14.1(3): "Metalldächer sind grundsätzlich als belüftete Dächer auszuführen, der geeignete bauphysikalische Aufbau ist bauseits zu erbringen".
  - Ventilation-gap heights follow ÖNORM B 4119 (Table 3). For pitch > 25°, rafter length ≤ 5 m: 45 mm. Rafter length 5–10 m: 45 mm, or 60 mm if snow load ≥ 3.25 kN/m².
  - Boarding is at least 22 mm, board width ≤ 160 mm. "OSB-Platten sind als Unterkonstruktion für Verblechungen jeder Art, mit oder ohne Trennlage, nicht geeignet".
  - 7(2): separating layers are not always required on timber boarding. 7(5): structured separating layers follow the manufacturer's guidelines.
  - Fig. A30 shows the cold roof with Doppelstehfalz on 22 mm boarding, a counter-batten gap per B 4119, a diffusion-open underlay, rafter insulation and a vapour barrier. An "optional polymer-bitumen separating layer ≥ 3 mm … (ggf. strukturierte Matte auf Bitumenbahn)" appears only for the variant with a ventilated attic.
  - Source: [WKO Fachregel Bauspenglerarbeiten I (2014)](https://www.wko.at/oe/gewerbe-handwerk/spengler/fachregel-bauspenglerarbeiten-i.pdf); [WKO overview page](https://www.wko.at/gewerbe-handwerk/spengler/fachregel2014)
- **[STANDARD status]** WKO reports that a new ÖNORM "Planung und Ausführung von Dacheindeckungen und Wandverkleidungen aus Metall – Bauspenglerarbeiten" entered into force on 15.02.2026 and replaces ÖNORM B 3521-1:2012-08-01. — [WKO notice ÖNORM B 3521 (2026-02-15)](https://www.wko.at/wien/gewerbe-handwerk/dachdecker-glaser-spengler/oenorm-b-3521-2026-02-15)
- **[TRADE RULE]** Part II of the Fachregel (2016) covers large-format metal panels. — [WKO Fachregel Bauspenglerarbeiten II](https://www.wko.at/oe/gewerbe-handwerk/spengler/fachregel-bauspenglerarbeiten-ii.pdf) (not read)

### Inferences
- In Austria the proposed roof (standing seam on boarding, no ventilation gap) would be a "Sonderkonstruktion" outside the trade rule. The designer would carry the full building-physics responsibility.

### Gaps
- I could not access the texts of ÖNORM B 8110-2 (moisture protection), ÖNORM B 4119 (underlays; current edition) or the new 2026 ÖNORM B 3521-1, so their rules on unventilated metal roofs are not verified.
- No Holzforschung Austria or dataholz.eu guidance on this case was found in the time available.

---

## 7. Switzerland – SIA 232/1 and Suissetec

### Takeaway
I found no accessible Swiss rule specific to unventilated metal-covered pitched roofs with variable retarders.

### Cited Findings
- **[STANDARD status]** SIA 232/1:2011 "Geneigte Dächer" is the current Swiss pitched-roof standard. Underlays are categorised by normal, increased or exceptional exposure. — [Swisspor "GH Schweiz – Dachmodernisierung im Steildach"](https://www.swisspor.com/api-media/9918/download/GH-Schweiz%20–%20Dachmodernisierung%20im%20Steildach.pdf) (search summary only)
- **[TRADE]** The Suissetec Merkblatt "Dachdurchdringungen im geneigten Dach" (July 2015) mentions moisture-adaptive vapour retarders only generically. It does not address unventilated metal roofs. — [Suissetec SPEN152](https://merkblatt.suissetec.ch/de-CH/SPEN152/file/SPEN152.pdf)

### Gaps
- I could not access the SIA 232/1 text, its "Kompaktdach" provisions, or a Suissetec Spengler Merkblatt on unventilated metal roofs. This country remains unresearched in substance.

---

## 8. Norway – SINTEF Byggforsk and SINTEF Teknisk Godkjenning (TG)

### Takeaway
Norway's position is strict and the most directly relevant to a Scandinavian coastal site. SINTEF "still generally recommends" ventilated timber roofs. A compact (unventilated) timber roof with a vapour-tight covering and a moisture-adaptive retarder can receive TG approval only under the following conditions:
- factory-made elements only, never site-built;
- slope < 10°;
- in full sun, with no all-day shading;
- roof covering solar absorptance ≥ 0.8 (dark);
- documented deck temperatures > 50 °C for longer periods;
- rafters ≤ 15 % and decking ≤ 12 % moisture;
- indoor RH < 60 % after installation;
- a vapour-open ceiling (sd < 0.5 m) with an uninsulated service cavity.

Bergen's climate is stated to satisfy the sun criterion. Colder climates must be assessed case by case.

### Cited Findings
- **[OFFICIAL – SINTEF Certification guideline "Fuktadaptive dampsperrer i kompakte tretak i elementproduksjon", ver. 26.10.2020]**
  - TG "kan bare gis til takelementer som produseres inne i fabrikk. TG kan ikke gis til plassbygde kompakte tretak der mesteparten av varmeisolasjonen ligger i bjelkelaget".
  - "SINTEF anbefaler fremdeles generelt at tretak utføres med lufting for å oppnå rask og sikker uttørking".
  - "I et kompakt tretak med damptett takbelegg og fuktadaptiv dampsperre kan den naturlige byggfukten bare tørke ut ved diffusjon nedover … Taktemperaturen må være over ca. + 30 °C for at uttørkingshastigheten skal bli like stor som for et luftet tak ved ca. 0 °C ute."
  - "For de aktuelle klima må det dokumenteres at hele taktroen får en temperatur på over 50 °C i lengre perioder slik at eventuell muggsopp drepes … solinnstrålingen i Bergen tilfredsstiller dette kriteriet. Bruk i kaldere klima må vurderes i hvert enkelt tilfelle."
  - The retarder must have sd > 10 m (33 %/50 % RH) and sd < 0.5 m (93 %/50 % RH).
  - Moisture: "maksimal trefuktighet i heltresperrer på 15 vekt-% og i taktroa på 12 vekt-%"; spot checks after installation; indoor RH < 60 % after installation.
  - "Det er en forutsetning at elementene monteres horisontalt eller med en helning lavere enn 10 °. Elementene må monteres slik at de er solpåvirket. Det må ikke være områder på taket med skygge hele dagen … Taktekningen må ha en solabsorpsjonsfaktor på minst 0,8. Det kan oppnås med mørke taktekninger."
  - The ceiling must be vapour-open (sd < 0.5 m including paint), with an uninsulated cavity ("nedforing") between the retarder and the ceiling.
  - The FDV (operation and maintenance) documentation must state that any new roof covering must have a high enough solar absorptance.
  - Source: [SINTEF Certification, Retningslinjer – Kompakte tretak med fuktadaptiv dampsperre (appendix to building element/module guidelines)](https://sintefcertification.no/file/index/5080)
- **[OFFICIAL – SINTEF TG 20321, Isola AirGuard Smart2 moisture-adaptive vapour retarder, revised 17.02.2026, valid to 01.12.2030]**
  - "må generelt ikke brukes der tre eller andre fuktsensitive materialer ligger mellom to damptette sjikt, for eksempel mellom tett taktekking og dampsperren dersom det ikke foreligger fukttekniske beregninger og vurderinger for det aktuelle tilfellet."
  - "Kompakte tak må ikke inneholde tre eller andre fuktsensitive materialer mellom taktekning og dampsperra, med mindre det er produsert som et kompakt tretak som element/modul i fabrikk og innehar en gyldig Teknisk Godkjenning for bruk i kompakte tretak."
  - The relevant Byggforsk sheets cited are 525.101 (skrå, luftede tretak), 525.106 and 525.107.
  - The TG notes that roofs regularly heated by the sun get especially effective inward drying, e.g. "flate kompakte tak med mørk" covering.
  - Source: [SINTEF TG 20321 Isola AirGuard Smart2](https://www.sintefcertification.no/Product/Download/3102)
- **[OFFICIAL – SINTEF]** SINTEF's 2024 recommendations for low-slope ventilated timber roofs with internal drainage judged those variants "mindre robuste med hensyn til fuktsikkerhet enn kompakt uluftet tretak beskrevet i 525.207". This shows that Byggforsk sheet 525.207 "Kompakte tak" covers compact roofs, primarily flat ones. — [NTB press release, SINTEF 2024](https://kommunikasjon.ntb.no/pressemelding/18067303/nye-anbefalinger-for-slake-luftede-tretak-med-innvendig-nedlop?lang=no); [Byggforsk subject area "Kompakte tak og terrasser"](https://www.byggforsk.no/fagomraade/kompakte_tak_og_terrasser)

### Inferences
- Measured against the Norwegian TG criteria, the proposed roof fails on five counts:
  - It is site-built.
  - The slope is 30°, not < 10°.
  - The covering is unpainted metallic, far below absorptance 0.8.
  - The NW slope gets little direct sun for much of the day, so the 50 °C deck-temperature criterion is doubtful there. SINTEF accepts only Bergen's sun as proven; any other climate needs case-by-case documentation, and none was found for Bohuslän.
- In Norway it would be a non-preaccepted solution requiring project-specific moisture calculations, and Byggforsk would point to a ventilated roof (525.101).

### Gaps
- I could not read Byggforsk sheet 525.207 (paywalled), so I cannot say whether it explicitly addresses pitched or metal-covered compact timber roofs.
- I found no Norwegian document addressing standing-seam metal directly on boarding without ventilation.

---

## 9. Denmark – BUILD/SBi and trade guidance

### Takeaway
Danish practice allows unventilated cold roofs with a moisture-adaptive vapour retarder only for moisture-load classes 1–2. It points to manufacturers' restrictions on shading, orientation and pitch. It warns that adaptive retarders cannot remove large amounts of construction moisture.

### Cited Findings
- **[TRADE – Phønix Tag Materialer, PTM-anvisning "Fugt", 5th ed. 2023]**
  - Section 3.7: "I tagkonstruktioner over rum med beskeden fugttilførsel, dvs. fugtbelastningsklasse 1 og 2 … kan anvendes uventilerede tagelementer i kombination med en såkaldt fugtadaptiv dampspærre. Der er dog en række vigtige begrænsninger … herunder fx skyggeforhold på taget, orientering mod verdenshjørner og taghældning."
  - Elements must be fully filled with insulation to prevent internal convection.
  - "Bemærk, at en fugtadaptiv dampspærre ikke vil kunne fjerne større mængder byggefugt fra tagkonstruktionen."
  - In other moisture classes, warm roofs should be used.
  - Section 3.7.1: in unventilated steel roof elements, built-in moisture can migrate with solar heating and cause "dryp i form af sommerkondens".
  - Source: [Phønix PTM-anvisning Fugt, 5. udgave 2023](https://www.phonixtagmaterialer.dk/media/aflnajji/fugt-udgave-6.pdf)
- **[MANUFACTURER – Rockwool DK]** "det uventilerede tag anbefales generelt kun i fugtbelastningsklasse 1-2". — [Rockwool DK, Fugtforhold (flade tage)](https://www.rockwool.dk/konstruktioner/tag-og-loft/flade-tage/generelt-om-isolering-af-flade-tage/fugtforhold) (search summary)
- **[OFFICIAL-ish]** An SBi-derived template states that roofs must be "enten være udført som ventilerede konstruktioner, uventilerede konstruktioner med fugtadaptiv dampspærre eller som varme tage". — [SBi template "Fugt i bygninger" hosted on historisk.bygningsreglementet.dk](https://historisk.bygningsreglementet.dk/file/638342/Fugtibyg.pdf) (search snippet only)
- **[MANUFACTURER – Saint-Gobain/Isover DK]** For unventilated low-slope roofs, the roof should not be shaded, because solar heating drives moisture out through the retarder. — [Isover DK, Lavhældningstag nybyg](https://www.saint-gobain.dk/isover/isover-konstruktioner-loesninger/tagkonstruktioner/nybyg/lavhaeldningstag) (search summary; not read in full)

### Gaps
- I could not access the BUILD anvisninger (e.g. 277, 273) or the Byg-Erfa erfaringsblade, which require a subscription. In particular I did not verify the Byg-Erfa sheet on "uventilerede paralleltage med dampbremse", which is listed in the [Byg-Erfa index](https://byg-erfa.dk/sites/default/files/attachments/Indeks_01012017_Final_WWW.pdf).
- I found no Danish source on pitched metal roofs specifically.

---

## 10. Finland – RT cards / Ministry of Environment

### Takeaway
I found no accessible Finnish RT card or decree text on unventilated metal pitched roofs. Finnish research and practice centre on ventilated sheet-metal roofs over timber trusses.

### Cited Findings
- **[RESEARCH – Tampere University]** Field studies of typical Finnish detached-house ventilated roofs with metal roofing on timber trusses found mould indices well below the limit. Air and rain leaks were the main risks. — [Junttila et al. 2015 (TUNI)](https://trepo.tuni.fi/bitstream/10024/137122/1/Junttila_et_al_2015_Puurunkoisten_tuuletettujen_yl_pohjien.pdf); [TUNI handle 123456789/23161](https://trepo.tuni.fi/handle/123456789/23161) (search summaries)
- **[RESEARCH – Aalto]** A thesis on the hygrothermal behaviour of sheet-metal-roofed roofs exists. — [Aalto: "Ohutlevykatteisen yläpohjan lämpö- ja kosteustekninen käyttäytyminen"](https://aaltodoc.aalto.fi/items/be250af1-1ff6-4741-8971-ac3bad26cf54) (not read)

### Gaps
- I did not find the RT card or Ministry of the Environment guidance text for unventilated roofs.

---

## 11. UK – BS 5250:2021 and NHBC

### Takeaway
UK guidance treats sheet metal as an air- and vapour-impermeable covering. Where no roof ventilation is proposed, a condensation risk analysis is required. For warm pitched roofs with impermeable coverings, NHBC guidance has called for a ventilated batten space (≥ 25 mm counter-battens) plus an AVCL at ceiling level.

### Cited Findings
- **[OFFICIAL – NHBC Standards 7.2.15]** "outer weatherproof coverings of fibre cement slates, sheet metal, continuous bitumen or plastic membranes, are typically considered to be air impermeable, manufacturers information should be consulted … where no roof ventilation is proposed, a condensation risk analysis should be undertaken". — [NHBC Standards 7.2.15 Ventilation, vapour control and insulation](https://nhbc-standards.co.uk/7-roofs/7-2-pitched-roofs/7-2-15-ventilation-vapour-control-and-insulation/) (via search summary)
- **[OFFICIAL – NHBC technical guidance note, withdrawn Jan 2024]** For a warm roof with an impermeable covering, an air and vapour control layer at ceiling level is needed. Ventilated batten spaces with ≥ 25 mm counter-battens are also needed, with a free area of ≥ 25,000 mm²/m at the eaves and ≥ 5,000 mm²/m at the ridge. — [NHBC TGN 7.2/30 Ventilation requirements for pitched roofs](https://nhbc.co.uk/binaries/content/assets/nhbc/tech-guidance/7.2/7.2.30_tgn-ventilation-requirements-for-pitched-roofs-v1.pdf) (via search summary)
- **[MANUFACTURER summary of BS 5250:2021]** BS 5250:2021 made no significant changes to how warm, cold or hybrid pitched roofs should be ventilated. It takes a more nuanced approach; batten ventilation may be unnecessary only where the covering is sufficiently air-permeable. — [Marley, BS 5250](https://www.marley.co.uk/britishstandards/bs5250); [IKO summary of changes to BS 5250 (Sept 2021)](https://ikogroup.co.uk/wp-content/uploads/2024/02/IKO-Technical-Guidance-Summary-of-Changes-to-BS5250-Management-of-Moisture-in-Buildings-SEPT-2021.pdf)

### Gaps
- I did not read the BS 5250:2021 text itself, which is paywalled.

---

## 12. USA – IRC R806.5 and Building Science Corporation (BSC)

### Takeaway
US code does not permit unvented roofs insulated only with air-permeable fibrous insulation in cold climate zones such as 5A. They need rigid or air-impermeable insulation above or directly under the deck. The BSC/DOE field study of fibrous-insulated unvented roofs with smart vapour retarders in Zone 5A found mould. It concluded that such roofs "cannot be confidently recommended for cold climates".

### Cited Findings
- **[OFFICIAL – DOE Building America / BSC project]** Researchers tested a conditioned hut in Climate Zone 5A over three winters, with seven experimental unvented roofs and one spray-foam control. Findings:
  - "roof assemblies with fibrous insulation cannot be confidently recommended for cold climates".
  - Diffusion vents and variable-perm retarders "do not adequately manage moisture in scenarios with elevated interior RH".
  - Disassembly after winter 2 revealed mould on the sheathing and framing.
  - The diffusion vent plus variable-perm retarder was the best fibrous option. The code-compliant spray-foam roof was "safest by far".
  - Source: [US DOE, Monitoring of Unvented Roofs with Diffusion Vents and Interior Vapor Control in a Cold Climate (page updated 25 Jul 2022)](https://www.energy.gov/cmei/buildings/monitoring-unvented-roofs-diffusion-vents-and-interior-vapor-control-cold-climate); final report [OSTI 1697976](https://www.osti.gov/biblio/1697976)
- **[OFFICIAL – code summary]** IRC R806.5 limits unvented attics/roofs with only air-permeable insulation (with a vapour diffusion port) to climate zones 1–3. In colder zones, rigid board or air-impermeable insulation of a minimum R-value is required above or directly against the deck; zone 5 is listed at R-20 in one copy. — [PNNL BASC code compliance brief "Controlling moisture in unvented attics"](https://basc.pnnl.gov/code-compliance/controlling-moisture-unvented-attics-code-compliance-brief); [IRC Chapter 8 copy](https://images.greenbuildingadvisor.com/app/uploads/2022/02/02234723/CHAPTER_8_ROOF-CEILING_CONSTRUCTION-1.pdf) (search summaries; edition-dependent)
- **[RESEARCH – BSC co-authored]** "Moisture-Safe Unvented Wood Roof Systems" (2010, Straube et al.) found that "the permeance of the insulation(s) and interior humidity are the most important factors in designing moisture-safe unvented roofs". It simulated steel among other roofings. — [US DOE / Building America report](https://www1.eere.energy.gov/buildings/publications/pdfs/building_america/moisture_safe_unvented_roofs.pdf) (search snippet; not read in full)
- **[TRADE PRESS]** Metal claddings are vapour-retarding layers that make a roof assembly practically vapour-impermeable. Condensation under metal roofing is common when conditions line up. — [IIBEC: Managing moisture and condensation in metal roofing systems](https://iibec.org/publication-post/managing-moisture-and-condensation-in-metal-roofing-systems-with-vapor-permeable-underlayments-and-drainage-layers) (search summary)

### Gaps
- I did not obtain the full text of a specific BSC article on unvented metal roofs on wood decks, such as BSD-149.

---

## 13. Cross-cutting metal-specific issues applied to the Bohuslän case (colour/emissivity, north slope, shading, condensation under the sheet, timber moisture, airtightness, indoor load)

### Takeaway
Every foreign framework that permits a vapour-tight-outside timber roof with a variable retarder bases the permission on **strong solar heating of the covering**. They require a dark covering (absorptance ≥ 0.8), no shading, and preferably low pitch or non-north orientation. They also require dry timber (≤ 15 %, Norway ≤ 12 % for decking), tested airtightness and low indoor moisture load. The proposed roof differs on several of these points: unpainted metallic ZnMg steel (light, low emissivity), a 30° NW slope, an exposed cool coastal climate, site-built construction, råspont of unknown moisture, and no structured mat or ventilation under the sheet.

### Cited Findings
- **[STANDARD – DE]** Default absorptance values are 0.8 for dark, 0.6 for medium and 0.4 for light. The Glaser method is restricted for absorptance < 0.6 or predominantly shaded roofs. Bare-metal low emissivity may not be credited unless it makes the result worse. — [DIN 4108-3:2018-10, 5.2.1 and Table D.2](https://www.hamburg.de/resource/blob/190580/ba6208715afebd88d891ad0aa4422036/din4108-3-data.pdf)
- **[STANDARD-derived – DE]** The GK0 verification-free unventilated roof requires absorptance ≥ 80 % and no shading. — [SSBS18 slides](https://www.schnittstelle-baustelle.de/media/downloads/SSBS18_Bauphysik_im_Holzbau-Flachdach.pdf); [pro clima Diskurs 2023](https://ch.proclima.com/media-download/262/Diskurs:%20Flachdach%20Feuchtemanagement%20.pdf)
- **[OFFICIAL – NO]** SINTEF requires roof covering absorptance ≥ 0.8, no all-day shade and slope < 10°. — [SINTEF Certification guideline 26.10.2020](https://sintefcertification.no/file/index/5080)
- **[RESEARCH – US, measured data]** Measured values for unfinished metallic-coated steel:
  - Unfinished Galvalume (Al-Zn) roofing: solar reflectance about 0.65, thermal emittance about 0.28.
  - Unfinished galvanized: reflectance about 0.71, emittance about 0.04.
  - Painted metal: emittance about 0.83.
  - Source: [Parker et al., FSEC, via PNNL BASC (ParkerD21-6)](https://basc.pnnl.gov/sites/default/files/resource/ParkerD21-6.pdf) (via search summary)
  - A manufacturer lists new Galvalume at reflectance 0.78 and emissivity 0.08, falling to reflectance 0.58 after 3 years. — [Cleveland-Cliffs Galvalume product data 2023](https://d1io3yog0oux5.cloudfront.net/_7ce3a04c09e74bf31ff5f89fc888db25/clevelandcliffs/db/1190/10804/file/CLF_ProductData_Galvalume_03142023.pdf)
  - The two Galvalume emittance figures conflict (0.28 vs 0.08).
- **[RESEARCH – DE]** Orientation is at least as important as climate. North-facing steep vapour-tight-outside roofs accumulate moisture in cooler German climates. Feasibility is limited to roofs "ohne ausgeprägte Nordorientierung und ohne längerfristige Verschattung". — [Künzel 2000, IBP](https://wufi.de/literatur/K%C3%BCnzel%202000%20-%20Feuchteschutz%20unbel%C3%BCfteter%20Steild%C3%A4cher.pdf)
- **[TRADE PRESS – DE]** Day/night temperature cycling can form condensate under a standing-seam covering. Structured mats (sd < 0.02 m) give drainage and oxygen access. — [bba 10/2006](https://www.bba-online.de/metall/mit-sicherem-abstand/)
- **[MANUFACTURER – DE]** For unventilated metal roofs, Rheinzink lists a "strukturierte Trennlage oder gleichwertige Zusatzmaßnahmen", careful protection against water ingress, dry materials, airtightness, and an EN 15026 simulation for any variable retarder. — [Rheinzink 2025](https://rheinzink.de/fileadmin/redaktion/RHEINZINK_DE/Downloads/Technische-Unterlagen/Konstruktionsempfehlungen-fuer-Dachdeckungen.pdf)
- **[TRADE RULE – AT]** Metal roofs are "grundsätzlich als belüftete Dächer auszuführen"; unventilated seamed roofs are "in der Regel nicht geeignet". — [WKO Fachregel 2014](https://www.wko.at/oe/gewerbe-handwerk/spengler/fachregel-bauspenglerarbeiten-i.pdf)
- **Timber moisture and airtightness inputs:**
  - **[STANDARD – DE]** Timber u ≤ 15 % (technically dried) in the GK0 pattern. Simulation leakage inputs depend on whether q50 ≤ 3 m³/(m²·h) has been measured. — [SSBS18](https://www.schnittstelle-baustelle.de/media/downloads/SSBS18_Bauphysik_im_Holzbau-Flachdach.pdf); [DIN 4108-3 D.6.2](https://www.hamburg.de/resource/blob/190580/ba6208715afebd88d891ad0aa4422036/din4108-3-data.pdf)
  - **[OFFICIAL – NO]** Rafters ≤ 15 %, decking ≤ 12 %, indoor RH < 60 % after installation. — [SINTEF 2020](https://sintefcertification.no/file/index/5080)
- **Indoor moisture load:**
  - **[TRADE – DK]** Unventilated roofs with adaptive retarders are only for moisture-load classes 1–2. — [Phønix 2023](https://www.phonixtagmaterialer.dk/media/aflnajji/fugt-udgave-6.pdf)
  - **[OFFICIAL – US/DOE]** Elevated indoor RH defeated smart retarders in Zone 5A. — [DOE](https://www.energy.gov/cmei/buildings/monitoring-unvented-roofs-diffusion-vents-and-interior-vapor-control-cold-climate)

### Inferences
- **Colour/emissivity.** Unpainted ZnMg (zinc-magnesium-aluminium) coated steel is a bright metallic surface. By analogy with the measured galvanized and Al-Zn data (no ZnMg-specific measurements were found), it likely has solar absorptance of roughly 0.3–0.4 when new and very low thermal emittance. It would therefore fall in DIN's "very light" (< 0.6) category and far below the ≥ 0.8 required by DIN 68800-2's GK0 pattern and by SINTEF. Low emittance also reduces night-sky undercooling, which is favourable against underside condensation. The decisive drying driver, summer heating of the deck, is nevertheless much weaker than with a dark covering. The ZnMg-specific absorptance and emittance should be obtained from the steel supplier and entered in any simulation.
- **Orientation.** The NW slope (azimuth about 315°) at 30° is the orientation IBP identified as critical. The SE slope is more favourable. Because each slope is its own moisture compartment, the NW slopes of all three gables govern the design.
- **Climate.** The foreign frameworks were calibrated on Central-European climates, plus Bergen for SINTEF. None supplies a verification for the Swedish west coast. Bergen is wetter but somewhat milder, and SINTEF says colder climates must be assessed case by case. No foreign rule would cover Bohuslän without a project-specific EN 15026 simulation using a local climate file.
- **Overall.** No foreign official rule found makes the proposed build-up acceptable without proof:
  - Germany requires an Annex D/EN 15026 simulation and a DIN 68800-2 7.5 assessment.
  - Austria's trade rule says metal roofs should be ventilated.
  - Norway would not grant a TG for a site-built 30° light-coloured compact roof and recommends ventilation.
  - Denmark limits such roofs to low moisture classes, subject to manufacturer restrictions on shading, orientation and pitch.
  - The UK requires a condensation risk analysis when unventilated.
  - US code disallows fibrous-only unvented roofs in cold zones.
- The ventilated alternative is the default "deemed-to-satisfy" route in all the jurisdictions reviewed. It would have a counter-battened air gap under the boarding and sheet, with a diffusion-open underlay, per DIN 4108-3 Bild 4/Tabelle 3, ÖNORM B 4119 or Byggforsk 525.101.

### Gaps
- No measured solar absorptance or emittance for unpainted ZnMg (e.g. Magnelis/ZM-type) steel was found.
- I found no foreign study on unventilated metal roofs in a Nordic coastal climate.
- I found no manufacturer rule from steel-sheet suppliers (as opposed to zinc suppliers) on unventilated substructures. Swedish and Nordic steel suppliers were outside this assignment.
