from account import Account


class Bank:
    def __init__(self):
        self.accounts = []

    def add_account(self, account: Account):
        self.accounts.append(account)

    def find_account(self, account_id: int):
        for acc in self.accounts:
            if acc.account_id == account_id:
                return acc
        return None
