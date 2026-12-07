from billing.rates import get_rate


def compute_tax(amount, region):
    """Tax for an invoice line. Rate comes from the region table (see ADR-003)."""
    rate = get_rate(region)
    return amount * rate


def invoice_total(lines, region):
    return sum(l["amount"] + compute_tax(l["amount"], region) for l in lines)
