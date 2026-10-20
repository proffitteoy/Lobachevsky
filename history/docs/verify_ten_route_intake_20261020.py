"""Verify retained bytes or restore the selected original layouts without root ZIPs.

Run from any directory with Python 3.10+. Restoration is external, creates a new
directory, and never runs incoming code. Omitted PDF build assets are explicit.
"""
from pathlib import Path, PurePosixPath
import argparse
import hashlib
import json
import shutil


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--restore', type=Path, help='New directory outside this repository')
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[2]
    receipt = json.loads(Path(__file__).with_name('ten-route-intake-2026-10-20.json').read_text(encoding='utf8'))
    rows = receipt['members'] + receipt['pulled_pr']['files']
    checked = set()
    for row in rows:
        if 'project_path' not in row:
            continue
        rel = PurePosixPath(row['project_path'])
        assert not rel.is_absolute() and '..' not in rel.parts
        path = root.joinpath(*rel.parts).resolve(strict=True)
        assert path.is_relative_to(root), str(path)
        data = path.read_bytes()
        assert len(data) == row['size'], row['project_path']
        assert hashlib.sha256(data).hexdigest() == row['sha256'], row['project_path']
        checked.add(row['project_path'])
    for relative, expected in receipt.get('protected_files', {}).items():
        assert hashlib.sha256((root / relative).read_bytes()).hexdigest() == expected, relative
    for row in receipt.get('reading_files', []):
        path = root / row['project_path']
        assert path.stat().st_size == row['size'], row['project_path']
        assert hashlib.sha256(path.read_bytes()).hexdigest() == row['sha256'], row['project_path']
    restored = 0
    if args.restore:
        destination = args.restore.resolve()
        assert not destination.is_relative_to(root), 'Restoration must be outside the repository'
        assert not destination.exists(), 'Use a new output directory'
        destination.mkdir(parents=True)
        for row in rows:
            if 'project_path' not in row:
                continue
            if 'package' not in row:
                prefix = 'pulled-pr-4'
                member = PurePosixPath(row['project_path']).relative_to('research/routes/bezout-mellin-20261018')
            else:
                package = row['package']
                prefix = 'standalone' if package is None else ('git-9003d27' if package.startswith('git:') else Path(package).stem)
                member = PurePosixPath(row['member'])
            assert not member.is_absolute() and '..' not in member.parts
            target = destination.joinpath(prefix, *member.parts)
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(root / row['project_path'], target)
            assert hashlib.sha256(target.read_bytes()).hexdigest() == row['sha256']
            restored += 1
    print(json.dumps({'unique_project_files_verified': len(checked),
                      'source_records_verified': sum('project_path' in r for r in rows),
                      'omitted_build_or_render_records': sum('project_path' not in r for r in rows),
                      'reading_files_verified': len(receipt.get('reading_files', [])),
                      'original_layout_files_restored': restored,
                      'scope': 'Byte integrity and restoration only; no mathematical verdict or code execution.'}, ensure_ascii=False))


if __name__ == '__main__':
    main()
