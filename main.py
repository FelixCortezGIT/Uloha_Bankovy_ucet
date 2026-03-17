import time
import threading
import random

class BankAccount:
    def __init__(self, balance):
        self.balance = balance
        self.lock = threading.Lock()

    def withdraw(self, amount):
        with self.lock:
            if self.balance >= amount:
                new_balance = self.balance - amount
                time.sleep(0.0001)
                self.balance = new_balance

def client(account, client_id):
    amount = random.randint(1, 400)
    account.withdraw(amount)
    print(f"klient {client_id} vybral £{amount} / zostatok £{account.balance}")

account = BankAccount(5000)
threads = []

for i in range(1, 11):
    t = threading.Thread(target=client, args=(account, i))
    threads.append(t)
for t in threads:
    t.start()
for t in threads:
    t.join()
