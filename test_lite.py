import pytest
from bom_lite import estimate,D
def test_cost(): assert estimate([dict(qty=9,unit_cost=2,loss_pct=10)])==D(20)
def test_bad():
 with pytest.raises(ValueError):estimate([dict(qty=1,unit_cost=1,loss_pct=100)])
