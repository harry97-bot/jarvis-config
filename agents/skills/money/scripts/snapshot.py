"""Aggregate normalized, single-currency financial data without account access."""
import argparse
import json
from datetime import date
from decimal import Decimal, InvalidOperation
from pathlib import Path


def amount(value):
    if isinstance(value, bool):
        raise ValueError('Boolean is not an amount')
    try:
        result = Decimal(str(value))
    except InvalidOperation as exc:
        raise ValueError('Invalid amount') from exc
    if not result.is_finite():
        raise ValueError('Amount must be finite')
    return result


def snapshot(data):
    currency = data['currency']
    if not isinstance(currency, str) or not currency.strip():
        raise ValueError('Currency is required')
    start, end = date.fromisoformat(data['start_date']), date.fromisoformat(data['end_date'])
    if start > end:
        raise ValueError('Reversed period')
    cash = {key: amount(value) for key, value in data['opening_cash'].items()}
    if not cash:
        raise ValueError('At least one entity is required')
    opening = sum(cash.values(), Decimal(0))
    asset_total = debt_total = Decimal(0)
    for field in ('assets', 'liabilities'):
        seen = set()
        total = Decimal(0)
        for row in data[field]:
            if not row['id'] or row['id'] in seen:
                raise ValueError('Missing or duplicate balance ID')
            seen.add(row['id'])
            if row['currency'] != currency or row['entity'] not in cash:
                raise ValueError('Currency or entity mismatch')
            if date.fromisoformat(row['as_of']) != end:
                raise ValueError('Balance valuation date must match period end')
            value = amount(row['amount'])
            if value < 0:
                raise ValueError('Balance amounts must be nonnegative')
            total += value
        if field == 'assets':
            asset_total = total
        else:
            debt_total = total
    seen, transfers, rows = set(), {}, []
    kinds = {'income', 'expense', 'borrow', 'principal', 'investment', 'transfer', 'refund', 'capital'}
    for row in data['transactions']:
        if not row['id'] or row['id'] in seen:
            raise ValueError('Missing or duplicate transaction ID')
        seen.add(row['id'])
        when = date.fromisoformat(row['date'])
        if not start <= when <= end:
            raise ValueError('Transaction outside period')
        if row['currency'] != currency or row['entity'] not in cash:
            raise ValueError('Currency or entity mismatch')
        if row['kind'] not in kinds:
            raise ValueError('Unknown transaction kind')
        value = amount(row['amount'])
        if row['kind'] in {'income', 'borrow', 'refund'} and value < 0:
            raise ValueError('Inflow kind requires nonnegative amount')
        if row['kind'] in {'expense', 'principal'} and value > 0:
            raise ValueError('Outflow kind requires nonpositive amount')
        rows.append((when, row, value))
        if row['kind'] == 'transfer':
            if not row.get('transfer_id'):
                raise ValueError('Transfer ID required')
            transfers.setdefault(row['transfer_id'], []).append((when, value))
    for pair in transfers.values():
        if len(pair) != 2 or pair[0][0] != pair[1][0] or sum((x[1] for x in pair), Decimal(0)) != 0:
            raise ValueError('Internal transfer must have two balanced same-day legs')
    incoming = outgoing = Decimal(0)
    days = {}
    for when, row, value in rows:
        days.setdefault(when, []).append((row, value))
        if row['kind'] != 'transfer':
            incoming += max(value, Decimal(0))
            outgoing += max(-value, Decimal(0))
    minimum = opening
    first_shortfall = start.isoformat() if opening < 0 else None
    daily = []
    for when, entries in sorted(days.items()):
        for row, value in entries:
            cash[row['entity']] += value
        closing = sum(cash.values(), Decimal(0))
        minimum = min(minimum, closing)
        if closing < 0 and first_shortfall is None:
            first_shortfall = when.isoformat()
        daily.append({'date': when.isoformat(), 'closing_cash': str(closing),
                      'by_entity': {key: str(value) for key, value in cash.items()}})
    closing = sum(cash.values(), Decimal(0))
    if closing != opening + incoming - outgoing:
        raise ValueError('Cash reconciliation failed')
    return {'currency': currency, 'start_date': start.isoformat(), 'end_date': end.isoformat(),
            'assets': str(asset_total), 'liabilities': str(debt_total),
            'net_worth': str(asset_total - debt_total), 'opening_cash': str(opening),
            'external_inflows': str(incoming), 'external_outflows': str(outgoing),
            'closing_cash': str(closing), 'minimum_daily_cash': str(minimum),
            'first_shortfall_date': first_shortfall,
            'closing_by_entity': {key: str(value) for key, value in cash.items()}, 'daily': daily}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', type=Path)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    try:
        result = snapshot(json.loads(args.input.read_text(encoding='utf-8-sig'), parse_float=Decimal))
    except (ValueError, KeyError, TypeError, AttributeError) as exc:
        parser.error(str(exc))
    output = json.dumps(result, ensure_ascii=False, indent=2) + '\n'
    if args.output:
        args.output.write_text(output, encoding='utf-8')
    else:
        print(output, end='')


if __name__ == '__main__':
    main()
