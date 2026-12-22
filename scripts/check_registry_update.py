"""Compare a proposed registry with a trusted snapshot, offline and read-only."""
import argparse
import json
from pathlib import Path

REGISTRY = Path(__file__).resolve().parents[1] / 'registry/capabilities.json'


def index(path):
    records = json.loads(path.read_text(encoding='utf-8'))['capabilities']
    result = {record['id']: record for record in records}
    if not result or len(records) != len(result):
        raise ValueError(f'Empty or duplicate IDs in {path}')
    return result


def risks(before, after):
    for key in sorted(before):
        if key not in after:
            yield f'{key}: removed'
        elif 'cpu_only_supported' in before[key] and 'cpu_only_supported' not in after[key]:
            yield f'{key}: CPU declaration lost'
    for key, row in after.items():
        stats = row.get('usage_stats')
        if not stats or not stats.get('tests_run'):
            continue
        for source, previous in before.items():
            if (source != key and stats == previous.get('usage_stats')
                    and stats != before.get(key, {}).get('usage_stats')
                    and row.get('security_status') == previous.get('security_status')
                    and row.get('hardware_requirements') == previous.get('hardware_requirements')):
                yield f'{key}: review possible copied evidence from {source}'


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('baseline', type=Path, help='Trusted prior capabilities.json')
    parser.add_argument('candidate', type=Path, nargs='?', default=REGISTRY)
    args = parser.parse_args()
    before, after = index(args.baseline), index(args.candidate)
    findings = list(risks(before, after))
    print(f'{len(before)} -> {len(after)} records, {len(findings)} review flags')
    for finding in findings:
        print(finding)
    raise SystemExit(int(bool(findings)))
