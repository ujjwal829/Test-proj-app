"""
Accounting Software - Python
A comprehensive accounting system for managing income, expenses, invoices, and financial reports.
"""

import json
import os
from datetime import datetime
from pathlib import Path


class Transaction:
    """Represents a single transaction (income or expense)"""
    
    def __init__(self, transaction_id, date, category, description, amount, transaction_type):
        self.transaction_id = transaction_id
        self.date = date
        self.category = category
        self.description = description
        self.amount = amount
        self.transaction_type = transaction_type  # 'income' or 'expense'
    
    def to_dict(self):
        return {
            'id': self.transaction_id,
            'date': self.date,
            'category': self.category,
            'description': self.description,
            'amount': self.amount,
            'type': self.transaction_type
        }


class Invoice:
    """Represents an invoice"""
    
    def __init__(self, invoice_id, client_name, date, amount, items, status='pending'):
        self.invoice_id = invoice_id
        self.client_name = client_name
        self.date = date
        self.amount = amount
        self.items = items
        self.status = status  # 'pending', 'paid', 'overdue'
    
    def to_dict(self):
        return {
            'id': self.invoice_id,
            'client': self.client_name,
            'date': self.date,
            'amount': self.amount,
            'items': self.items,
            'status': self.status
        }


class Account:
    """Main account class for managing transactions and finances"""
    
    def __init__(self, account_name, initial_balance=0):
        self.account_name = account_name
        self.balance = initial_balance
        self.transactions = []
        self.invoices = []
        self.transaction_counter = 0
        self.invoice_counter = 0
    
    def add_income(self, date, category, description, amount):
        """Add income transaction"""
        self.transaction_counter += 1
        transaction = Transaction(
            self.transaction_counter,
            date,
            category,
            description,
            amount,
            'income'
        )
        self.transactions.append(transaction)
        self.balance += amount
        print(f"✓ Income added: {description} - ${amount:.2f}")
        return transaction
    
    def add_expense(self, date, category, description, amount):
        """Add expense transaction"""
        self.transaction_counter += 1
        transaction = Transaction(
            self.transaction_counter,
            date,
            category,
            description,
            amount,
            'expense'
        )
        self.transactions.append(transaction)
        self.balance -= amount
        print(f"✓ Expense added: {description} - ${amount:.2f}")
        return transaction
    
    def create_invoice(self, client_name, date, items):
        """Create a new invoice"""
        self.invoice_counter += 1
        total_amount = sum(item['price'] * item['quantity'] for item in items)
        invoice = Invoice(
            self.invoice_counter,
            client_name,
            date,
            total_amount,
            items
        )
        self.invoices.append(invoice)
        print(f"✓ Invoice #{self.invoice_counter} created for {client_name} - ${total_amount:.2f}")
        return invoice
    
    def mark_invoice_paid(self, invoice_id):
        """Mark an invoice as paid"""
        for invoice in self.invoices:
            if invoice.invoice_id == invoice_id:
                invoice.status = 'paid'
                self.balance += invoice.amount
                print(f"✓ Invoice #{invoice_id} marked as paid")
                return True
        print(f"✗ Invoice #{invoice_id} not found")
        return False
    
    def get_balance(self):
        """Get current balance"""
        return self.balance
    
    def get_transactions_by_category(self, category):
        """Get transactions filtered by category"""
        return [t for t in self.transactions if t.category == category]
    
    def get_transactions_by_type(self, transaction_type):
        """Get transactions filtered by type (income or expense)"""
        return [t for t in self.transactions if t.transaction_type == transaction_type]
    
    def get_total_income(self):
        """Calculate total income"""
        return sum(t.amount for t in self.transactions if t.transaction_type == 'income')
    
    def get_total_expenses(self):
        """Calculate total expenses"""
        return sum(t.amount for t in self.transactions if t.transaction_type == 'expense')
    
    def get_profit_loss(self):
        """Calculate profit/loss"""
        return self.get_total_income() - self.get_total_expenses()
    
    def generate_balance_sheet(self):
        """Generate a balance sheet report"""
        report = f"""
╔════════════════════════════════════════╗
║        BALANCE SHEET REPORT            ║
║        {datetime.now().strftime('%Y-%m-%d')}                    ║
╚════════════════════════════════════════╝

Account: {self.account_name}

ASSETS:
├─ Current Balance: ${self.balance:.2f}

INCOME & EXPENSES:
├─ Total Income:    ${self.get_total_income():.2f}
├─ Total Expenses:  ${self.get_total_expenses():.2f}
├─ Net Profit/Loss: ${self.get_profit_loss():.2f}

INVOICES:
├─ Total Invoices:  {len(self.invoices)}
├─ Paid Invoices:   {len([i for i in self.invoices if i.status == 'paid'])}
├─ Pending:         {len([i for i in self.invoices if i.status == 'pending'])}
└─ Outstanding:     ${sum(i.amount for i in self.invoices if i.status == 'pending'):.2f}
"""
        return report
    
    def generate_income_statement(self):
        """Generate an income statement (P&L)"""
        report = f"""
╔════════════════════════════════════════╗
║      INCOME STATEMENT (P&L)            ║
║        {datetime.now().strftime('%Y-%m-%d')}                    ║
╚════════════════════════════════════════╝

Account: {self.account_name}

REVENUE:
  Total Income:                    ${self.get_total_income():.2f}

EXPENSES:
  Total Expenses:                  ${self.get_total_expenses():.2f}

NET INCOME:
  {'+' if self.get_profit_loss() >= 0 else '-'} ${abs(self.get_profit_loss()):.2f}
"""
        return report
    
    def display_transactions(self):
        """Display all transactions"""
        if not self.transactions:
            print("No transactions found.")
            return
        
        print(f"\n{'ID':<4} {'Date':<12} {'Type':<8} {'Category':<15} {'Description':<20} {'Amount':<10}")
        print("─" * 70)
        for t in self.transactions:
            print(f"{t.transaction_id:<4} {t.date:<12} {t.transaction_type:<8} {t.category:<15} {t.description:<20} ${t.amount:<9.2f}")
    
    def display_invoices(self):
        """Display all invoices"""
        if not self.invoices:
            print("No invoices found.")
            return
        
        print(f"\n{'ID':<4} {'Client':<15} {'Date':<12} {'Amount':<10} {'Status':<10}")
        print("─" * 55)
        for inv in self.invoices:
            print(f"{inv.invoice_id:<4} {inv.client_name:<15} {inv.date:<12} ${inv.amount:<9.2f} {inv.status:<10}")
    
    def save_to_file(self, filename='account_data.json'):
        """Save account data to JSON file"""
        data = {
            'account_name': self.account_name,
            'balance': self.balance,
            'transactions': [t.to_dict() for t in self.transactions],
            'invoices': [i.to_dict() for i in self.invoices]
        }
        with open(filename, 'w') as f:
            json.dump(data, f, indent=2)
        print(f"✓ Account data saved to {filename}")
    
    def load_from_file(self, filename='account_data.json'):
        """Load account data from JSON file"""
        if not os.path.exists(filename):
            print(f"✗ File {filename} not found")
            return False
        
        with open(filename, 'r') as f:
            data = json.load(f)
        
        self.account_name = data['account_name']
        self.balance = data['balance']
        
        for t in data['transactions']:
            transaction = Transaction(t['id'], t['date'], t['category'], t['description'], t['amount'], t['type'])
            self.transactions.append(transaction)
        
        for i in data['invoices']:
            invoice = Invoice(i['id'], i['client'], i['date'], i['amount'], i['items'], i['status'])
            self.invoices.append(invoice)
        
        print(f"✓ Account data loaded from {filename}")
        return True


