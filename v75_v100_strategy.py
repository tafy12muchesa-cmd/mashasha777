class TradingBot:
    def __init__(self, strategy_name, initial_balance):
        self.strategy_name = strategy_name
        self.balance = initial_balance
        self.positions = []

    def buy(self, amount):
        if amount > self.balance:
            raise ValueError("Not enough balance")
        self.positions.append(amount)
        self.balance -= amount
        print(f"Bought {amount} units")

    def sell(self, amount):
        if amount not in self.positions:
            raise ValueError("Amount not in positions")
        self.positions.remove(amount)
        self.balance += amount
        print(f"Sold {amount} units")

    def check_balance(self):
        return self.balance

    def execute_strategy(self):
        # Strategy execution logic goes here
        pass
