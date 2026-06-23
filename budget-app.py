class Category:
    
    def __init__(self,name):
        self.name = name
        self.ledger = []

    def deposit(self, amount, description=''):
        self.ledger.append({"amount": amount, "description": description})
    
    def get_balance(self):
        total = 0
        for entry in self.ledger:
            total += entry["amount"]
        return total

    def withdraw(self, amount, description=''):
        if self.check_funds(amount):
            self.ledger.append({"amount": -amount, "description": description})
            return True
        return False

    def transfer(self, amount, destination):
        if self.check_funds(amount):
            self.withdraw(amount, f"Transfer to {destination.name}")
            destination.deposit(amount, f"Transfer from {self.name}")
            return True
        return False

    def check_funds(self, amount):
        if amount >  self.get_balance():
            return False
        return True

    def __str__(self):
        title = f"{'*'*13}{self.name}{'*'*13}\n"
        items = ""
        for entry in self.ledger:
            desc = entry['description'][:23].ljust(23)
            amt = f"{entry['amount']:.2f}".rjust(7)
            items += f"{desc}{amt}\n"
        total = f"Total: {self.get_balance():.2f}"
        return title + items + total

def create_spend_chart(categories):
    # Step 1: calculate spent (withdrawals only) per category
    spent = []
    for cat in categories:
        total_spent = sum(-entry['amount'] for entry in cat.ledger if entry['amount'] < 0)
        spent.append(total_spent)
    
    grand_total = sum(spent)
    
    # Step 2: round DOWN to nearest 10
    percentages = [int((s / grand_total) * 100) // 10 * 10 for s in spent]
    
    # Step 3: build the bar chart rows
    chart = "\nPercentage spent by category\n"
    for row in range(100, -1, -10):
        line = str(row).rjust(3) + "| "
        for pct in percentages:
            line += "o  " if pct >= row else "   "
        chart += line + "\n"
    
    # Step 4: horizontal line
    chart += "    " + "-" * (len(categories) * 3 + 1) + "\n"
    
    # Step 5: vertical category names
    max_len = max(len(cat.name) for cat in categories)
    for i in range(max_len):
        line = "     "
        for cat in categories:
            line += (cat.name[i] if i < len(cat.name) else " ") + "  "
        chart += line + "\n"    
    return chart.rstrip("\n")

#TEST
food = Category('Food')
food.deposit(1000, 'initial deposit')
food.withdraw(10.15, 'groceries')
food.withdraw(15.89, 'restaurant and more food for dessert')
clothing = Category('Clothing')
food.transfer(50, clothing)
print(food)

print(create_spend_chart([food, clothing]))