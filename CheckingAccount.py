from account import Account


class CheckAccount(Account):
    def __init__(self, account_id: int, account_name: str, balance: float = 0.0):
        super().__init__(account_id, account_name, balance)

    def get_information(self):
        print(f'ID: {self.account_id}. Имя: {self.account_name}. Баланс: {self._balance}')

    def get_transaction_history(self, filter_type=None, filter_date=None):
        self.print_history(filter_type, filter_date)