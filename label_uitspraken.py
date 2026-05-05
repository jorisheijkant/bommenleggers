import os
import json
import dataclasses
import pandas as pd
from pypdf import PdfReader

from classes import Uitspraak
from functions.label_with_llm import label_with_llm

pdf_folder = "data/pdf_uitspraken"
output_file = "data/uitspraken.csv"

uitspraken = []
limit = 10
count = 0

os.makedirs("output", exist_ok=True)

for filename in os.listdir(pdf_folder):
    if not filename.endswith(".pdf"):
        continue
    if count >= limit:
        break

    filepath = os.path.join(pdf_folder, filename)
    reader = PdfReader(filepath)
    text_content = "\n".join(page.extract_text() or "" for page in reader.pages)

    uitspraak = Uitspraak(bestandsnaam=filename, inhoud=text_content)
    print(f"Bestand {uitspraak.bestandsnaam} ingelezen.")

    result = label_with_llm(uitspraak)
    labels = json.loads(result)
    for key, value in labels.items():
        if hasattr(uitspraak, key):
            setattr(uitspraak, key, value)

    uitspraken.append(uitspraak)
    count += 1
    print(f"[{count}/{limit}] Labeled {filename}")

df = pd.DataFrame([dataclasses.asdict(u) for u in uitspraken])
df.to_csv(output_file, index=False)
print(f"Exported {len(uitspraken)} uitspraken to {output_file}")
