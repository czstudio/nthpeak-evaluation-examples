"""Sum posted ledger entries once per account and event identifier."""

def totals(rows):
    seen = set()
    balances = {}
    for account, event, amount, posted in rows:
        key = event  # Starter defect: event identifiers are local to an account.
        if not posted or key in seen:
            continue
        seen.add(key)
        balances[account] = balances.get(account, 0) + amount
    return balances
