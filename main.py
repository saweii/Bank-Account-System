import pickle
from account import Account
from CheckingAccount import CheckAccount
from CreditAccount import Credit
from bank import Bank
from datetime import datetime


def show_filter_menu():
    print("\n--- Фильтрация истории ---")
    print("1 - Показать все операции")
    print("2 - Фильтр по типу операции")
    print("3 - Фильтр по дате")
    print("4 - Фильтр по типу и дате")
    choice = input("Ваш выбор: ")
    return choice


def get_filter_type():
    print("\nТипы операций:")
    print("1 - Пополнения (deposit)")
    print("2 - Снятия (withdraw)")
    print("3 - Выдача кредита (credit)")
    print("4 - Погашение кредита (repay)")
    type_choice = input("Выберите тип: ")

    types = {
        '1': 'deposit',
        '2': 'withdraw',
        '3': 'credit',
        '4': 'repay'
    }
    return types.get(type_choice)


def get_filter_date():
    date_str = input("Введите дату в формате ГГГГ-ММ-ДД (например, 2026-05-07): ")
    try:
        datetime.strptime(date_str, '%Y-%m-%d')
        return date_str
    except ValueError:
        print("Неверный формат даты. Фильтр по дате не будет применён.")
        return None


def main():
    bank = Bank()
    while True:
        print('Меню банка.')
        print('\n1 - Создать банковский счёт')
        print('2 - Проверить состояние банковского счёт')
        print('3 - Получить историю транзакций')
        print('4 - Внести депозит')
        print('5 - Снять деньги')
        print('6 - Получить кредит')
        print('7 - Погасить кредит')
        print('8 - Перевести деньги на другой счёт')
        print('9 - Сохранить данные в файл')
        print('10 - Загрузить данные из файла')
        print('11 - Закончить работу')

        try:
            choice = int(input('Введите ваш выбор: '))
        except ValueError:
            print('Некоректный ввод. Введите число')
            continue

        if choice == 1:
            try:
                id_c = int(input('Введите ID аккаунта (числовое): '))
                if bank.find_account(id_c):
                    print('Счёт с таким ID уже сущетсвует.')
                    continue
                acc_name = input('Введите ваше имя: ')
                acc_type = input('Тип счёта (1 - обычный, 2 - кредитный): ')
                if acc_type == '1':
                    new_acc = Account(id_c, acc_name)
                elif acc_type == '2':
                    new_acc = Credit(id_c, acc_name)
                else:
                    new_acc = Account(id_c, acc_name)
                bank.add_account(new_acc)
                print(f'Счёт {id_c} успешно создан.')
            except ValueError:
                print('Некорректный ввод')

        elif choice == 2:
            try:
                acc_id = int(input('Введите ID счёта: '))
                acc = bank.find_account(acc_id)
                if acc:
                    print(
                        f'ID: {acc.account_id}, Имя: {acc.account_name}, Баланс: {acc.get_balance()}, Долг: {acc.debt}')
                else:
                    print('Счёт не найден.')
            except ValueError:
                print('Некорректный ввод')

        elif choice == 3:
            try:
                acc_id = int(input('Введите ID счёта: '))
                acc = bank.find_account(acc_id)
                if not acc:
                    print('Счёт не найден.')
                    continue

                filter_choice = show_filter_menu()
                filter_type = None
                filter_date = None

                if filter_choice == '1':
                    # Без фильтрации
                    pass
                elif filter_choice == '2':
                    filter_type = get_filter_type()
                    if not filter_type:
                        print("Неверный выбор типа.")
                        continue
                elif filter_choice == '3':
                    filter_date = get_filter_date()
                elif filter_choice == '4':
                    filter_type = get_filter_type()
                    filter_date = get_filter_date()
                else:
                    print("Неверный выбор.")
                    continue

                # Вывод отфильтрованной истории
                acc.print_history(filter_type, filter_date)

            except ValueError:
                print('Некорректный ввод')

        elif choice == 4:
            try:
                acc_id = int(input('Введите ID счёта: '))
                amount = float(input('Сумма для внесения: '))
                acc = bank.find_account(acc_id)
                if acc:
                    if acc.deposit(amount):
                        print(f'Внесено {amount} руб. Новый баланс: {acc.get_balance()}')
                    else:
                        print('Ошибка: сумма должна быть положительной.')
                else:
                    print('Счёт не найден.')
            except ValueError:
                print('Некорректный ввод')

        elif choice == 5:
            try:
                acc_id = int(input('Введите ID счёта: '))
                amount = float(input('Сумма для снятия: '))
                acc = bank.find_account(acc_id)
                if acc:
                    if acc.withdraw(amount):
                        print(f'Снято {amount} руб. Новый баланс: {acc.get_balance()}')
                    else:
                        print('Ошибка: недостаточно средств или неверная сумма.')
                else:
                    print('Счёт не найден.')
            except ValueError:
                print('Некорректный ввод')

        elif choice == 6:
            try:
                acc_id = int(input('Введите ID счёта: '))
                amount = float(input('Сумма кредита: '))
                acc = bank.find_account(acc_id)
                if acc and isinstance(acc, Credit):
                    if acc.get_credit(amount):
                        print(f'Кредит {amount} руб. выдан. Баланс: {acc.get_balance()}, Долг: {acc.debt}')
                    else:
                        print('Ошибка: сумма должна быть положительной.')
                elif acc:
                    print('Этот счёт не поддерживает кредиты.')
                else:
                    print('Счёт не найден.')
            except ValueError:
                print('Некорректный ввод')

        elif choice == 7:
            try:
                acc_id = int(input('Введите ID счёта: '))
                amount = float(input('Сумма для погашения: '))
                acc = bank.find_account(acc_id)
                if acc and isinstance(acc, Credit):
                    if acc.repay_loan(amount):
                        print(f'Погашено {amount} руб. Остаток долга: {acc.debt}, Баланс: {acc.get_balance()}')
                    else:
                        print('Ошибка: недостаточно средств или неверная сумма.')
                elif acc:
                    print('Этот счёт не поддерживает кредиты.')
                else:
                    print('Счёт не найден.')
            except ValueError:
                print('Некорректный ввод')

        elif choice == 8:
            try:
                from_id = int(input('С какого счёта перевести: '))
                to_id = int(input('На какой счёт перевести: '))
                amount = float(input('Сумма перевода: '))
                from_acc = bank.find_account(from_id)
                to_acc = bank.find_account(to_id)
                if from_acc and to_acc:
                    if from_acc.withdraw(amount):
                        to_acc.deposit(amount)
                        print(f'Переведено {amount} руб. со счёта {from_id} на счёт {to_id}')
                    else:
                        print('Ошибка: недостаточно средств на счёте отправителя.')
                else:
                    print('Один из счетов не найден.')
            except ValueError:
                print('Некорректный ввод')

        elif choice == 9:
            try:
                with open('bank_data.pkl', 'wb') as f:
                    pickle.dump(bank.accounts, f)
                print('Данные сохранены в bank_data.pkl')
            except Exception as e:
                print(f'Ошибка сохранения: {e}')

        elif choice == 10:
            try:
                with open('bank_data.pkl', 'rb') as f:
                    bank.accounts = pickle.load(f)
                print('Данные загружены из bank_data.pkl')
            except FileNotFoundError:
                print('Файл не найден.')
            except Exception as e:
                print(f'Ошибка загрузки: {e}')
        elif choice == 11:
            print('Спасибо за работу')
            break

        else:
            print('Неверный ввод')


if __name__ == '__main__':
    main()
