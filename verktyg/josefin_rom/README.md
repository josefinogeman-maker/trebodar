# Josefins innredning, versjon 5: rommene som er laget direkte i Blender

Lagret 1. januar 2027. Dette er oppsettet (skriptene), ikke de ferdige bildene. Husets modell er uendret.
Stuen ligger for seg, i `verktyg/modellering/blender/josefin*.py` (versjon 4).

| Rom | Mappe | Status |
|---|---|---|
| Det store soverommet og syrommet | `soverom_syrom/` | Godkjent |
| Gjesterommet | `gjesterom/` | Hovedvalgene er tatt, garderobe B |
| Barnrom med 3D-bølger og skjult tredør | `barnrom_bolger/` | Hovedvalgene er tatt |
| Barnrom med vinterfjell | `barnrom_fjell/` | Hovedvalgene er tatt |

Badet (godkjent), hallen, kjøkkenet og matplassen er **ikke** med her.

## Slik kjøres de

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
