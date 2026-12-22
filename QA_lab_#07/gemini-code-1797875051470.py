from datetime import date, timedelta
import pytest
from promo_module import apply_promo_code, PromoCodeError

START = date(2026, 12, 1)
END = date(2026, 12, 31)

@pytest.mark.parametrize("discount,expected", [(10, 900.0), (50, 500.0)])
def test_discount_boundaries_valid(discount, expected):
    used = set()
    total = apply_promo_code(1000.0, discount, START, END, date(2026, 12, 15), used, "u1", False)
    assert total == expected

@pytest.mark.parametrize("discount", [9, 51])
def test_discount_boundaries_invalid(discount):
    with pytest.raises(PromoCodeError):
        apply_promo_code(1000.0, discount, START, END, date(2026, 12, 15), set(), "u1", False)

def test_date_boundaries():
    assert apply_promo_code(100.0, 20, START, END, START, set(), "u1", False) == 80.0
    assert apply_promo_code(100.0, 20, START, END, END, set(), "u2", False) == 80.0
    with pytest.raises(PromoCodeError):
        apply_promo_code(100.0, 20, START, END, START - timedelta(days=1), set(), "u3", False)
    with pytest.raises(PromoCodeError):
        apply_promo_code(100.0, 20, START, END, END + timedelta(days=1), set(), "u4", False)

def test_single_use_per_account():
    used = set()
    apply_promo_code(100.0, 20, START, END, date(2026, 12, 10), used, "u1", False)
    with pytest.raises(PromoCodeError):
        apply_promo_code(100.0, 20, START, END, date(2026, 12, 11), used, "u1", False)
    assert apply_promo_code(100.0, 20, START, END, date(2026, 12, 11), used, "u2", False) == 80.0

def test_no_stacking_with_sale_items():
    with pytest.raises(PromoCodeError):
        apply_promo_code(100.0, 20, START, END, date(2026, 12, 10), set(), "u1", True)