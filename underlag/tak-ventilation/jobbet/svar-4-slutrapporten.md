The full report is finished, and my recommendation is unchanged: build the ventilated roof. Only choose Isover's unventilated roof if a moisture specialist runs a simulation for Resö and the north-west slopes, and it passes with a clear margin. On the curve you asked about: no curve specific to Vario Xtra is published anywhere I could find. The best substitute is official German approval test data for its sibling, Vario XtraSafe. That data also shows the membrane opens less in summer than Isover's "0.3 metres" figure suggests, which made my earlier drying estimate too optimistic.

**Short spoken summary:** Isover's unventilated roof is a real system, and Isover's current table rates your case green. But Isover's own older table, from 2011, rated the same combination as only marginal on north-facing slopes: Gothenburg climate, metal roof and a normal family household. Neither table allowed for air leaks, an exposed coastal site, your 30-degree pitch or shading between the three gables. No independent body has approved the system. Swedish underlay and steel suppliers assume a ventilated roof under metal, and so do the rules in Germany, Austria and Norway. Isover Germany itself now says roofs like this need a calculation in critical regions. The north-west slopes are the weak point. They dry little, and they only work if the boards are very dry, under 13 percent moisture, when the roof is closed.

## The Vario Xtra vapour-resistance curve (your main follow-up)

- **What Isover publishes:**
  - The Swedish product sheet gives only about 25 m "at low humidity" and about 0.3 m "at high humidity".
  - Byggkatalogen gives μ from 27,000 down to 40, and says the full curve is in the WUFI Pro material database. That database ships with the software and is not online.
  - The declaration of performance gives only a single test value of 12 m.
- **Best official data:** the German building approval Z-9.1-872 for Vario XtraSafe (2018, re-issued 2023), tested to EN ISO 12572 at 23 °C:

  | Mean humidity | sd, new | sd, aged | Tolerance |
  |---|---|---|---|
  | 25 % | 23 m | 28 m | ±20 % |
  | 71.5 % | 0.8 m | 1.6 m | ±20 % |
  | 86.5 % | 0.28 m | 0.53 m | ±40 % |

  - The approval requires simulations with both the new and the aged values, using straight-line interpolation between the points.
  - Ageing makes the membrane tighter, not more open.
- **WUFI curve labelled "Isover Vario Xtra Safe":** I read it from a screenshot in a 2017 Lund master's thesis (Eriksson).

  | Mean humidity | 25 % | 40 % | 50 % | 60 % | 70 % | 75 % | 80 % | 85 % | 90 % |
  |---|---|---|---|---|---|---|---|---|---|
  | sd (m) | 28 | 24 | 12 | 5.9 | 1.5 | 0.98 | 0.66 | 0.17 | 0.04 |

  - Reading accuracy is about ±10 % on the flat parts and up to ±40 % on the steep parts.
  - Below 65 % it agrees with the approval values. Above 85 % it is far more open.
- **Is it really Vario Xtra's curve?** Moderately likely.
  - Xtra and XtraSafe have practically the same thickness, sd range and static value.
  - The μ range Isover Sweden quotes matches the WUFI dataset labelled "Vario Xtra Safe".
  - No Isover document says outright that they are the same film.
- **For comparison, the predecessor Vario KM Duplex UV** (approval Z-9.1-871) is a different and much more open film. It gives 4.0, 0.53 and 0.20 m new, and 5.4, 0.85 and 0.39 m aged, at the same three humidities.
- **Other sources in the report:**
  - the original Fraunhofer polyamide film measurements;
  - a Saint-Gobain patent describing a new blended film with a sharp step at 67–72 % humidity;
  - pro clima INTELLO and DB+, and CertainTeed MemBrain.
- **Best estimate for your roof:**
  - **Winter** (mean humidity across the membrane 25–35 %): about 18–28 m, high confidence. The membrane is closed, and only about 40–110 g/m² of moisture gets in per season, under 1 percentage point of wood moisture.
  - **Summer peaks** (70–85 %): about 0.3–2.5 m, most likely 0.5–1.4 m, moderate confidence.
- **Corrected drying capacity** (my steady-state estimates, not a full simulation):
  - South-east slopes: about 250–500 g/m² per summer.
  - North-west slopes: only about 60–180 g/m² per summer.
  - So boards closed at the trade's usual 16 % instead of 13 % would take two to four or more summers to dry on the north-west slopes.
- **During construction:** at 75–85 % indoor humidity the membrane's winter resistance falls to about 6–13 m, and about four to ten times more moisture gets in. Dehumidify during the build.

## Other new findings in this round

- **Isover's 2011 table** for the predecessor build-up, reproduced in a 2012 Lund thesis, rated Gothenburg, metal roof, moisture class 2 as marginal on north slopes. The same thesis found the unventilated roof could not tolerate even the smallest modelled hole in the vapour retarder; the ventilated roof tolerated the smallest one.
- **Isover/Fraunhofer, "Vario und PV" (2026):** permanent shading raises moisture in the boards despite the membrane. Roofs with vapour-tight outer layers in critical regions need a calculation. Adding solar panels later can tip such a roof into trouble.
- **Norwegian study (Tomren 2023):** wood closed in at 20 % moisture on the Kristiansund coast gave an unacceptable mould risk; at 15 % it was acceptable.
- **Danish study (SBi 2017:20):** even ventilated north-west roofs needed about a year to dry out construction moisture.
- **SINTEF approval for an underlay (TG 20058):** a 36 mm air gap is only enough for rafters up to about 7.5 m. For the ventilated option, aim for 40–45 mm.

## What I could not verify

- **Curve data:**
  - The WUFI database entry itself.
  - The French technical approval document (every copy is truncated).
  - A Fraunhofer report behind the 2026 Isover brochure (blocked).
- **Other material:**
  - AMA Hus and several standards are paywalled.
  - isover.se blocked automated access, so I used 2024 archive copies.
  - I found no public position from Swedish insurers.
  - I saw the forum threads only through search snippets.
  - I found no measured optical data for bare zinc-magnesium steel.
- **Estimates and assumptions:**
  - All flux and drying figures are rough steady-state estimates.
  - The report assumes the valleys lie between the three gables.

## Files

- Full report (about 13,000 words, all source links, risk table for both options): `/home/vron/agent-jobs/39q3/reports/Unventilated Isover roof assessment.md`
- Curve chart (all curves found, log scale): `/home/vron/agent-jobs/39q3/reports/vario_xtra_sd_curve.png`
- Curve data points per source: `/home/vron/agent-jobs/39q3/research_notes/Unventilated Isover roof assessment/vario_xtra_sd_curve.csv`
- Detailed notes, including the curve search: `/home/vron/agent-jobs/39q3/research_notes/Unventilated Isover roof assessment/`
