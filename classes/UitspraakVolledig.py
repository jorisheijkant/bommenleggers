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
    andere_maatregel: Optional[str] = None
    aanslag_uitgevoerd: Optional[bool] = None
    meerdere_tussenpersonen: Optional[str] = None
    is_dwang: Optional[bool] = None
    meerdere_delicten: Optional[bool] = None
    geslacht: Optional[str] = None
    beloning: Optional[str] = None
    achtergrond: Optional[str] = None
    werkwijze_verdachte: Optional[str] = None
    rol_verdachte: Optional[str] = None
    medeplegen_of_medeplichtig: Optional[str] = None

