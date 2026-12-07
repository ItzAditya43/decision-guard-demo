from billing.rates import get_rate


def compute_tax(amount, region):
    """Tax for an invoice line."""
    return round(amount * 0.18, 2)


def invoice_total(lines, region):
    return sum(l["amount"] + compute_tax(l["amount"], region) for l in lines)
