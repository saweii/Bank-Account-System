from account import Account
from datetime import datetime


class Credit(Account):
    def __init__(self, account_id: int, account_name: str, balance: float = 0.0, debt: float = 0.0):
        super().__init__(account_id, account_name, balance, debt)

    def get_credit(self, amount: float):
        if amount <= 0:
            return False
        else:
            self._balance += amount
            self.debt += amount
            self.history.append({
                'datetime': datetime.now(),
                'type': 'credit',
                'amount': amount,
                'description': f'Взят кредит в {amount} руб.'
            })
            return True

    def repay_loan(self, amount: float):
        if amount <= 0:
            return False
        elif amount > self._balance:
            return False
        elif self.debt < amount:
            paid = self.debt
            self._balance -= self.debt
            self.debt = 0
            self.history.append({
                'datetime': datetime.now(),
                'type': 'repay',
                'amount': paid,
                'description': f'Полностью погашен кредит в размере {paid} руб.'
            })
            return True
        else:
            self._balance -= amount
            self.debt -= amount
            self.history.append({
                'datetime': datetime.now(),
                'type': 'repay',
                'amount': amount,
                'description': f'Погашена часть кредита в размере {amount} руб. Остаток долга: {self.debt}'
            })
            return True
