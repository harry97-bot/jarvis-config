import copy
import importlib.util
from pathlib import Path
import unittest

path = Path(__file__).resolve().parents[1] / 'agents/skills/money/scripts/snapshot.py'
spec = importlib.util.spec_from_file_location('snapshot', path)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


def fixture():
    return {'currency': 'KRW', 'start_date': '2026-09-01', 'end_date': '2026-09-30',
            'opening_cash': {'personal': '100', 'business': '200'},
            'assets': [{'id': 'cash', 'entity': 'personal', 'currency': 'KRW', 'amount': '200', 'as_of': '2026-09-30'}],
            'liabilities': [{'id': 'loan', 'entity': 'personal', 'currency': 'KRW', 'amount': '50', 'as_of': '2026-09-30'}],
            'transactions': []}


def transaction(identifier, value, kind='expense', entity='personal', **extra):
    return dict(id=identifier, amount=value, kind=kind, entity=entity,
                date='2026-09-02', currency='KRW', **extra)


class SnapshotTests(unittest.TestCase):
    def test_net_worth_and_exact_decimal_cash(self):
        data = fixture()
        data['transactions'] = [transaction('a', '0.1', 'income'), transaction('b', '0.2', 'income')]
        result = module.snapshot(data)
        self.assertEqual(result['net_worth'], '150')
        self.assertEqual(result['closing_cash'], '300.3')

    def test_transfer_not_income_and_preserves_entities(self):
        data = fixture()
        data['transactions'] = [transaction('a', '-40', 'transfer', transfer_id='t'),
                                transaction('b', '40', 'transfer', 'business', transfer_id='t')]
        result = module.snapshot(data)
        self.assertEqual(result['external_inflows'], '0')
        self.assertEqual(result['closing_by_entity'], {'personal': '60', 'business': '240'})

    def test_shortfall_precedes_later_recovery(self):
        data = fixture()
        data['transactions'] = [transaction('a', '-400'), transaction('b', '500', 'borrow')]
        data['transactions'][1]['date'] = '2026-09-03'
        result = module.snapshot(data)
        self.assertEqual(result['minimum_daily_cash'], '-100')
        self.assertEqual(result['first_shortfall_date'], '2026-09-02')
        self.assertEqual(result['closing_cash'], '400')

    def test_invalid_data_rejected(self):
        base = fixture()
        cases = []
        for change in ({'currency': 'USD'}, {'amount': 'NaN'}, {'amount': True},
                       {'date': '2026-10-01'}, {'kind': 'missing'}, {'amount': '10'}):
            data = copy.deepcopy(base)
            row = transaction('a', '-10')
            row.update(change)
            data['transactions'] = [row]
            cases.append(data)
        duplicate = copy.deepcopy(base)
        duplicate['transactions'] = [transaction('a', '-10'), transaction('a', '-10')]
        cases.append(duplicate)
        unpaired = copy.deepcopy(base)
        unpaired['transactions'] = [transaction('a', '-10', 'transfer', transfer_id='t')]
        cases.append(unpaired)
        stale = copy.deepcopy(base)
        stale['assets'][0]['as_of'] = '2026-08-31'
        cases.append(stale)
        for data in cases:
            with self.subTest(data=data), self.assertRaises(ValueError):
                module.snapshot(data)


if __name__ == '__main__':
    unittest.main()
