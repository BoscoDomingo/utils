"""Render this repository's selected rules from their canonical Markdown."""

import argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RULES = (
    'context-healthcheck', 'creating_new_branches', 'documenting',
    'preserve_historical_documents', 'respecting_decisions', 'writing_comments',
)


def projections():
    for name in RULES:
        source = (ROOT / 'ai_llm/rules' / f'{name}.md').read_text()
        _, metadata, body = source.split('---\n', 2)
        if 'alwaysApply: true' not in metadata.splitlines():
            raise ValueError(f'{name}: cannot apply conditional rules unconditionally')
        yield ROOT / '.cursor/rules' / f'{name}.mdc', source
        claude = 'context-health-check' if name == 'context-healthcheck' else name
        yield ROOT / '.claude/rules' / f'{claude}.md', body.lstrip()
        if name == 'context-healthcheck':
            yield ROOT / '.opencode/rules' / f'{name}.md', body.lstrip()


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    check = parser.parse_args().check
    stale = False
    for path, text in projections():
        if path.exists() and path.read_text() == text:
            continue
        if check:
            print(f'Out of date: {path.relative_to(ROOT)}')
            stale = True
        else:
            path.write_text(text)
    raise SystemExit(int(stale))
