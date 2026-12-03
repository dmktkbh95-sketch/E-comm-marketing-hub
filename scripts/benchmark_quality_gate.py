"""Read-only preflight for CSK Decision OS canonical snapshot; no network or writes."""
import argparse
import json
import math
from pathlib import Path


def valid_number(value):
    return type(value) in (int, float) and math.isfinite(value)


def assess(snapshot):
    issues = []
    def flag(level, code, metric):
        issues.append(dict(severity=level, code=code, metric=metric))
    metrics = snapshot.get('metrics') if isinstance(snapshot, dict) else None
    if not isinstance(metrics, dict):
        flag('BLOCKER', 'MISSING_METRICS', 'snapshot')
        metrics = {}
    usable = {}
    for name in ('sessions', 'users', 'orders', 'revenue', 'cvr', 'aov'):
        value = metrics.get(name)
        if not valid_number(value):
            flag('BLOCKER', 'MISSING_OR_INVALID', name)
        elif name in ('sessions', 'users', 'orders') and (value < 0 or value % 1):
            flag('BLOCKER', 'INVALID_COUNT', name)
        elif name in ('cvr', 'aov') and value < 0:
            flag('BLOCKER', 'NEGATIVE_RATIO', name)
        else:
            usable[name] = value
    if usable.get('revenue', 0) < 0:
        flag('WARNING', 'VERIFY_REFUNDS', 'revenue')
    # No assumption that order count equals converting sessions; compare only after confirming definitions.
    if usable.get('sessions') == 0:
        flag('BLOCKER', 'ZERO_DENOMINATOR', 'cvr')
    if usable.get('orders') == 0:
        flag('BLOCKER', 'ZERO_DENOMINATOR', 'aov')
    if usable.get('sessions') == 0 and usable.get('orders', 0) > 0:
        flag('WARNING', 'VERIFY_SCOPE_OR_TRACKING', 'orders')
    if usable.get('orders', 0) > 0 and 'revenue' in usable and 'aov' in usable:
        expected = usable['revenue'] / usable['orders']
        if not math.isclose(usable['aov'], expected, abs_tol=1, rel_tol=0.001):
            flag('WARNING', 'VERIFY_AOV_DEFINITION', 'aov')
    if 'cvr' in usable and usable['cvr'] > 1:
        flag('WARNING', 'VERIFY_RATE_UNIT_OR_COUNTING', 'cvr')
    if not isinstance(snapshot, dict) or not snapshot.get('observed_at'):
        flag('WARNING', 'OBSERVATION_TIME_UNVERIFIED', 'snapshot')
    blocked = sorted({i['metric'] for i in issues if i['severity'] == 'BLOCKER'})
    return {'status': 'BLOCKER' if blocked else 'WARNING' if issues else 'PASS',
            'issues': issues, 'blocked_metrics': blocked,
            'report_delivery': 'CONTINUE_WITH_CAVEATS',
            'action_approval': 'HUMAN_REVIEW_REQUIRED' if issues else 'READY_FOR_HUMAN_REVIEW'}


def self_test():
    base = {'observed_at': '2026-01-01T00:00:00+09:00', 'metrics': {
        'sessions': 100, 'users': 80, 'orders': 5, 'revenue': 50000, 'cvr': .05, 'aov': 10000}}
    assert assess(base)['status'] == 'PASS'
    for patch, code in [({'sessions': 0}, 'ZERO_DENOMINATOR'),
                        ({'orders': 0}, 'ZERO_DENOMINATOR'),
                        ({'sessions': None}, 'MISSING_OR_INVALID'),
                        ({'users': True}, 'MISSING_OR_INVALID'),
                        ({'orders': -1}, 'INVALID_COUNT'),
                        ({'aov': 999}, 'VERIFY_AOV_DEFINITION'),
                        ({'cvr': 5}, 'VERIFY_RATE_UNIT_OR_COUNTING')]:
        result = assess({**base, 'metrics': {**base['metrics'], **patch}})
        assert code in {i['code'] for i in result['issues']}, (patch, result)
        assert result['report_delivery'] == 'CONTINUE_WITH_CAVEATS'
    assert assess({})['status'] == 'BLOCKER'
    print('PASS: 9 synthetic scenarios')


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--snapshot', default='reports/canonical/snapshot.json')
    p.add_argument('--self-test', action='store_true')
    args = p.parse_args()
    if args.self_test:
        self_test()
    else:
        try:
            snapshot = json.loads(Path(args.snapshot).read_text(encoding='utf-8'))
        except (OSError, ValueError):
            snapshot = None
        print(json.dumps(assess(snapshot), ensure_ascii=False, indent=2))
