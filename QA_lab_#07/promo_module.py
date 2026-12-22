from datetime import date

class PromoCodeError(ValueError):
    pass

def apply_promo_code(
    order_total: float,
    discount_percent: int,
    start_date: date,
    end_date: date,
    current_date: date,
    used_accounts: set[str],
    account_id: str,
    has_sale_items: bool,
) -> float:
    if not (10 <= discount_percent <= 50):
        raise PromoCodeError("Знижка має бути в межах від 10% до 50%")
    if current_date < start_date:
        raise PromoCodeError("Термін дії промокоду ще не розпочався")
    if current_date > end_date:
        raise PromoCodeError("Термін дії промокоду минув")
    if account_id in used_accounts:
        raise PromoCodeError("Промокод уже було використано цим акаунтом")
    if has_sale_items:
        raise PromoCodeError("Промокод не сумується з акційними товарами")

    used_accounts.add(account_id)
    return round(order_total * (1 - discount_percent / 100), 2)
