# Swedish official documentation, approvals and design conditions: Isover unventilated (compact) pitched roof with Isover Vario Xtra + vapour-tight underlay on råspont

Researcher notes, compiled 2026-12-09. Scope: Viktor's 1.5-storey house on Resö (Tanum, exposed west coast), 30° gable roofs facing SE/NW, unpainted ZM steel sheet, bitumen underlay on 23 mm råspont, insulation tight to the råspont, Vario Xtra, gypsum.

**Notes on sources and access:**
- The live isover.se site returned HTTP 403 (a "Verifying your browser…" bot wall) to every automated request on 2026-12-09. Isover web-page content below therefore comes from **Wayback Machine snapshots from 2024**. Whether the 2026 live pages differ is **unverified**.
- The current Projekteringsanvisning PDF, dated "Isover 2024-06", is still hosted on Saint-Gobain's DAM server and is the version analysed.
- Local copies are in /home/vron/agent-jobs/39q3/downloads/ (projanv_varioxtra, isover_wb_*, sbuf12321, isolerarna_fuktinfo, boverket_*, lth_provhuset, isocell_ldh).
- The colour-coded "Lathund" table was read from a rendered page image (/home/vron/agent-jobs/39q3/work_img/lath-05.png), because the colours are lost in the text extraction.

---

## 1. Isover Projekteringsanvisning "Isover Vario Xtra" (2024-06) and the isover.se "Oventilerad konstruktion" page: every stated condition

### Takeaway
Isover's design guide is the only Swedish document that specifically covers this build-up: diffusion-tight underlay on råspont, no air gap, Vario Xtra, diffusion-open gypsum.
- It gives no hard minimum or maximum pitch and does not formally ban any orientation.
- Instead, it ties suitability to seven factors: roof radiation properties, location, orientation and pitch, indoor moisture supply, airtightness, shading, and interior lining.
- The results are presented as a colour-coded "Lathund" based on 1-D WUFI runs at **45° pitch** (plus 10° north).
- For the Göteborg climate group and **"Metalliska, icke patinerade"** roofs, every orientation is green for moisture classes 1 and 2. North-facing roofs turn **yellow at moisture class 3**.
- Hard requirements include:
  - timber moisture content below 13 % when the foil is fitted;
  - passive-house-level airtightness;
  - no permanent shade;
  - no insulation on top of the råspont;
  - no substitution of the vapour retarder;
  - a full insulation fill with no voids;
  - diffusion-open interior finishes.

### Cited Findings

