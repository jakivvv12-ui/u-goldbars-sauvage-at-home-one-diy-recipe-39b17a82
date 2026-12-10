import os

TEXT = """Sauvage at Home — 30 ml EDP

Oils: bergamot Calabria 0.9 ml, lavender 0.6 ml, Sichuan pepper CO2 0.3 ml, star anise 0.2 ml, ambroxan 0.4 ml, vanilla absolute 0.3 ml. Add 27.3 ml perfumer's alcohol (190 proof) and shake.

Macerate 4 weeks in a dark glass bottle, shaking once a week. Chill-filter through coffee paper, then rest 48 hours before use. Spray on skin, never on clothes.

Safety: patch-test on your inner arm first. Bergamot is phototoxic — no sun for 12 hours after applying. Keep away from eyes and broken skin."""

os.makedirs(os.environ["MAKEFUN_OUTPUT_DIR"], exist_ok=True)
with open(os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT + "\n")
