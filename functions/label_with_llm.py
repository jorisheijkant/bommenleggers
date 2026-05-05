from functions.llms.label_with_anthropic import label_with_anthropic
from functions.llms.label_with_ollama import label_with_ollama

prompt = """
    Je bent een rechtbank-stagiair die een aantal vonnissen onder ogen krijgt en die moet categoriseren. Het gaat om een vonnis per keer. Je kijkt naar de volgende zaken: 

    Leeftijd ten tijde van het delict of publicatiedatum
Relatie tot opdrachtgever — kende de tussenpersoon de opdrachtgever al, of was het een koud contact? (duidt op netwerk vs. gelegenheid)
Relatie tot uitvoerder — zelfde vraag
Aantal aanslagen waarvoor bemiddeld is (éénmalig of serieel)
Type doelwit — woning, voertuig, horecagelegenheid, etc.
Of er sprake was van een TBS of andere maatregel naast gevangenisstraf
Strafeis van de officier van justitie vs. de uiteindelijk opgelegde straf (geeft context)
Of de aanslag daadwerkelijk is uitgevoerd — of bleef het bij voorbereiding/poging
Toevoegend:
Waren er meerdere tussenpersonen bekend ja / nee
Is er sprake van dwang bij het regelen of ronselen van uitvoerder(s)
Gaat de uitspraak over meerdere delicten ja / nee.
Geslacht wordt volgens mij nergens genoemd, anders was dat ook nog relevant.
Beloning: hoeveel is ermee verdient (zeggen ze maar weinig hoor)
Achtergrond: bijvoorbeeld financiële problemen, een verstandelijke beperking
En inderdaad werkwijze: wat heeft deze tussenpersoon precies gedaan (vervoer regelen, explosief regelen, de uitvoerder geronseld, etc)
En rol: hoe groot ziet de rechtbank de rol van de verdachte
Wat precies bewezen is: medeplegen of medeplichtigheid
"""

def label_with_llm(uitspraak, provider="anthropic"):
    if provider == "anthropic":
        return label_with_anthropic(prompt, uitspraak.inhoud)
    if provider == "ollama":
        return label_with_ollama(prompt, uitspraak.inhoud)
    raise ValueError(f"Unknown provider: {provider}")
