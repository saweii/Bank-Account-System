from datetime import datetime
from collections import deque


class Account:
    def __init__(self, account_id: int, account_name: str, balance: float = 0.0, debt: float = 0.0):
        self.account_id = account_id
        self.account_name = account_name
        self._balance = balance
        self.debt = debt
        self.when_created = f"{datetime.now():%Y-%m-%d}"
        self.history = deque()

    def deposit(self, amount: float):
        if amount <= 0:
            return False
        else:
            self._balance += amount
            self.history.append({
                'datetime': datetime.now(),
                'type': 'deposit',
                'amount': amount,
                'description': f'Поступил платёж в размере {amount} руб.'
            })
            return True

    def withdraw(self, amount: float):
        if amount <= 0:
            return False
        elif amount > self._balance:
            return False
        else:
            self._balance -= amount
            self.history.append({
                'datetime': datetime.now(),
                'type': 'withdraw',
                'amount': amount,
                'description': f'Снято {amount} руб.'
            })
            return True

    def get_balance(self):
        return self._balance

    def get_filtered_history(self, filter_type=None, filter_date=None):
        """
        Фильтрация истории операций
        filter_type: 'deposit', 'withdraw', 'credit', 'repay'
        filter_date: строка в формате 'YYYY-MM-DD' или объект date
        """
        filtered = list(self.history)

        # Фильтрация по типу
        if filter_type:
            filtered = [item for item in filtered if item['type'] == filter_type]

        # Фильтрация по дате
        if filter_date:
            if isinstance(filter_date, str):
                filter_date = datetime.strptime(filter_date, '%Y-%m-%d').date()
            filtered = [item for item in filtered if item['datetime'].date() == filter_date]

        return filtered

    def print_history(self, filter_type=None, filter_date=None):
        filtered = self.get_filtered_history(filter_type, filter_date)

        if not filtered:
            print("Нет операций, соответствующих критериям фильтрации.")
            return

        print(f"\nИстория операций для счёта {self.account_id} ({self.account_name}):")
        print("-" * 70)
        for item in filtered:
            date_str = item['datetime'].strftime('%Y-%m-%d %H:%M:%S')
            type_rus = {
                'deposit': 'Пополнение',
                'withdraw': 'Снятие',
                'credit': 'Выдача кредита',
                'repay': 'Погашение кредита'
            }.get(item['type'], item['type'])
            print(f"[{date_str}] {type_rus}: {item['description']}")
        print("-" * 70)
