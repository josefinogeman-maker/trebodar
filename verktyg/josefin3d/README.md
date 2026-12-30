# 3D-turen med Josefins inredning

Sidan där man går runt i huset, på telefonen eller datorn, med ljuset för dag och kväll uträknat i förväg.
Den byggs ur modellens GLB och scenens beskrivning (som `./mod rendera` skriver) och möblerna i
`verktyg/modellering/blender/josefin.py`.

| Steg | Fil |
|---|---|
| Det som syns inifrån, uppdelat för ljuset | `bygg3d.py` |
| Ljuset per hörn (Cycles), dag och kväll | `lys3d.py` |
| Bilder, nät och var man kan gå | `pakk.py` |
| Sidan | `side/index.html` |

Sökvägarna överst i filerna gäller Claudes arbetsyta.

## Versioner

| Version | Commit | Innehåll |
|---|---|---|
| vardagsrum v1 | `bb33fb6` | Soffa, stolar, bord, karta, hyllor, golvlampa, vit panel, ekgolv |
| vardagsrum v2 | `7bdd91b` | Läslampa vid soffan, starkare ljuskällor i VL45, kvällsvy |
| vardagsrum v3 | den här | 3D-turen genom hela huset |
