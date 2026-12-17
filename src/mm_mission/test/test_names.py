"""Every name in names.py must also be written in docs/PLAN.md or docs/NAMING.md."""
from pathlib import Path

from mm_mission import names

DOCS = Path(__file__).resolve().parents[3] / 'docs'


def test_every_name_is_in_the_docs():
    text = (DOCS / 'PLAN.md').read_text(encoding='utf-8') + (DOCS / 'NAMING.md').read_text(encoding='utf-8')
    values = []
    for key, value in vars(names).items():
        if key.isupper():
            values += value if isinstance(value, list) else [value]
    missing = [v for v in values if f'`{v}`' not in text]
    assert not missing, f'Add these names to the docs: {missing}'
