"""Display archived stdout-derived summaries, not fresh results."""
from pathlib import Path
import csv
root=Path(__file__).resolve().parents[1]
print('EXPLORATORY DEVELOPMENT RESULTS — parsed saved outputs, not recomputed')
for p in sorted((root/'results/tables').glob('*.csv')):
    print('\n'+p.name)
    for row in csv.DictReader(p.open()):print(row)
