import pytest
from bank_account.bank_account import BankAccount


@pytest.fixture
def start_account():
    return BankAccount(100)

@pytest.fixture
def target_account():
    return BankAccount(50)
@pytest.fixture
def not_target_account():
    return "not target account"


def test_deposit(start_account):
    start_account.deposit(50)
    assert start_account.balance == 150

def test_deposit_negative(start_account):
    with pytest.raises(ValueError):
        start_account.deposit(-50)

def test_withdraw(start_account):
    start_account.withdraw(20)
    assert start_account.balance == 80

def test_withdraw_negative(start_account):
    with pytest.raises(ValueError):
        start_account.withdraw(-20)

def test_withdraw_insufficient(start_account):
    with pytest.raises(ValueError):
        start_account.withdraw(150)

def test_transfer_to(start_account):
    start_account.transfer_to(start_account, 20)

def test_transfer_to_not_isintance(target_account):
    with pytest.raises(ValueError):
        not_target_account.transfer(-20)
    