def main_menu():
    """Display main menu"""
    print("""
╔════════════════════════════════════════╗
║    ACCOUNTING SOFTWARE - MAIN MENU     ║
╚════════════════════════════════════════╝

1. Add Income
2. Add Expense
3. Create Invoice
4. Mark Invoice as Paid
5. View All Transactions
6. View All Invoices
7. View Balance Sheet
8. View Income Statement (P&L)
9. View Account Balance
10. Save Account Data
11. Load Account Data
12. Exit

""")


def run_interactive():
    """Run interactive mode"""
    account = Account("My Business Account", 5000)
    
    while True:
        main_menu()
        choice = input("Select an option (1-12): ").strip()
        
        if choice == '1':
            date = input("Enter date (YYYY-MM-DD): ").strip()
            category = input("Enter category (e.g., Sales, Freelance): ").strip()
            description = input("Enter description: ").strip()
            amount = float(input("Enter amount: $"))
            account.add_income(date, category, description, amount)
        
        elif choice == '2':
            date = input("Enter date (YYYY-MM-DD): ").strip()
            category = input("Enter category (e.g., Rent, Utilities, Supplies): ").strip()
            description = input("Enter description: ").strip()
            amount = float(input("Enter amount: $"))
            account.add_expense(date, category, description, amount)
        
        elif choice == '3':
            client = input("Enter client name: ").strip()
            date = input("Enter invoice date (YYYY-MM-DD): ").strip()
            items = []
            while True:
                item_name = input("Enter item description (or 'done' to finish): ").strip()
                if item_name.lower() == 'done':
                    break
                item_price = float(input(f"Price for {item_name}: $"))
                item_qty = int(input(f"Quantity: "))
                items.append({'description': item_name, 'price': item_price, 'quantity': item_qty})
            account.create_invoice(client, date, items)
        
        elif choice == '4':
            inv_id = int(input("Enter invoice ID to mark as paid: "))
            account.mark_invoice_paid(inv_id)
        
        elif choice == '5':
            account.display_transactions()
        
        elif choice == '6':
            account.display_invoices()
        
        elif choice == '7':
            print(account.generate_balance_sheet())
        
        elif choice == '8':
            print(account.generate_income_statement())
        
        elif choice == '9':
            print(f"\n Current Balance: ${account.get_balance():.2f}\n")
        
        elif choice == '10':
            filename = input("Enter filename to save (default: account_data.json): ").strip()
            if not filename:
                filename = 'account_data.json'
            account.save_to_file(filename)
        
        elif choice == '11':
            filename = input("Enter filename to load (default: account_data.json): ").strip()
            if not filename:
                filename = 'account_data.json'
            account.load_from_file(filename)
        
        elif choice == '12':
            print("Thank you for using Accounting Software. Goodbye!")
            break
        
        else:
            print("Invalid option. Please try again.")
        
        input("\nPress Enter to continue...")


if __name__ == "__main__":
    run_interactive()
