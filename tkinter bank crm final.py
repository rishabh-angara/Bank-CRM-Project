import tkinter as tk
from tkinter import messagebox
import json
import os

# ---------------------------- DATABASE ----------------------------
DB_FILE = "bank_data.json"

# If file doesnt exist, create default structure
if not os.path.exists(DB_FILE):
    data = {
        "users": {
            "admin": {"password": "1234", "role": "admin"},
            "user": {"password": "1234", "role": "user"}
        },
        "accounts": {},
        "transactions": []
    }
    json.dump(data, open(DB_FILE, "w"), indent=4)

# Load Data
def load_db():
    return json.load(open(DB_FILE, "r"))

def save_db(data):
    json.dump(data, open(DB_FILE, "w"), indent=4)


# ---------------------------- MAIN CLASS ----------------------------
class BankCRM:
    def __init__(self, root):
        self.root = root
        self.root.title("Bank CRM Login")
        self.root.geometry("400x350")

        self.login_screen()

    # ---------------------------- LOGIN SCREEN ----------------------------
    def login_screen(self):
        for widget in self.root.winfo_children():
            widget.destroy()

        tk.Label(self.root, text="Bank CRM Login", font=("Arial", 16, "bold")).pack(pady=20)

        tk.Label(self.root, text="Username").pack()
        self.username_entry = tk.Entry(self.root, width=25)
        self.username_entry.pack()

        tk.Label(self.root, text="Password").pack()
        self.password_entry = tk.Entry(self.root, width=25, show="*")
        self.password_entry.pack()

        tk.Button(self.root, text="Login", command=self.validate_login).pack(pady=10)

    def validate_login(self):
        uname = self.username_entry.get()
        pwd = self.password_entry.get()

        db = load_db()

        if uname in db["users"] and db["users"][uname]["password"] == pwd:
            role = db["users"][uname]["role"]
            if role == "admin":
                self.admin_dashboard()
            else:
                self.user_dashboard(uname)
        else:
            messagebox.showerror("Error", "Invalid username or password")

    # ---------------------------- ADMIN DASHBOARD ----------------------------
    def admin_dashboard(self):
        for widget in self.root.winfo_children():
            widget.destroy()

        tk.Label(self.root, text="Admin Dashboard", font=("Arial", 16, "bold")).pack(pady=10)

        tk.Button(self.root, text="View All Accounts", width=30, command=self.view_accounts).pack(pady=5)
        tk.Button(self.root, text="View All Transactions", width=30, command=self.view_transactions).pack(pady=5)

        tk.Button(self.root, text="Logout", width=30, command=self.login_screen).pack(pady=15)

    # ---------------------------- USER DASHBOARD ----------------------------
    def user_dashboard(self, username):
        self.current_user = username

        for widget in self.root.winfo_children():
            widget.destroy()

        tk.Label(self.root, text=f"Welcome, {username}", font=("Arial", 16, "bold")).pack(pady=10)

        tk.Button(self.root, text="Open Account", width=30, command=self.open_account_screen).pack(pady=5)
        tk.Button(self.root, text="Deposit", width=30, command=self.deposit_screen).pack(pady=5)
        tk.Button(self.root, text="Withdraw", width=30, command=self.withdraw_screen).pack(pady=5)
        tk.Button(self.root, text="Check Balance", width=30, command=self.check_balance).pack(pady=5)
        tk.Button(self.root, text="Transfer", width=30, command=self.transfer_screen).pack(pady=5)

        tk.Button(self.root, text="Logout", width=30, command=self.login_screen).pack(pady=15)

    # ---------------------------- ACCOUNT FUNCTIONS ----------------------------
    def open_account_screen(self):
        def create_account():
            acc_no = acc_entry.get()
            name = name_entry.get()

            db = load_db()

            if acc_no in db["accounts"]:
                messagebox.showerror("Error", "Account already exists")
                return

            db["accounts"][acc_no] = {
                "name": name,
                "balance": 0,
                "owner": self.current_user
            }

            save_db(db)
            messagebox.showinfo("Success", "Account Created Successfully")
            win.destroy()

        win = tk.Toplevel(self.root)
        win.geometry("300x250")
        win.title("Open Account")

        tk.Label(win, text="Account Number").pack()
        acc_entry = tk.Entry(win)
        acc_entry.pack()

        tk.Label(win, text="Name").pack()
        name_entry = tk.Entry(win)
        name_entry.pack()

        tk.Button(win, text="Create", command=create_account).pack(pady=10)

    def deposit_screen(self):
        def deposit_amount():
            acc_no = acc_entry.get()
            amt = int(amount_entry.get())

            db = load_db()

            if acc_no not in db["accounts"]:
                messagebox.showerror("Error", "Account not found")
                return

            db["accounts"][acc_no]["balance"] += amt

            db["transactions"].append(f"{amt} deposited into {acc_no}")

            save_db(db)
            messagebox.showinfo("Success", "Amount Deposited")
            win.destroy()

        win = tk.Toplevel(self.root)
        win.geometry("300x250")
        win.title("Deposit")

        tk.Label(win, text="Account No").pack()
        acc_entry = tk.Entry(win)
        acc_entry.pack()

        tk.Label(win, text="Amount").pack()
        amount_entry = tk.Entry(win)
        amount_entry.pack()

        tk.Button(win, text="Deposit", command=deposit_amount).pack(pady=10)

    def withdraw_screen(self):
        def withdraw_amount():
            acc_no = acc_entry.get()
            amt = int(amount_entry.get())

            db = load_db()

            if acc_no not in db["accounts"]:
                messagebox.showerror("Error", "Account not found")
                return

            if db["accounts"][acc_no]["balance"] < amt:
                messagebox.showerror("Error", "Insufficient Balance")
                return

            db["accounts"][acc_no]["balance"] -= amt
            db["transactions"].append(f"{amt} withdrawn from {acc_no}")

            save_db(db)
            messagebox.showinfo("Success", "Amount Withdrawn")
            win.destroy()

        win = tk.Toplevel(self.root)
        win.geometry("300x250")
        win.title("Withdraw")

        tk.Label(win, text="Account No").pack()
        acc_entry = tk.Entry(win)
        acc_entry.pack()

        tk.Label(win, text="Amount").pack()
        amount_entry = tk.Entry(win)
        amount_entry.pack()

        tk.Button(win, text="Withdraw", command=withdraw_amount).pack(pady=10)

    def check_balance(self):
        def show_bal():
            acc_no = acc_entry.get()
            db = load_db()

            if acc_no not in db["accounts"]:
                messagebox.showerror("Error", "Account not found")
                return

            bal = db["accounts"][acc_no]["balance"]
            messagebox.showinfo("Balance", f"Balance: ₹{bal}")

        win = tk.Toplevel(self.root)
        win.geometry("300x200")
        win.title("Check Balance")

        tk.Label(win, text="Account No").pack()
        acc_entry = tk.Entry(win)
        acc_entry.pack()

        tk.Button(win, text="Check", command=show_bal).pack(pady=10)

    def transfer_screen(self):
        def transfer_amount():
            from_acc = from_entry.get()
            to_acc = to_entry.get()
            amt = int(amount_entry.get())

            db = load_db()

            if from_acc not in db["accounts"] or to_acc not in db["accounts"]:
                messagebox.showerror("Error", "Invalid Account")
                return

            if db["accounts"][from_acc]["balance"] < amt:
                messagebox.showerror("Error", "Insufficient Balance")
                return

            db["accounts"][from_acc]["balance"] -= amt
            db["accounts"][to_acc]["balance"] += amt
            db["transactions"].append(f"{amt} transferred from {from_acc} to {to_acc}")

            save_db(db)
            messagebox.showinfo("Success", "Transfer Successful")
            win.destroy()

        win = tk.Toplevel(self.root)
        win.geometry("300x300")
        win.title("Transfer")

        tk.Label(win, text="From Account").pack()
        from_entry = tk.Entry(win)
        from_entry.pack()

        tk.Label(win, text="To Account").pack()
        to_entry = tk.Entry(win)
        to_entry.pack()

        tk.Label(win, text="Amount").pack()
        amount_entry = tk.Entry(win)
        amount_entry.pack()

        tk.Button(win, text="Transfer", command=transfer_amount).pack(pady=10)

    # ---------------------------- ADMIN VIEW FUNCTIONS ----------------------------
    def view_accounts(self):
        win = tk.Toplevel(self.root)
        win.geometry("400x300")
        win.title("All Accounts")

        db = load_db()

        text = tk.Text(win, width=50, height=15)
        text.pack()

        for acc, details in db["accounts"].items():
            text.insert(tk.END, f"{acc} → {details}\n")

    def view_transactions(self):
        win = tk.Toplevel(self.root)
        win.geometry("400x300")
        win.title("All Transactions")

        db = load_db()

        text = tk.Text(win, width=50, height=15)
        text.pack()

        for t in db["transactions"]:
            text.insert(tk.END, f"{t}\n")


# ---------------------------- RUN APP ----------------------------
root = tk.Tk()
app = BankCRM(root)
root.mainloop()