**Document identity and version**
- The title page reads "isover vario xtra – Användning i kompakta oventilerade tak med diffusionstät underlagspapp på råsponten och diffusionsöppen innerbeklädnad."
- The colophon reads "Saint-Gobain Sweden AB, Isover 2024-06." The PDF was created 2024-06-10 with InDesign.
- [Projekteringsanvisning isover vario xtra (Saint-Gobain DAM)](https://dam.pim-cps.saint-gobain.com/MAM/assets/1/3B62981E2F1545C6BDCA662FD96434C3/doc/D24C5418ECCB4680839CC904B313D68E/Projekteringsanvisning_isover_vario_xtra.pdf); the same file was formerly at [isover.se/documents/…/projekteringsanvisning-isover-vario-xtra.pdf (Wayback 2024-09-17)](https://web.archive.org/web/20240917181511/https://www.isover.se/documents/projekterings-arbetsanvisning/projekteringsanvisning-isover-vario-xtra.pdf).

**Earlier version (2015-02)**
- A predecessor, "isover-vario-xtra-projekteringsanvisning-2015-02.pdf" (created 2015-02-16, 6 pages), has the same structure and the same Lathund concept, including the "Metalliska, icke patinerade" column.
- It cites simulations in **WUFI Pro 5.2**. The 2024 version cites **WUFI Pro 6.5** in one place and "WUFI Pro 6.2" in another, which is an internal inconsistency.
- [2015 version (Wayback)](https://web.archive.org/web/20230330145724/https://www.isover.se/documents/projekterings-arbetsanvisning/isover-vario-xtra-projekteringsanvisning-2015-02.pdf)
- An even older Isover document for the predecessor product is referenced as "Användning av Isover Vario KM Duplex UV i kompakta ickeventilerade tak med diffusionstät underlagspapp på råsponten samt diffusionsöppen innerbeklädnad" (Isover information leaflet, reference 4). [Isolerarna leaflet ref. list – www.isolerarna.se](https://www.isolerarna.se)

**How it is claimed to work**
- Quote: "råsponten fuktas upp lite under vinterperioden till följd av en svag fuktdiffusion genom folien. På våren och sommaren torkar solen råsponten och fukten tar sig tillbaka genom folien till inomhusmiljön där fukten ventileras bort … Det skapas på så sätt en årscykel med variationer i råspontens fukthalt som ligger under risken för mögel."
- The example graph is for "ett östvänt tak på en bostadsbyggnad i Göteborg". Quote: "Norrvända tak får lite högre fuktnivå och södertak lägre fuktnivå … Observera att det är en förutsättning att fuktkvoten i virket är låg från början."
- [Projekteringsanvisning p.3](https://dam.pim-cps.saint-gobain.com/MAM/assets/1/3B62981E2F1545C6BDCA662FD96434C3/doc/D24C5418ECCB4680839CC904B313D68E/Projekteringsanvisning_isover_vario_xtra.pdf)

**Reference build-up (basis for the simulations and Lathund)**
- Layers, outside to inside:
  - "Takbeklädnad; takpannor/-sten, plåt eller papp"
  - "Underlagspapp, diffusionstät"
  - "22 mm råspont"
  - "360 mm takstol och isolering isover UNI-skiva 33 eller insulsafe, minst 26 kg/m3 oavsett taklutning"
  - "isover vario xtra och tillhörande skarvprodukter"
  - "45 mm regel och isolering isover UNI-skiva 33"
  - "Gipsskiva, diffusionsöppen ytbehandling"
- Metal sheet is explicitly listed as an allowed roof covering.
- [Projekteringsanvisning p.4](https://dam.pim-cps.saint-gobain.com/MAM/assets/1/3B62981E2F1545C6BDCA662FD96434C3/doc/D24C5418ECCB4680839CC904B313D68E/Projekteringsanvisning_isover_vario_xtra.pdf)

**The seven suitability factors**
- Quote: "Konstruktionens lämplighet beror på: yttertakets värmestrålningsegenskaper; byggnadens geografiska placering; takets väderstreck och lutning; fukttillskott i inomhusluften; konstruktionens lufttäthet; eventuell skuggning; invändig beklädnad och ytbehandling."
- [Projekteringsanvisning p.4](https://dam.pim-cps.saint-gobain.com/MAM/assets/1/3B62981E2F1545C6BDCA662FD96434C3/doc/D24C5418ECCB4680839CC904B313D68E/Projekteringsanvisning_isover_vario_xtra.pdf)

**Roof colour and material**
- Quote: "Mörka färger är mer gynnsamma än ljusa färger. Metalliska tak ligger mitt emellan. Generellt bör man inte välja ljusa takmaterial på en träkonstruktion eftersom bristande uttorkningsförmåga är en påfrestning för virket … Ljusa tak är problematiska för alla takkonstruktioner – ventilerade som oventilerade – om byggnaden finns i kallt klimat."
- [Projekteringsanvisning p.4](https://dam.pim-cps.saint-gobain.com/MAM/assets/1/3B62981E2F1545C6BDCA662FD96434C3/doc/D24C5418ECCB4680839CC904B313D68E/Projekteringsanvisning_isover_vario_xtra.pdf)

**Radiation data used for metal roofs**

| Roof type | Absorption (short-wave) | Emission (long-wave) |
|---|---|---|
| "Metalliska*" | 0.60 | 0.4 |
| "Röda" | 0.67 | 0.9 |
| "Svarta/mörka" | 0.91 | 0.9 |

- Footnote, quoted: "Data för metalliska takytors strålningsegenskaper har valts enligt Fraunhoferinstitutets praxis. Nyvalsad och torr plåt har lägre absorptionstal och emissionstal men materialet ändrar normalt karaktär fort. Blankheten försvinner antagligen inom några månader. Våta ytor till följd av dagg eller regn ändrar emissionstal till 0,9 – alltså som färgade ytor. Förpatinerad plåt är normalt matt och har en kraftigare färg. Strålningsdata för dessa motsvarar färgade ytor med samma färg."
- [Projekteringsanvisning p.6](https://dam.pim-cps.saint-gobain.com/MAM/assets/1/3B62981E2F1545C6BDCA662FD96434C3/doc/D24C5418ECCB4680839CC904B313D68E/Projekteringsanvisning_isover_vario_xtra.pdf)

**Geography**
- Quote: "I större delen av Sverige är möjligheterna för användningen mycket goda. I Sveriges nordligaste län är klimatet kallt, vintern lång och sommaren kort vilket innebär att konstruktionen i vissa fall inte torkar ut tillräckligt under sommarmånaderna."
- The guide names no coastal or exposure restriction. The west-coast climate location used is Göteborg.
- [Projekteringsanvisning p.4](https://dam.pim-cps.saint-gobain.com/MAM/assets/1/3B62981E2F1545C6BDCA662FD96434C3/doc/D24C5418ECCB4680839CC904B313D68E/Projekteringsanvisning_isover_vario_xtra.pdf)
- The isover.se page says, quoted: "Denna typ av konstruktion lämpar sig för bostäder och torra lokaler i det mesta av landet." [isover.se "Oventilerad konstruktion" (Wayback 2024-04-17)](https://web.archive.org/web/20240417060843/https://www.isover.se/snedtak/oventilerad-konstruktion)

**Orientation and pitch**
- Quote: "Takytor som vetter mot norr har svårast att torka ut och takytor mot söder lättast. Dock fungerar tak med låg lutning mot norr ofta mycket bra eftersom solen värmer direkt på dessa ytor mitt på dagarna under högsommaren."
- The guide states **no numeric minimum or maximum pitch** for the vapour-tight variant. Simulations were run only at 45° (N, S, E/W) and 10° north.
- [Projekteringsanvisning p.5–6](https://dam.pim-cps.saint-gobain.com/MAM/assets/1/3B62981E2F1545C6BDCA662FD96434C3/doc/D24C5418ECCB4680839CC904B313D68E/Projekteringsanvisning_isover_vario_xtra.pdf)

**Low-pitch roofs**
- Quote: "Låglutande tak i denna anvisning är tänkt som t.ex pulpettak med en lutning på ca 10° … I princip kan man använda den beskrivna konstruktionstypen till låglutande tak med mindre lutning än 10°." Also: "Kontakta Isover om du behöver råd om låglutande tak."
- [Projekteringsanvisning p.10–12](https://dam.pim-cps.saint-gobain.com/MAM/assets/1/3B62981E2F1545C6BDCA662FD96434C3/doc/D24C5418ECCB4680839CC904B313D68E/Projekteringsanvisning_isover_vario_xtra.pdf)

**Shading**
- Quote: "Skugga från andra byggnader eller höga träd kan påverka konstruktionen negativt och leda till dålig uttorkning under sommarperioden. Mindre områden som ligger i skugga av exempelvis takkupor är normalt inget problem."
- Hard exclusion, quoted: "PERMANENT SKUGGA – Konstruktionen kan inte användas på byggnadstak som ligger i permanent skugga exempelvis på en norrvänd bergssluttning eller nära höga byggnader."
- [Projekteringsanvisning p.6, p.10](https://dam.pim-cps.saint-gobain.com/MAM/assets/1/3B62981E2F1545C6BDCA662FD96434C3/doc/D24C5418ECCB4680839CC904B313D68E/Projekteringsanvisning_isover_vario_xtra.pdf)

**Solar panels**
- Quote: "Utanpåliggande solpaneler … skuggar taket till en sådan grad att uttorkningen under sommarhalvåret reduceras … Utanpåliggande solpaneler begränsas självklart till solexponerade tak dvs snedtak mot öst–söder–väst samt låglutande/flacka tak. Störst potential finns i kombination med svarta/mörka takmaterial. Integrerade solpaneler har inte utvärderats."
- [Projekteringsanvisning p.10](https://dam.pim-cps.saint-gobain.com/MAM/assets/1/3B62981E2F1545C6BDCA662FD96434C3/doc/D24C5418ECCB4680839CC904B313D68E/Projekteringsanvisning_isover_vario_xtra.pdf)

**Indoor moisture load and ventilation**
- Quote: "Konstruktionslösningen går att använda till de flesta byggnader oavsett ventilationssystem. Välfungerande mekanisk ventilation dvs minst fläktstyrd frånluftsventilation är dock en fördel … Om man använder en typ av värmeväxlare med fuktåterföring kommer fuktnivån att öka vilket man måste ta hänsyn till i bedömningen av inomhusmiljöns fuktbelastning."
- Recommended design basis, quoted: "Det är då rimligt att använda fuktklass 2 enligt EN 13788, dvs fukttillskott på 4 g/m3 vintertid som dimensioneringsförutsättning för bostäder." The guide cites Jensen, LTH 2010: exhaust-air moisture supply max 3 g/kg on single days, with a winter mean of 1.5–2 g/kg.
- Quote: "Exempelvis väljs fuktklass 2 om det finns badrum på övervåningen i bostäder. I andra fall kan fuktklass 1 vara tillräcklig."
- [Projekteringsanvisning p.5, p.8](https://dam.pim-cps.saint-gobain.com/MAM/assets/1/3B62981E2F1545C6BDCA662FD96434C3/doc/D24C5418ECCB4680839CC904B313D68E/Projekteringsanvisning_isover_vario_xtra.pdf)

**Interior lining**
- Quote: "Den invändiga beklädnaden och ytbehandlingen ska vara diffusionsöppen på nivå med en eller två lag gipsskivor med vanlig diffusionsöppen innertaksfärg."
- Simulation premise, quoted: "Insidan är diffusionsöppen dvs får enbart målas med vanlig väggfärg eller tapetseras med papperstapet."
- [Projekteringsanvisning p.5–6](https://dam.pim-cps.saint-gobain.com/MAM/assets/1/3B62981E2F1545C6BDCA662FD96434C3/doc/D24C5418ECCB4680839CC904B313D68E/Projekteringsanvisning_isover_vario_xtra.pdf)

**Bathrooms**
- Bathroom slanted walls with a waterproofing membrane (tätskikt) need a "bypass". Quote: "En bypass vid badrummen skapas med ett tomt installationsskikt som har förbindelse till hålrum runt om badrummet på så sätt att badrummet blir ett rum-i-rummet … säkerställer … att det inte uppstår en fuktfälla mellan underlagspappen på råsponten och tätskiktet i badrummets snedväggar."
- The 2015 version instead said to choose another build-up, a diffusion-open underlay, or a "traditionell ventilationsspalt … enbart vid badrummet".
- [Projekteringsanvisning p.8–10](https://dam.pim-cps.saint-gobain.com/MAM/assets/1/3B62981E2F1545C6BDCA662FD96434C3/doc/D24C5418ECCB4680839CC904B313D68E/Projekteringsanvisning_isover_vario_xtra.pdf); [2015 version](https://web.archive.org/web/20230330145724/https://www.isover.se/documents/projekterings-arbetsanvisning/isover-vario-xtra-projekteringsanvisning-2015-02.pdf)

**Airtightness**
- Quote: "Denna konstruktionstyp kräver att lufttätheten är mycket god, dvs på samma nivå som för passivhus … Alla spårbara läckor ska tätas oavsett resultatet av täthetsprovningen."
- **No numeric q50 or n50 value is given.** Pressure testing and leak search are to be done "omedelbart efter montering av folie och isolering".
- [Projekteringsanvisning p.6, p.13](https://dam.pim-cps.saint-gobain.com/MAM/assets/1/3B62981E2F1545C6BDCA662FD96434C3/doc/D24C5418ECCB4680839CC904B313D68E/Projekteringsanvisning_isover_vario_xtra.pdf)

**No insulation on top of the råspont**
- Quote: "Isolering på råsponten ger ingen extra fördel för oventilerade kompakta konstruktioner med diffusionstät underlagspapp … extraisoleringen minskar uppvärmningen lite på vår och sommar. Därmed minskar uttorkningen något."
- [Projekteringsanvisning p.10](https://dam.pim-cps.saint-gobain.com/MAM/assets/1/3B62981E2F1545C6BDCA662FD96434C3/doc/D24C5418ECCB4680839CC904B313D68E/Projekteringsanvisning_isover_vario_xtra.pdf)

**No product substitution**
- Quote: "Det går inte att konvertera isover vario xtra till andra typer av ångbromsar med annorlunda egenskaper … Ångbromsar med fast ånggenomgångsmotstånd eller med variabla ångmotstånd som ligger på för hög nivå fungerar inte i denna konstruktionstyp. Detsamma gäller traditionell plastfolie."
- [Projekteringsanvisning p.12](https://dam.pim-cps.saint-gobain.com/MAM/assets/1/3B62981E2F1545C6BDCA662FD96434C3/doc/D24C5418ECCB4680839CC904B313D68E/Projekteringsanvisning_isover_vario_xtra.pdf)

**Full insulation fill, no voids or unventilated gaps**
- Quote: "Oventilerade luftspalter eller dålig isoleringsfyllnad kan inte accepteras pga risken för fuktflyttning och koncentration av fukt till de kallaste områdena … Låt isoleringen ta upp all plats i det avsedda utrymmet."
- [Projekteringsanvisning p.12](https://dam.pim-cps.saint-gobain.com/MAM/assets/1/3B62981E2F1545C6BDCA662FD96434C3/doc/D24C5418ECCB4680839CC904B313D68E/Projekteringsanvisning_isover_vario_xtra.pdf)

**Insulation type and thickness**
- Quote: "isoleringstjockleken och typen av glasullsprodukt har försumbar inverkan på resultatet. Andra parametrar, material och dimensioner samt mängden av inbyggt virke kan ha inflytande … det kan vara nödvändigt att göra en individuell simulering eller bedömning om den önskade konstruktionsuppbyggnadens avviker väsentligt."
- Loose fill must be dry. Quote: "Gamla knep som att tillsätta lite vatten till lösullen … får inte förekomma … Blöt isolering får inte användas."
- [Projekteringsanvisning p.8, p.12](https://dam.pim-cps.saint-gobain.com/MAM/assets/1/3B62981E2F1545C6BDCA662FD96434C3/doc/D24C5418ECCB4680839CC904B313D68E/Projekteringsanvisning_isover_vario_xtra.pdf)

**Wood moisture content at installation (hard requirement)**
- Quote: "En väsentlig förutsättning … är att fuktkvoten i råsponten och takstolarna/balkarna är under 13 viktprocent motsvarande jämvikt med 70 % RF när man monterar folien och isolerar."
- Quote: "Träbranschens målfuktkvot på 16-vikt% för virke som byggs in räcker tyvärr inte till."
- Drying the timber typically takes "en vecka", or "3–4 veckor" if the timber has been rained on.
- Recommended method: heat to about 5 °C above outdoor temperature (around 8 °C minimum for dehumidifiers) combined with dehumidification or ventilation. Quote: "Man får aldrig lämna byggnaden uppvärmd och utan avfuktning/ventilation." Gas heaters are forbidden.
- [Projekteringsanvisning p.11–15](https://dam.pim-cps.saint-gobain.com/MAM/assets/1/3B62981E2F1545C6BDCA662FD96434C3/doc/D24C5418ECCB4680839CC904B313D68E/Projekteringsanvisning_isover_vario_xtra.pdf)

**Building moisture after the foil is fitted**
- Quote: "Håll miljön inomhus under 60 % RF resterande delen av byggtiden … Avfuktare eller mekanisk ventilation ska användas när byggnaden är stängd."
- If boards are installed from outside, quoted: "får enbart ske väderskyddat, dvs under tält."
- [Projekteringsanvisning p.12–13](https://dam.pim-cps.saint-gobain.com/MAM/assets/1/3B62981E2F1545C6BDCA662FD96434C3/doc/D24C5418ECCB4680839CC904B313D68E/Projekteringsanvisning_isover_vario_xtra.pdf)

**Pass criterion and safety margin**
- Quote: "Fuktigheten kring råsponten ska vara under 80 % RF för att undvika mögelrisk. Gulmarkerade resultat är en indikation på att man får göra en samlad bedömning av indata i förhållande till resultatet."
- Colour key:

| Colour | RF | Moisture content |
|---|---|---|
| Red | > 80 % RF | > 15 % |
| Yellow | ca 75 % RF | ca 14 % |
| Green | < 70 % RF | < 13 % |

- Quote: "Det lättaste sättet att få till en säkerhetsmarginal är att använda en fuktklass som ligger över den nivån man förväntar i verkligheten."
- Quote: "WUFI Pro … är ett endimensionellt simuleringsprogram … Därför är en kompletterande bedömning alltid nödvändig."
- [Projekteringsanvisning p.8](https://dam.pim-cps.saint-gobain.com/MAM/assets/1/3B62981E2F1545C6BDCA662FD96434C3/doc/D24C5418ECCB4680839CC904B313D68E/Projekteringsanvisning_isover_vario_xtra.pdf)

**Lathund results, transcribed from the rendered table image**

Moisture class columns are FK1/FK2/FK3.

*Kiruna/Östersund and Luleå/Umeå, North:*
- Metal: green/yellow/**red**
- Red tiles: green/green(L-U) or yellow(K-Ö)/yellow or red
- Black: green/green/yellow (K-Ö) or green (L-U)

*Kiruna/Östersund, E/W, South and low-slope:*
- Metal and red: yellow at FK3
- Black: green

*Luleå/Umeå, E/W, South and low-slope:*
- All green

*Borlänge, Karlstad, Stockholm, **Göteborg**, Norrköping, Växjö, Visby, Lund:*
- **North:** Metal green/green/**yellow**; Red green/green/yellow; Black green/green/green
- **East/West, South, Low-slope:** all green for every roof type and every moisture class

Source: [Projekteringsanvisning p.8 Lathund](https://dam.pim-cps.saint-gobain.com/MAM/assets/1/3B62981E2F1545C6BDCA662FD96434C3/doc/D24C5418ECCB4680839CC904B313D68E/Projekteringsanvisning_isover_vario_xtra.pdf)

**Scope of the Lathund**
- Quote: "Lathunden gäller för den beskrivna konstruktionens uppbyggnad."
- [Projekteringsanvisning p.10](https://dam.pim-cps.saint-gobain.com/MAM/assets/1/3B62981E2F1545C6BDCA662FD96434C3/doc/D24C5418ECCB4680839CC904B313D68E/Projekteringsanvisning_isover_vario_xtra.pdf)

**Build-on additions forbidden**
- Quote: "får inte okritiskt ändra konstruktionsuppbyggnaden med en påbyggnad som är isolerande och/eller har betydande termisk massa." Examples given: gravel or concrete slabs, sedum.
- [Projekteringsanvisning p.11](https://dam.pim-cps.saint-gobain.com/MAM/assets/1/3B62981E2F1545C6BDCA662FD96434C3/doc/D24C5418ECCB4680839CC904B313D68E/Projekteringsanvisning_isover_vario_xtra.pdf)

**isover.se "Oventilerad konstruktion" page (2024 snapshot)**
- The page splits unventilated pitched roofs into two types with "helt olika sätt att hantera fukten … olika fördelar, villkor och begränsningar".
  - (a) "Diffusionstätt yttertak/underlagspapp": fuktbalans "säkerställs av den variabla ångbromsen ISOVER Vario® Xtra i kombination med en diffusionsöppen innerbeklädnad". Example systems: **ST:60, ST:62R, ST:63, ST:63R, ST:71, ST:72, ST:73**, and **ST:61R** for renovation from outside.
  - (b) "Diffusionsöppet underlagstak – luftning under yttertak" with Bastion (formerly Vempro R+) for tile or concrete tile roofs ventilated under the battens. Quote: "Konstruktionen har bred användning i hela landet med få villkor. Först och främst krävs minst 18 gr lutning för avvattning." Example systems: **ST:64, ST:65, ST:66, ST:66R, ST:67R, SP:61R**.
- For renovation from outside with the vapour-tight variant, quoted: "Det är viktigt att arbetet görs under tält och endast under sommarhalvåret eftersom det är den enda årstiden där fuktkvoten i virket har möjlighet att bli tillräcklig låg med naturens hjälp."
- [isover.se Oventilerad konstruktion (Wayback 2024-04-17)](https://web.archive.org/web/20240417060843/https://www.isover.se/snedtak/oventilerad-konstruktion)

**Simulation premises**
- Quoted from the guide: "Simuleringar har gjorts med beräkningsprogrammet WUFI Pro 6.5 och följande förutsättningar:"
  - "Råsponten är torr och i jämvikt med 70 % RF vid simuleringsstart dvs oktober under ett normalår"
  - "fuktklass 1 (2 g/m3) och fuktklass 2 (4 g/m3)"
  - "Inomhustemperatur 20 °C"
  - "Inget läckage av inomhusluft till konstruktionen"
  - "Ingen skugga från andra byggnader"
  - "12 svenska orter som det finns klimatdata för"
  - "Det finns inget data för atmosfärisk motstrålning för svenska klimatdata. Det betyder att denna faktor estimeras av programmet"
  - "Taklutning 45° mot norr, söder och öster/väster samt låglutande tak (10° norr)"
  - "Alla tak har takunderlagspapp på råsponten och är diffusionstäta"
- [Projekteringsanvisning p.6](https://dam.pim-cps.saint-gobain.com/MAM/assets/1/3B62981E2F1545C6BDCA662FD96434C3/doc/D24C5418ECCB4680839CC904B313D68E/Projekteringsanvisning_isover_vario_xtra.pdf)

**Vario Xtra product sheet and work instruction (both Isover 2024-05)**
- Product sheet values: Sd "ca 25 m" (Zv ca 800×10³ s/m) at low RH and "ca 0,3 m" (Zv ca 12×10³ s/m) at high RH; thickness 0.22 mm; CE-marked to EN 13984; UV exposure up to 18 months.
- Product sheet quotes:
  - "I permanent fuktiga miljöer rekommenderas inte isover vario xtra"
  - "säkerställer funktionen i kompakta tak utan luftspalt"
  - "Rätt användning av isover vario xtra är konstruktionsberoende, vilket ska tas hänsyn till vid projektering."
- Work instruction, on installation-layer placement: "Tumregeln är att folien maximalt får placeras in 1/3 av väggens totala värmemotstånd. Detta räknas från insidan i byggnader med normal fuktbelastning."
- Overlap at least 100 mm, taped with Vario Xtra Tape. Penetrations use Vario Stos 285/195. For the unventilated roof with a diffusion-tight outside, timber must be "under 13-vikt% i såväl takstolarna och nya råsponten innan den ångtäta/tröga underlagspappen läggs".
- [Produktblad (Wayback 2024-09-17)](https://web.archive.org/web/20240917190514/https://www.isover.se/documents/produktdatablad/produktblad-isover-vario-xtra.pdf); [Arbetsanvisning (Wayback 2024-09-17)](https://web.archive.org/web/20240917172555/https://www.isover.se/documents/projekterings-arbetsanvisning/arbetsanvisning-isover-vario-xtra.pdf)

### Inferences
- **Where Viktor's case sits on the Lathund.** Nearest climate is Göteborg. The roof is "Metalliska, icke patinerade" with a bathroom on the upper floor, which the guide says means FK2. On that basis the Lathund reads green for both SE and NW slopes; NW lies between N (green at FK2) and E/W (green). Pure north would only become yellow at FK3.
- **Caveats on that reading.** Viktor's case departs from the simulated premises in ways the guide itself flags as needing "individuell simulering eller bedömning":
  - **30° pitch, not 45°.** A 30° NW slope gets more high-summer sun than a 45° north slope, so this is probably favourable, but it was not simulated.
  - **Exposed outer-archipelago location (Resö), not Göteborg.** There is no coastal/exposure adjustment. The Isolerarna leaflet (section 6) stresses high winter RH in coastal areas.
  - **Unpainted, fresh ZM steel.** The guide assumes metal at α=0.60/ε=0.4 on the basis that metal loses its shine "inom några månader". Whether ZM coatings dull that quickly is not addressed. Lower absorptance means less summer drying; lower emissivity means less night-sky undercooling. The net effect is uncertain, and another researcher is covering the coating optics.
  - **23 mm vs 22 mm råspont.** Negligible.
  - **The underlay sd value is unspecified.** The guide just says "diffusionstät".
- **Isover's own 80 % RF criterion is looser than the regulatory default.** BFS 2024:8 sets 75 % RF unless a well-documented critical level exists (section 6). Isover uses 80 % RF as the mould line with yellow at ~75 %, and justifies it by the temperature dependence of mould growth ("lite högre fuktkvot i virket vintertid"). So "green" in the Lathund (< 70 % RF) is within 75 %, but "yellow" is not automatically compliant.
- **No absolute orientation ban, but strong caveats.** The guide prohibits permanent shade; NW slopes are not prohibited.
- **The guide's coverage has gaps.** An ERV/rotary heat exchanger with moisture recovery would raise the moisture class. The guide assumes no air leakage, so the airtightness requirement is effectively absolute.

### Gaps
- The live isover.se pages (including "Oventilerad konstruktion" and isover.se/kompaktatak) could not be read in 2026 because of the bot wall. The content is from 2024 snapshots.
- The guide gives no numeric airtightness target (q50/n50), no sd requirement or product list for the "diffusionstät underlagspapp", no explicit coastal or exposure limit, and no numeric pitch limits for the vapour-tight variant.
- The guide does not say who at Isover ran the WUFI simulations, which climate-file source was used for the 12 locations (one graph credits "klimatdata från Fuktcentrum"), or which mould criterion was applied beyond RF thresholds. No calculation report has been published.
- Whether the 2024 guide re-ran the simulations or carried over 2015 results is not stated. The Lathund and metal data look identical between versions.

---

## 2. Isover system sheets ST:73 and the "unventilated tile roof" sheets (ST:60/61R/64/65/66R/67R): what they say about metal roofs, pitch and orientation

### Takeaway
- ST:73, "Oventilerat plåttak med lösull [REI30] [46 dB]", is Isover's standard detail for an unventilated metal roof with Vario Xtra. Its web sheet contains **no pitch, orientation, colour or climate conditions**. It only says the roof suits "normal fuktbelastning" and refers to construction-moisture advice.
- The "min 18°" figure applies to the *diffusion-open underlay* family (ST:64/65/66/66R/67R, with Bastion/Vempro under ventilated tiles). It does **not** apply to the vapour-tight variant that Viktor proposes.
- Isover's own pages are inconsistent here: the ST:64 sheet states min **15°**.

### Cited Findings
- **ST:73 text.** Quote: "En effektiv, platsbesparande, brand- och fuktsäker takkonstruktion lämplig för enfamiljs- och flerfamiljshus med fokus på hus för hållbart byggande, exempelvis passivhus. Taket är uppbyggt med limträbalk och utan luftspalt med ISOVER Vario® Xtra på insidan … Konstruktionslösningen är lämplig för byggnader med normal fuktbelastning inomhus, t ex bostäder och torra lokaler … den inte rekommenderas i konstant hög fuktighet inomhus, exempelvis simhallar."
  - Listed products: InsulSafe, Vario Xtra, ULTIMATE Träregelskiva 36 c450.
  - The only linked document is "Arbetsanvisning: Lufttäthet och fuktsäkerhet invändigt". Unlike ST:60, the Projekteringsanvisning is *not* linked from ST:73.
  - [ST:73 (Wayback 2024-09-15)](https://web.archive.org/web/20240915095909/https://www.isover.se/konstruktion/st73-oventilerat-plattak-med-losull-rei30-46-db)
- **ST:60, "Oventilerat tegeltak med skivor".** Despite the name, it belongs to the vapour-tight-underlay family according to the "Oventilerad konstruktion" page. It has a total of 315 mm insulation, the same "normal fuktbelastning" text, and links the Projekteringsanvisning. [ST:60 (Wayback 2024-04-17)](https://web.archive.org/web/20240417070416/https://www.isover.se/konstruktion/st60-oventilerat-tegeltak-med-skivor-rei30-48-db)
- **ST:64, diffusion-open underlay.** Quotes:
  - "Konstruktionen kan användas till alla diffusionsöppna takbeklädnader, som betong och tegelpannor. Taklutningen ska vara minst 15 grader för att säkerställa underlagsdukens funktion."
  - "Råspontens diffusionströghet bromsar fuktvandringen utåt. För fuktig inomhusmiljö leder därför till att råsponten fuktas upp."
  - [ST:64 (Wayback 2024-06-14)](https://web.archive.org/web/20240614193844/https://www.isover.se/konstruktion/st64-oventilerat-tegeltak-med-losull-rei30-48-db)
- **ST:66R and ST:67R.** The related-systems blurbs say: "ST:66 R är en oventilerad snedtakslösning med minst 18° taklutning … Lösningen kan användas vid byte av råspont", and the same for ST:67R. A further blurb reads: "Oventilerad snedtakslösning med luftning under yttertaket vid taklutning på minst 18°." [ST:73 page related-systems list (Wayback 2024-09-15)](https://web.archive.org/web/20240915095909/https://www.isover.se/konstruktion/st73-oventilerat-plattak-med-losull-rei30-46-db)
- **Diffusion-open family page.** Quote: "Först och främst krävs minst 18 gr lutning för avvattning." [isover.se Oventilerad konstruktion (Wayback)](https://web.archive.org/web/20240417060843/https://www.isover.se/snedtak/oventilerad-konstruktion)
- **2015 guide.** It said the diffusion-open alternative (Vempro R+) applies to "Tak med minst 15 graders lutning", and that "Taktäckningen ska vara diffusionsöppen och/eller ska det finnas ventilation under taktäckningen." [2015 version](https://web.archive.org/web/20230330145724/https://www.isover.se/documents/projekterings-arbetsanvisning/isover-vario-xtra-projekteringsanvisning-2015-02.pdf)
- **ST:73 on BIMobject.** ST:73 is also published there ("ST:73 Oventilerat plåttak med lösull [REI30] [46 dB]"), but the page returned 403 to automated fetch. [BIMobject iso_lt_02](https://www.bimobject.com/sq/isover-se/product/iso_lt_02)

### Inferences
- For Viktor's metal roof (vapour-tight bitumen underlay, no ventilation under the sheet), the relevant Isover family is ST:73 / ST:71 / ST:72 / ST:60 / ST:63. Its governing document is the Projekteringsanvisning, not the 18° tile rule.
- At 30°, Viktor's pitch satisfies even the 15–18° tile-family threshold, so pitch is not a formal obstacle in any Isover document.
- ST:73 uses glulam beams rather than trusses. The guide notes that "mängden av inbyggt virke" can influence results.

### Gaps
- The "Tekniska detaljer" tabs (layer thicknesses and drawings) for ST:73, ST:61R, ST:65 and ST:66R were not captured in text form, because they are image or JS content. ST:65, ST:61R, ST:66R and ST:67R pages were not individually retrieved.
- Current 2026 versions of these sheets are unverified (bot wall).

---

## 3. Third-party approval or certification (RISE typgodkännande, Sitac, P-märkning, SINTEF TG, ETA)

### Takeaway
I found **no third-party approval or certification of the unventilated roof system** (Vario Xtra + vapour-tight underlay on råspont): no RISE/Sitac typgodkännande, no P-märkning, no SINTEF Teknisk Godkjenning, and no ETA. The only conformity evidence is product-level: CE marking of the foil to EN 13984, a DoP, and an EPD. The system's suitability rests solely on Isover's own design guide.

### Cited Findings
- **Product-level evidence only.** The Vario Xtra product sheet lists "CE-märkt: EN 13984". Isover publishes a DoP ("vario-xtra-002.pdf") and an EPD for the foil. [Produktblad (Wayback)](https://web.archive.org/web/20240917190514/https://www.isover.se/documents/produktdatablad/produktblad-isover-vario-xtra.pdf); EPD listed at [Environdec EPD-IES-0001141](https://environdec.com/library/epd1141)
- **SINTEF search.** Searches of SINTEF Certification surfaced TGs for other roofing and insulation products (e.g., TG 20844 Unilin Utherm Roof, TG 20874 BEWI uniPIR, TG 2281 Protan), but **none for Vario Xtra or an Isover compact roof**. SINTEF does publish generic "Retningslinjer for SINTEF Teknisk Godkjenning: Dampsperrer" (2019). [SINTEF Certification downloads, e.g. TG 20844](https://sintefcertification.no/Product/Download/11530); [SINTEF guideline for vapour barriers](https://www.sintefcertification.no/file/index/4940)
- **Industry expectation in 2010.** Quote: "Det krävs att lösningarna är typgodkända, P-certifierade, Sitac-certifierade eller på något annat sett provade för att man ska våga bygga utan luftspalt." [SBUF 12321 report, section 5.5; info sheet](https://vpp.sbuf.se/Public/Documents/InfoSheets/PublishedInfoSheet/71bdbceb-dfe6-40ab-91bb-2c467b935380/SBUF_1017_p.pdf)
- **Boverket's new rules.** They are function-based and "innehåller i huvudsak inte längre några allmänna råd eller hänvisningar till standarder", so there is no Boverket list of approved roof types. [Boverket – Boverkets nya byggregler](https://www.boverket.se/sv/PBL-kunskapsbanken/regler-om-byggande/nya-byggregler/)

### Inferences
- The SBUF 2010 wish for typgodkända or certified compact-roof solutions appears still unmet for this system as of 2026, based on absence of evidence in searches.
- The responsibility for demonstrating moisture safety therefore falls on the project's own fuktsäkerhetsprojektering (section 6).

### Gaps
- The RISE certification database and the Sitac/Kiwa register were not queried directly (no hits via search). A direct registry search would make the "none found" conclusion firmer.
- The Norwegian Isover (formerly Glava) documentation was not checked for a Norwegian TG or Byggforsk detail.

---

## 4. Moisture calculations underlying the Swedish guidance

### Takeaway
- The Swedish guidance rests on **Isover's own 1-D WUFI Pro simulations**. The runs cover:
  - 12 Swedish locations;
  - 45° N/S/E-W slopes plus 10° N;
  - three roof surface types (metal α0.60/ε0.4, red α0.67/ε0.9, black α0.91/ε0.9);
  - EN 13788 moisture classes 1–2 (with class 3 shown in the Lathund).
- Assumptions: no air leakage, no shading, råspont starting at 70 % RF equilibrium in October, and estimated (not measured) atmospheric counter-radiation.
- No standalone calculation report is published, and the authors are not named.
- The independent calculations found (SBUF 2010) studied an older Vario product under harsher assumptions and **failed** the analogous build-up.

### Cited Findings
- **Isover premises.** WUFI Pro 6.5 (2024 version) / 5.2 (2015 version); 12 locations; 45° N, S, E/W and 10° N; FK1 2 g/m³ and FK2 4 g/m³; 20 °C indoors; no leakage; no shading; counter-radiation "estimeras av programmet"; roof coverings "från mellanfärger som röda takpannor till svarta … Även metalliska tak finns med". [Projekteringsanvisning p.6](https://dam.pim-cps.saint-gobain.com/MAM/assets/1/3B62981E2F1545C6BDCA662FD96434C3/doc/D24C5418ECCB4680839CC904B313D68E/Projekteringsanvisning_isover_vario_xtra.pdf); [2015 version](https://web.archive.org/web/20230330145724/https://www.isover.se/documents/projekterings-arbetsanvisning/isover-vario-xtra-projekteringsanvisning-2015-02.pdf)
- **The 12 locations:** Kiruna, Östersund, Luleå, Umeå, Borlänge, Karlstad, Stockholm, Göteborg, Norrköping, Växjö, Visby, Lund. [Projekteringsanvisning p.8](https://dam.pim-cps.saint-gobain.com/MAM/assets/1/3B62981E2F1545C6BDCA662FD96434C3/doc/D24C5418ECCB4680839CC904B313D68E/Projekteringsanvisning_isover_vario_xtra.pdf)
- **SBUF 12321 (2010).** WUFI 4.2 + m-model + SPIK. Quote: "Taken är räknade i Lund med 45º taklutning riktade mot norr, svart takyta, inomhusklimat enligt EN15026 (fuktlast RF 50-70%), beräkning startar 2009-10-01 och slutförs 2012-04-01." [SBUF 12321 report p.21 (info sheet link)](https://vpp.sbuf.se/Public/Documents/InfoSheets/PublishedInfoSheet/71bdbceb-dfe6-40ab-91bb-2c467b935380/SBUF_1017_p.pdf)
- **Background on the polyamide membrane.** Isover states the polyamide variable vapour retarder was invented in 1995 at Fraunhofer IBP "så att det blev möjligt att bygga kompakta tak utan ventilationsspalt". [isover.se "Hur fungerar egentligen…" (Wayback 2017)](https://web.archive.org/web/20170218204729/http://www.isover.se/hur-fungerar-egentligen-den-variabla-angbromsen-isover-varior-xtra)
- **Field data on compact roofs, via an LTH literature review.** Langmans et al. 2017 (Belgium) measured compact roofs with smart vapour retarders:
  - "Kulören på det vattentäta membranet har en avgörande inverkan … vatteninnehållet i träelementen var högre när man använde ett vitt takmembran istället för ett svart."
  - The plywood deck "utsätts … för en gradvis uppfuktning under den kalla säsongen som blir allvarligare om den kombineras med en smart ångbroms", considered acceptable if moisture content stays below 16 % with no year-on-year accumulation.
  - [Harderup, LTH TVBH-3071 / SBUF 11765 (2022), section 2.14](https://lup.lub.lu.se/search/files/115454412/Provhuset_TVBH_3071_Digital_version_220317.pdf)

### Inferences
- The Isover Lathund is a generic manufacturer screening tool, not a project-specific moisture design. It omits several factors relevant to Resö:
  - 30° pitch;
  - an outer-coast climate file;
  - measured night-sky radiation;
  - low-emissivity fresh ZM;
  - an air-leakage source term (e.g., WUFI's IBP infiltration model);
  - year-to-year climate variation (normal year only).
- A project WUFI run with Viktor's parameters would answer the guide's own call for "individuell simulering eller bedömning".

### Gaps
- No Isover calculation report, no climate-file provenance for the 12 locations, and no named consultant were found.
- No Swedish field measurements of the Vario Xtra + bitumen-on-råspont compact roof were found.

---

## 5. SBUF 12321 "Bygg fuktsäkra takkonstruktioner" (Skanska, 2010): findings relevant to unventilated råspont + vapour-tight underlay + variable vapour retarder

### Takeaway
- The 2010 SBUF study calculated an Isover compact roof that is nearly identical in principle to Viktor's: underlagspapp, 22 mm råspont, about 365 mm glass wool, and Isover **Vario (KM) Duplex**, the predecessor of Vario Xtra. It found it to be a **high-risk construction**: råspont RF about 92–94 %, moisture content about 24–25 %, critical duration ratio 2.65.
- However, the case used black roofing, **north-facing 45° in Lund**, a **high indoor moisture load (EN 15026, 50–70 % RH)**, 80 % RF initial build moisture, and an older membrane. Isover itself did not recommend Vario Duplex at that moisture load.
- The report's general conclusion is that neither ventilated nor unventilated is inherently better; material combination and workmanship decide.

### Cited Findings
- **Report identity.** Camilla Persson Lidgren, Skanska Teknik och Projekteringsledning, report dated 2010-07-07, 76 pages + appendices. The SBUF info sheet 10:17 says the report "kan laddas ner från www.sbuf.se under projekt 12321". [SBUF Informerar 10:17](https://vpp.sbuf.se/Public/Documents/InfoSheets/PublishedInfoSheet/71bdbceb-dfe6-40ab-91bb-2c467b935380/SBUF_1017_p.pdf)
- **Main conclusion.** Quote: "Det går inte att säga att en ventilerad lösning är bättre än en oventilerad eller tvärtom, det är sammansättningen mellan material och utförandet som är viktig." Also: "De flesta bygger i dag traditionellt med en ventilerad takkonstruktionslösning som visar sig inte klara dagens krav." [SBUF 12321 summary](https://vpp.sbuf.se/Public/Documents/InfoSheets/PublishedInfoSheet/71bdbceb-dfe6-40ab-91bb-2c467b935380/SBUF_1017_p.pdf)
- **Acceptance criteria used:** BBR 6:52; target moisture content 15 % at installation per AMA08; m-model critical duration ratio KVK < 1. [SBUF 12321 summary](https://vpp.sbuf.se/Public/Documents/InfoSheets/PublishedInfoSheet/71bdbceb-dfe6-40ab-91bb-2c467b935380/SBUF_1017_p.pdf)
- **Roof no. 5 (Isover compact roof with Vario KM Duplex UV).** Build-up: betongtakpannor, läkt, underlagspapp, 22 råspont, 45×360 Kerto, 195+170 Isover bjälklagsskiva 36, Vario Duplex, 45 UNI-skiva, 13 gips.
  - WUFI råspont RF max ≈94 / 93 / 92 % in years 1–3; moisture content ≈25 / 24 / 24 %; KVK 2.65; "GODKÄND: NEJ".
  - Quote: "Denna kurva visar att det är hög halt med byggfukt första året och detta byggs på och blir ännu högre år två."
  - Quote: "Dessa beräkningar visar höga fuktvärden och Isover rekommenderar att man inte använder Vario Duplex vid RF 50-70%, vilket de bedömer som högre än normalfallet."
  - [SBUF 12321 report section 5.7 and table p.65](https://vpp.sbuf.se/Public/Documents/InfoSheets/PublishedInfoSheet/71bdbceb-dfe6-40ab-91bb-2c467b935380/SBUF_1017_p.pdf)
- **General comment on compact roofs.** Quote: "Kräver stor fokus på byggfuktshantering. Konstruktionen är känslig i drift vid högre fuktbelastning inomhus. Mögelmodell behöver tillämpas för att kunna godkänna konstruktionen." [SBUF 12321 report p.37, p.42](https://vpp.sbuf.se/Public/Documents/InfoSheets/PublishedInfoSheet/71bdbceb-dfe6-40ab-91bb-2c467b935380/SBUF_1017_p.pdf)
- **The traditional ventilated reference also failed.** Roof no. 1 (betongpannor, underlagspapp, 17 råspont, 50 mm air gap, 350 mineral wool, PE foil): råspont RF ≈91 / 82 / 80 %, moisture content 23 / 19 / 19 %, KVK 1.83, "NEJ". A ventilated roof with 50 mm EPS on the råspont (no. 2) passed (KVK 0.56). [SBUF 12321 report p.64](https://vpp.sbuf.se/Public/Documents/InfoSheets/PublishedInfoSheet/71bdbceb-dfe6-40ab-91bb-2c467b935380/SBUF_1017_p.pdf)
- **Recommendations.** Quotes:
  - "Gör beräkningar och mätningar!"
  - "Det är viktigt att bygga med så lite byggfukt som möjligt samt undvika luft- och vattenläckage."
  - "Det är viktigt att leverantörer som presenterar konstruktionslösningar har räknat igenom dem med många olika alternativ samt utfört praktiska mätningar i byggda hus."
  - Calculations assumed "en perfekt konstruktion utan någon ev. läckage".
  - [SBUF 12321 report section 7](https://vpp.sbuf.se/Public/Documents/InfoSheets/PublishedInfoSheet/71bdbceb-dfe6-40ab-91bb-2c467b935380/SBUF_1017_p.pdf)

### Inferences
- SBUF no. 5 is the closest independent Swedish calculation of the principle, and it failed. But it was a worst-case set:
  - north 45°;
  - concrete tiles;
  - EN 15026 high moisture load, which is well above EN 13788 class 2;
  - 80 % RF build moisture versus Isover's 70 % RF (13 %) start condition;
  - the older Duplex membrane.
- It cannot be read directly onto Viktor's case. It does show how sensitive the concept is to initial build moisture and indoor moisture load.
- The SBUF result for the traditional ventilated roof (no. 1) is also relevant to Viktor's alternative: a ventilated air gap under råspont is not automatically safe in southern-Sweden climates.

### Gaps
- The exact direct URL of the SBUF 12321 final-report PDF was not found; it was cited via the SBUF info sheet. The local copy is /home/vron/agent-jobs/39q3/downloads/sbuf12321/r.pdf.
- No SBUF follow-up specifically on Vario Xtra compact roofs was found. SBUF 13098 (Mundt-Petersen, LTH, moisture-safe timber roofs guidance) was mentioned in search results but not reviewed.

---

## 6. Swedish regulatory frameworks: BBR / Boverket's new rules (BFS 2024:8), ByggaF, AMA Hus

### Takeaway
- Boverket's rules neither prohibit nor endorse unventilated pitched roofs.
- Since 1 July 2025 the moisture rules have been in **BFS 2024:8**, which replaced BBR 6:5. They require a documented, professional fuktsäkerhetsprojektering that compares expected moisture states with the highest permissible ones. **75 % RF is the default maximum** unless a well-documented critical level exists.
- Boverket's guidance on compact roofs stresses the very low drying capacity and the build-moisture risk.

### Cited Findings
- **The new rules.** Boverket's "nya byggregler" consist of separate regulations that replaced BBR and EKS. Moisture now sits in BFS 2024:8. Quote: "Reglerna innehåller i huvudsak inte längre några allmänna råd eller hänvisningar till standarder." [Boverket – Boverkets nya byggregler](https://www.boverket.se/sv/PBL-kunskapsbanken/regler-om-byggande/nya-byggregler/)
- **Timing.** The new rules were decided in December 2024 and took effect 1 July 2025. [Boverket – byggregler beslutade](https://www.boverket.se/sv/hallbar-stad/aktuellt/byggregler-beslutade/)
- **BFS 2024:8, 7 kap. 1 §.** Quotes:
  - "Fukttillstånden i byggnadsdelar får inte överskrida de högsta tillåtna fukttillstånden. Om det inte finns något väl undersökt och dokumenterat högsta tillåtna fukttillstånd för ett material eller en produkt, ska en relativ fuktighet på 75 procent anses vara högsta tillåtna fukttillstånd."
  - Special account must be taken of: "byggfukt", "luftrörelser inom, genom och mellan byggnadsdelar", "ångtransport", and "om delar av byggnaden kan förväntas bli kallare än det omgivande klimatet".
  - [Boverket PBL kunskapsbanken – Fuktsäkerhet (last changed 1 July 2026)](https://www.boverket.se/sv/PBL-kunskapsbanken/regler-om-byggande/boverkets-byggregler/fuktsakerhet/)
- **Fuktsäkerhetsprojektering.** BFS 2024:8 1 kap. 8–9 § requires professional design that is documented (unless "obehövligt"). Boverket guidance, quoted: "I en fackmässig fuktsäkerhetsprojektering utförs en riskbedömning baserat på vald utformning, byggnadens specifika förutsättningar och den avsedda användningen. Förväntade fukttillstånd jämförs med tillåtna fukttillstånd …" Also: "Var byggnaden är placerad har stor påverkan på fukttillstånd." [Boverket – Fuktsäkerhet](https://www.boverket.se/sv/PBL-kunskapsbanken/regler-om-byggande/boverkets-byggregler/fuktsakerhet/)
- **Condensation, 7 kap. 10 §.** Quote: "Om byggnadsdelar kan förväntas utsättas för kondens i skadlig omfattning, ska det finnas funktioner som begränsar mängden kondens eller dess skadeverkningar." [Boverket – Fuktsäkerhet](https://www.boverket.se/sv/PBL-kunskapsbanken/regler-om-byggande/boverkets-byggregler/fuktsakerhet/)
- **Boverket guidance on compact roofs (published 2021-12-15, updated 2023-03-20, filed under low-slope roofs/terraces but written generically).** Quotes:
  - "Ett kompakt tak har dessutom ofta en ång- och lufttät insida och ett tätskikt på utsidan, vilket gör att uttorkningsförmågan blir mycket låg. En liten mängd byggfukt kan därmed ge hög sannolikhet för omfattande skador över tid."
  - Recommended actions include: "Bedöm vilken mängd byggfukt konstruktionen klarar vad avser skiktens ångtäthet", "Använd material med lågt fuktinnehåll", and "Projektera för ett väl anpassat väderskydd".
  - The page links SINTEF's report "Selvuttørkingsmekanismer for kompakte tak".
  - [Boverket – Risker med byggfukt i kompakta tak](https://www.boverket.se/sv/byggande/forebygg-fel-brister-skador/risker-byggande/risker-fuktskador/fuktrisker-yttertak/takterasser/risk-for-byggfukt/)
- **ByggaF.** The 2015 Isolerarna leaflet quotes the old BBR: "vid projektering, utförande och kontroll av fuktsäkerheten kan Branschstandard ByggaF - metod för fuktsäker byggprocess användas som vägledning." [Isolerarna leaflet (www.isolerarna.se)](https://www.isolerarna.se)
- **Old BBR 6:52 (BFS 2006:12).** It contained the same 75 % RF default, quoted in SBUF 12321. Quote: "Det är svårt att klara 75 % RF för de vanligaste takkonstruktioner som byggs idag." [SBUF 12321 summary](https://vpp.sbuf.se/Public/Documents/InfoSheets/PublishedInfoSheet/71bdbceb-dfe6-40ab-91bb-2c467b935380/SBUF_1017_p.pdf)

### Inferences
- A compact roof with two vapour-retarding layers and wood in the cold zone is not a case where moisture damage "inte kan uppstå". A documented fuktsäkerhetsprojektering is therefore required under BFS 2024:8 1 kap. 9 § and 7 kap. 1 §.
- Following Isover's Lathund may form part of that documentation, but:
  - Isover's yellow band (~75 % RF) sits at the regulatory default;
  - its pass line of 80 % RF would need a "väl undersökt och dokumenterat" critical moisture state for spruce råspont, e.g., a temperature- and duration-dependent mould model;
  - project deviations (30°, Resö, ZM finish) need assessment.
- Hiring a fuktsakkunnig (e.g., ByggaF-certified) and running a project WUFI calculation is the defensible route. This is my interpretation, not an explicit Boverket demand.
- For a self-builder, the kontrollansvarig or byggnadsnämnd may ask for the fuktsäkerhetsprojektering in the kontrollplan. This is interpretation and was not verified for Tanum.

### Gaps
- **AMA Hus** (current AMA Hus 24) text on underlay ventilation and target moisture content could not be accessed (paywalled at Svensk Byggtjänst). Whether AMA Hus requires a ventilated air gap under råspont, or gives a target moisture content for råspont other than 15–16 %, remains unverified.
- The underlay manufacturers' installation instructions (e.g., Icopal/Mataki/Bauder underlagspapp) on whether an air gap under the råspont is required were not checked. A byggahus "fråga experten" item suggests some roofing firms insist on it.
- The ByggaF 2026 version, and whether it has a specific position on compact pitched roofs, was not checked.

---

## 7. Other manufacturers with equivalent systems in Sweden

### Takeaway
- Among the major Swedish insulation brands checked, **only Isover** publishes a Swedish design guide for the *vapour-tight-underlay-on-råspont* compact pitched roof.
- **Rockwool Sweden** explicitly requires a *diffusion-open* underlay if there is no air gap.
- **Isocell** promotes vapour-open (diffusion-open outside) builds.
- pro clima markets INTELLO for diffusion-tight-outside roofs (metal, bitumen underlays), but on a calculation-required basis (German-language brochure). I found no Swedish-specific pro clima design guide.
- Paroc, Knauf, Hunton, Ampack and Ecocell were not found to publish an equivalent Swedish vapour-tight compact-roof guide.

### Cited Findings
- **Rockwool Sweden** ("Inredd vind" page, undated). Quotes: "För isolering utan luftspalt måste diffusionsöppen underlagstäckning användas", and "I övriga fall bör luftspalt vara ca 25-45 mm." [Rockwool – Inredd vind](https://www.rockwool.com/se/produkter-och-konstruktioner/takisolering/snedtak/inredd-vind)
- **Isocell** (Swedish brochure "Bygg lufttätt och diffusionsöppet", created 2026-02-11). Its concept is diffusion-open throughout: an outer wind- and rain-tight layer plus inner airtight layers (AIRSTOP range). [Isocell – LOESUNG LDH im Detail SV](https://www.isocell.com/fileadmin/pim_copy/LOESUNG/LOESUNG_LDH_im_Detail_SV.pdf)
- **Isolerarna** (Lösullsentreprenörerna inom Sveriges Byggindustrier; leaflet "Med eller utan luftspalt i parallelltak?", Lars Tobin, Anneling Tobin Consult AB, created 2015-09). It is an industry, not manufacturer, view:
  - "Fuktproblem kan uppstå i alla delar av landet men särskilt i södra Sverige och i kustnära områden är relativa fuktigheten under vintern hög."
  - "Kompakta konstruktioner kräver dock användning av rätt typ av variabel ångbroms, samt god kunskap kring byggnation."
  - For the unventilated roof with a variable vapour retarder (construction 3): "Vid mycket tjocka isoleringar närmar sig dock klimatet i konstruktionens yttre delar kritisk RF för trä i framför allt södra Sverige … Ändrad fuktbelastning från inne (ändrad verksamhet) kan ändra fuktsäkerheten hos konstruktionen så att konstruktionen inte kan accepteras … Var noga med att följa leverantörens projekterings- och arbetsanvisningar."
  - For two tight layers with a *constant* vapour retarder: "Av erfarenhet vet vi att detta i normalfallet är en riskkonstruktion."
  - Conclusion: "om man har två täta skikt i konstruktionen krävs att man har mycket god kontroll på bland annat utförande och beständighet … När tveksamhet råder kring val av konstruktionslösning görs alltid en separat fuktprojektering."
  - On metal roofs in the ventilated, externally insulated case: "plåttak i kombination med tjock isolering … kan leda till att fuktnivåerna vid underlagstaket i kustnära klimat blir nära kritiskt klimat för trä."
  - [Isolerarna (www.isolerarna.se)](https://www.isolerarna.se) (the exact PDF URL was not found; local copy at downloads/isolerarna_fuktinfo/f.pdf)
- **SBUF 12321 (2010) on other compact-roof systems.** Thermofloc cellulose with a diffusion-open roof underlay and a vapour retarder (no. 4) passed with KVK 0.80. The Tyvek-membrane compact roof (no. 7) narrowly failed (KVK 1.02). Rockwool showed an unventilated turf roof. [SBUF 12321](https://vpp.sbuf.se/Public/Documents/InfoSheets/PublishedInfoSheet/71bdbceb-dfe6-40ab-91bb-2c467b935380/SBUF_1017_p.pdf)

### Inferences
- The vapour-tight compact pitched roof is essentially an Isover-specific design route in Sweden.
- The mainstream alternative "compact" route is a diffusion-open underlay: Isover Bastion, Rockwool's requirement. On råspont under metal, that route would need a ventilated or drained gap under the sheet, which changes Viktor's build-up.

### Gaps
- Paroc, Knauf Insulation, Hunton (wood-fibre), Ecocell/Ekovilla, Ampack (Ampatex Variano) and pro clima's Swedish distributor were not searched in depth. Absence of evidence is not evidence of absence.
- No Swedish-language pro clima design guide for INTELLO under bitumen-on-råspont was found.
