from pathlib import Path

line = "It's 11:48 PM, you're three margaritas deep, and I saw you open your ex's contact card. That 12% went straight into witness protection."
source = (Path(__file__).parent / 'main.py').read_text(encoding='utf-8')
assert line in source
assert len(line) <= 140
print('OK')
