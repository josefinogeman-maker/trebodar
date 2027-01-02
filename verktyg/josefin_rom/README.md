# Josefins innredning, versjon 5: alle rommene

Lagret 1. januar 2027, kjøkkenet oppdatert 2. januar 2027. Dette er oppsettet (skriptene), ikke de ferdige bildene. Husets modell er uendret.
Rommene ligger to steder: noen er laget direkte i Blender og ligger i denne mappen, resten tegnes i husets vanlige
renderer og ligger i `verktyg/modellering/blender/`. Versjon 1 til 4 er tidligere commits på samme gren.

## Rom i denne mappen

| Rom | Mappe | Status |
|---|---|---|
| Det store soverommet og syrommet | `soverom_syrom/` | Godkjent |
| Gjesterommet | `gjesterom/` | Hovedvalgene er tatt, garderobe B |
| Barnrom med 3D-bølger og skjult tredør | `barnrom_bolger/` | Hovedvalgene er tatt |
| Barnrom med vinterfjell | `barnrom_fjell/` | Hovedvalgene er tatt |

## Rom i husets renderer (`verktyg/modellering/blender/`)

| Rom | Fil | Bilder | Status |
|---|---|---|---|
| Badet | `josefin_rodhus.py` | `RHBM…` | Godkjent |
| Kjøkkenet | `josefin_matplass.py` | `MG…7ad-bredhvit3…` | Godkjent 2. januar: hvit hette, dypere vindusbrett og én enkel askehylle med bilde og plante |
| Matplassen | `josefin_matplass.py` | `MGC7ad-bredhvit3-blaa`, `MGL7ad-bredhvit3-blaa` | De blå tekstilene er godkjent. Den store veggen og lampen i bokhyllen er åpne |
| Hallen | `josefin_rodhus.py` | `RHAHn…`, `RHAHp…` | Under arbeid, skisser |
| Stuen | `josefin.py`, `josefin_mobler.py`, `josefin_kart.py` | `J1` til `J9` | Versjon 4 med blått i stedet for grønt: godkjent. `BLATT = False` gir fargene i versjon 4 |

De godkjente dagsbildene av badet er tatt i overskyet lys, 20. april kl. 14.00 (`(4, 20, "14:00", "mulet")`), ikke i sol.

Utsnittene står i `modeller/trebodar/vyer.py`, og `rendera.py` henter inn rommet når bildets navn begynner med MP, MG eller RH.
Andre bildenavn er eldre forslag, beholdt for sammenligning. Forkastede forslag til barnerommene er ikke med.

## Slik kjøres rommene i denne mappen

`pip install bpy==5.3.1`. Skriptene leser huset som GLB fra `/tmp/hus/hus.glb` (`./mod bygg`; laget med modellen fra 29. desember 2026).
De siste to tallene er bildets bredde og antall sampler.

- Soverom og syrom: legg filene i `/tmp/sov`, kjør `prep.py`, så
  `BLAA=vegg DORER=ask python3 sov22.py ut.png <utsnitt> 1600 20`.
  Utsnitt: bed, kunst, pult2 (soverommet), tak, sy3, st2, inn, syinn, fk (syrommet).
- Gjesterommet: `prep.py` lager `/tmp/gj/rom.blend`, så `BLA=tekstil GARD=B python3 gjest7.py ut.png inn 1200 20`. `GARD=A` gir garderobe fra vegg til vegg.
- Barnrom med bølger: `DOR=tre python3 barnrom_bolger.py ut.png 1 1200 20`. `AP` er dørens åpning i grader.
- Barnrom med fjell: `VAR=B FOTO=svalbard MOTIV=/tmp/ut/rype_hvit.png python3 barnrom_fjell.py ut.png 1 1200 20`.

## Bilder som er utelatt fordi repoet er offentlig

- `k_hennes.png`: familiens eget innrammede trykk over sengen. `kunst.py` lager den av et privat foto, og lager også de to
  andre motivene, så skriptet må ha et foto å lese. Uten bildene stopper `sov22.py`; bruk et hvilket som helst bilde i samme format.
- `/tmp/ut/svalbard_h.png`: tapetet Cold Mountains in Svalbard, photowall.no.
- `/tmp/ut/rype_hvit.png`: plakaten med hvit rype, printler.com/uk/poster/171073.
- Tre bilder i `modeller/trebodar/texturer/`. Kjøkkenet og matplassen trenger benkeplaten, hallen og badet trenger alle tre:
  - `josefin_limestone.jpg`: flisen J-Limestone Select White Honed, bricmate.no/produkter/gulv-vegg/j-limestone-select-white-honed
  - `josefin_benkeplate.jpg`: benkeplaten 100136 (hele platen, 1590 x 3200 mm), bricmate.no/produkter/benkeplater/limestone-select-white-honed
  - `josefin_hallbilder_dov.jpg`: motivene på bildeveggen i hallen. Hvilket som helst bilde kan stå i stedet.

## Kontroll

Filene i husets renderer er skrevet av fra arbeidskopien og kontrollert mot den på linjetall, størrelse og syntaks.
De er ikke rendret på nytt fra denne grenen.
