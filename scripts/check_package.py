"""Dependency-free checks for this package's deliberately simple YAML subset."""
from pathlib import Path
import re

root = Path(__file__).resolve().parents[1]
text = (root/'SKILL.md').read_text(encoding='utf-8')
front = re.fullmatch(r'---\n(.*?)\n---\n(.*)', text, re.S)
assert front, 'Missing frontmatter'
lines = front[1].splitlines()
assert lines[0] == 'name: zero-credit-video-production'
assert lines[1].startswith('description: ') and len(lines[1]) < 1024
assert lines[2:] == ['metadata:', '  author: NowaT5', '  version: "1.0.0"']
assert '[TODO:' not in text
for target in re.findall(r'\]\(([^)]+)\)', text):
    assert (root/target).is_file(), f'Missing linked reference: {target}'
for target in ['README.md', 'LICENSE', 'scripts/production.py', 'scripts/smoke.py',
               'tests/test_pipeline.py', 'assets/project-template/storyboard.json',
               'assets/project-template/manifest.json']:
    assert (root/target).is_file(), f'Missing package file: {target}'
print('Package structure, fixed-subset frontmatter and linked references: PASS')
