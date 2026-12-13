## Uppdrag, tur 1

Goal: careful, thorough research on building an UNVENTILATED (compact, no air gap) pitched roof on a new house, specifically Isover's system, to help the owner (Viktor) decide between that and a traditional ventilated roof. Take your time and be comprehensive.

Context – the house:
- New-build, 1.5 storeys, ~160 m², on Resö, Tanum municipality, Bohuslän, west coast of Sweden. Exposed coastal site, no tall buildings or trees around.
- Three gable roofs side by side, 30° pitch; roof faces point southeast and northwest.
- Roofing: UNPAINTED zinc-magnesium (ZM) coated steel sheet (not painted/coated steel); owner believes it patinates fairly quickly.
- Original plan (ventilated), outside to inside: steel sheet, bitumen underlay (underlagspapp), 23 mm råspont (tongue-and-groove roof boarding), ~30-40 mm ventilated air gap, wind/board layer, insulation, vapour barrier membrane, 2 layers gypsum.
- Alternative being considered (unventilated, Isover): steel sheet, vapour-tight bitumen underlay on råspont, 23 mm råspont, insulation directly under the råspont (no air gap), Isover Vario Xtra (variable/moisture-adaptive vapour retarder) on the inside, gypsum.
- Starting points found: Isover Sweden "Projekteringsanvisning Isover Vario Xtra" (compact unventilated roofs with vapour-tight underlay on råspont), Isover system sheets ST:73 (oventilerat plåttak med lösull), ST:64/ST:61R/ST:65/ST:66R/ST:67 (unventilated tile roofs, min 18° pitch), SBUF report 12321 "Bygg fuktsäkra takkonstruktioner" (Skanska), and the isover.se page "Oventilerad konstruktion".

What to find:
1. All official documentation and approvals for Sweden: Isover design guides, system descriptions, any type approval / certification (e.g. RISE, Sitac, Boverket-related, SINTEF for Norway), moisture calculations (WUFI etc.) behind the system, conditions/limits (pitch, orientation, climate zone, roofing material, colour, shading, underlay type, airtightness requirements, building moisture during construction, wood moisture content of råspont).
2. Same or equivalent systems from other countries (Germany "Vollsparrendämmung"/Saint-Gobain/Isover Vario, Pro Clima, Norway/SINTEF Byggforsk, Denmark, Finland, Austria), their rules and design guidance, and especially requirements for metal roofs.
3. Research and experience: field measurements, damage reports, moisture studies (Lund University, Chalmers, RISE, SBUF, Fraunhofer IBP, SINTEF), insurance/industry views (e.g. whether Swedish industry/insurers or AMA Hus accept it), known failures and success stories, forum experience from builders.
4. Specific risk assessment for THIS case: north-west facing slope (less solar drying, which these systems rely on for summer back-drying), unpainted ZM steel (likely lighter/more reflective initially, then patinated – effect on roof surface temperature and inward drying), 30° pitch, exposed windy coastal climate in Bohuslän, condensation under metal roofing, råspont moisture during construction.
5. Practical recommendations: what must be done right (airtightness, Vario Xtra details, underlay choice, sequence, measuring wood moisture), and whether a hybrid (e.g. only SE slope unventilated) or keeping ventilation is wiser.

Limits: research only. Do not contact anyone, buy, or send anything.

Report: a well-structured written report in Swedish or English (English fine) with all source links, clearly separating official requirements, research evidence, and anecdotal experience, ending with a clear risk assessment for this specific roof and a short conclusion. Also give a short spoken-style summary of a few sentences at the top.

## Uppdrag, tur 2

Addition: make sure you find the exact sd-value vs relative humidity curve for Isover Vario Xtra (technical datasheet / DoP / test report, e.g. per EN ISO 12572), with the actual data points or graph, and include it plus source links in the report. Also explain how mean RH across the membrane maps to sd in winter vs summer for this roof.

## Uppdrag, tur 3

Important addition: the Isover Vario Xtra datasheet does NOT contain the sd vs RH curve; it says the curve is stored in the WUFI material database (Fraunhofer IBP). We really need that transition curve. Search hard for it in other public sources: WUFI material database exports / masea.de, Fraunhofer IBP papers, Saint-Gobain/Isover technical papers in German/French/Nordic languages (Vario KM Duplex UV, Vario Xtra, XtraSafe), EN ISO 12572 test reports at several RH levels, theses or research papers (Lund, Chalmers, SINTEF, TU Wien etc.) that tabulate or plot it. Report the curve as data points (mean RH vs sd) with sources; if only a related Vario product's curve is available, give that and say so clearly.

## Uppdrag, tur 4

Your previous turn stopped because of the account's 5-hour usage limit (it has since reset). Please carry on with the original research task from where you left off. Reuse everything already in your downloads folder rather than re-downloading, and re-run any subagent work that was cut off (e.g. the SINTEF/SBi reading and the ind_baul PDF).

One additional, important request: find the actual sd-value vs. relative-humidity curve (the full transition curve, not just the 0.3–20/25 m range) for Isover Vario Xtra (and if useful its predecessor Vario KM Duplex UV). The technical datasheet says the curve is deposited in WUFI's material database (Fraunhofer IBP). Look for it in any public source: published WUFI material data/exports, Fraunhofer IBP or Saint-Gobain technical papers, test reports, EN ISO 12572 measurements at several RH levels, theses or conference papers that tabulate or plot it, or curves for comparable polyamide-based variable vapour retarders if Vario Xtra's own curve is not public. Report the data points (RH vs sd) with sources, and say clearly if only a comparable product's curve could be found.

Pace yourself to avoid hitting the usage limit again: prefer fewer, more targeted subagents. When done, deliver the full report as originally requested, with sources.

## Uppdrag, tur 5

Viktor wants all results of this roof research preserved. Please write one detailed text report of everything you found and considered: findings, sources with links, the Vario Xtra curve data, drying estimates, risks, open questions, and anything you thought about along the way. Phrase it not as strict facts but as things that might be worth looking into or verifying, with your confidence where relevant. Then post it as a new GitHub issue in the repo vron/trebodar (use the gh CLI), with a clear title such as "Research: unventilated Isover roof vs ventilated roof (Resö)". If it is too long for one issue body, continue in comments on the same issue. Include the curve data tables inline. When done, reply with the issue URL.

