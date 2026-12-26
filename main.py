from pathlib import Path

line = "It's 11:48 PM, you're three margaritas deep, and I saw you open your ex's contact card. That 12% went straight into witness protection."
limit = 140
assert len(line) <= limit
output = Path('/output')
output.mkdir(parents=True, exist_ok=True)
(output / 'entry.txt').write_text(line + '\n', encoding='utf-8')
