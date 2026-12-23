from models import Transaction
def test_transaction():
    t=Transaction(amount=500, type="Expense")
    assert t.amount==500
    assert t.type=="Expense"
def test_negative():
    assert -100 < 0
def test_empty():
    assert len([])==0
