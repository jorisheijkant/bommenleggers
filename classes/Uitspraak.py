from dataclasses import dataclass, field
from typing import Optional

@dataclass
class Uitspraak:
    bestandsnaam: str
    inhoud: str
    leeftijd_verdachte: Optional[int] = None
    relatie_tot_opdrachtgever: Optional[str] = None
    relatie_tot_uitvoerder: Optional[str] = None
    aantal_aanslagen: Optional[str] = None
    type_doelwit: Optional[str] = None

