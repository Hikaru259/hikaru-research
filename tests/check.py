"""Offline checks for the package's restricted two-field frontmatter and assets."""
import csv
import json
import re
from pathlib import Path

root = Path(__file__).resolve().parents[1]
p = root / 'skills' / 'hikaru-research'
text = (p / 'SKILL.md').read_text(encoding='utf8')
header = re.fullmatch(r'---\nname: ([a-z0-9-]+)\ndescription: ("[^\n]+")\n---\n(.+)', text, re.S)
assert header and header[1] == p.name
assert 10 < len(json.loads(header[2])) <= 1024
assert all(flag in text for flag in ('--quick', '--deep', '--rigorous'))
links = set(re.findall(r'\]\(([^)]+)\)', text))
assert links == {str(x.relative_to(p).as_posix()) for x in p.rglob('*') if x.is_file() and x.name != 'SKILL.md'}
assert len(links) == 8
for link in links:
    assert (p / link).read_text(encoding='utf8').strip()
for name, key, width in [('sources', 'source_id', 13), ('claims', 'claim_id', 9)]:
    with (p / 'assets' / (name + '.csv')).open(encoding='utf8', newline='') as f:
        columns = next(csv.reader(f))
        assert columns[0] == key and len(set(columns)) == len(columns) == width
for name, other in [('README.md', 'README.vi.md'), ('README.vi.md', 'README.md')]:
    hrefs = re.findall(r'\]\(([^)]+)\)', (root / name).read_text(encoding='utf8'))
    assert other in hrefs
    for href in hrefs:
        assert href.startswith('https://') or (root / href).exists()
print('PASS: metadata subset, 3 modes, 8 linked resources, CSV schemas, bilingual README links')
