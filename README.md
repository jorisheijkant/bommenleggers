# Bommenleggers
In deze _repository_ staat de code om vonnissen te analyseren op het gebied van het plaatsen van explosieven. Er zijn twee dingen die de code doet: het scrapet vonnissen van [rechtspraak.nl](https://rechtspraak.nl) en het categoriseert de vonnissen. 

Deze code is geschreven in het kader van een cursus AI-gebruik voor journalisten van het [Fonds Bijzondere Journalistieke Projecten](https://fondsbjp.nl/). 

## Benodigdheden
De scripts zijn geschreven in Python. Gebruik een moderne versie, het aantal benodigde libraries is verder vrij beperkt. 

Als je bestaande uitspraken wilt labelen, plaats ze dan in de map `data/uitspraken/`

## De scripts 
- `label_uitspraken.py` neemt de uitspraken in de uitsprakenmap en labelt de data op het gebied van de leeftijd van de dader, het doelwittype etc. 
- Zie hiervoor ook de klasse `classes/Uitspraak.py` en de prompt in `functions/label_with_llm.py`. Daarin staat gedefinieerd welke data we eraan hangen. 

### TODO
- Het scrapen van rechtspraak.nl moet nog worden ingeregeld en gekoppeld aan het labelingsproces.
- Het volledige model koppelen aan de labeling, nu slaat Claude nog op tilt door alle gevraagde info (zie `Uitspraak` vs. `UitspraakVolledig` in de `classes/`-map).
