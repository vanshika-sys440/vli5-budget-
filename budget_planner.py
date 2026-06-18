# ============================================
#   Interactive Budget Planner
#   Final Version — Polished & Complete 🏆
#   Built with Python & Matplotlib
# ============================================

import matplotlib.pyplot as plt
import json

# --- Data storage ---
income_list  = []
expense_list = []
DATA_FILE    = "budget_data.json"


# ============================================
#   SAVE & LOAD
# ============================================

def save_data():
    """Saves income and expense lists to a file."""
    data = {"income": income_list, "expenses": expense_list}
    with open(DATA_FILE, "w") as f:
        json.dump(data, f)
    print("💾 Data saved successfully!")


def load_data():
    """Loads income and expense data from the file when program starts."""
    global income_list, expense_list
    try:
        with open(DATA_FILE, "r") as f:
            data         = json.load(f)
            income_list  = data["income"]
            expense_list = data["expenses"]
        print("✅ Previous data loaded successfully!")
    except FileNotFoundError:
        print("📂 No saved data found. Starting fresh!")


# ============================================
#   MENU
# ============================================

def show_banner():
    """Shows a nice welcome banner at the start."""
    print("=" * 40)
    print("   💰  PERSONAL BUDGET PLANNER  💰")
    print("        Built with Python 🐍")
    print("=" * 40)


def show_menu():
    """Shows the menu options on screen."""
    print("\n===== 💰 Budget Planner =====")
    print("1. Add Income")
    print("2. Add Expense")
    print("3. See My Total Balance")
    print("4. View Chart")
    print("5. Save My Data")
    print("6. Exit")
    print("==============================")


# ============================================
#   CORE FEATURES
# ============================================

def add_income():
    """Asks the user to enter an income amount and saves it."""
    print("\n--- 💵 Add Income ---")
    while True:                                      # Keep asking until valid input
        amount = input("Enter income amount: ₹ ")
        if amount.replace(".", "", 1).isdigit():
            income_list.append(float(amount))
            print(f"✅ ₹{float(amount):,.2f} added to your income!")
            break                                    # Valid input — exit the loop
        else:
            print("⚠️  That doesn't look like a number. Try again!")


def add_expense():
    """Asks the user to enter an expense amount and saves it."""
    print("\n--- 🛒 Add Expense ---")
    name = input("What did you spend on? (e.g. Food, Rent): ").strip()
    if not name:                                     # If they typed nothing
        print("⚠️  Please enter a name for the expense!")
        return
    while True:                                      # Keep asking until valid input
        amount = input(f"Enter amount spent on {name}: ₹ ")
        if amount.replace(".", "", 1).isdigit():
            expense_list.append(float(amount))
            print(f"✅ ₹{float(amount):,.2f} spent on {name} — saved!")
            break
        else:
            print("⚠️  That doesn't look like a number. Try again!")


def see_balance():
    """Calculates and shows total income, expenses and balance."""

    # Guard — don't show if no data
    if not income_list and not expense_list:
        print("\n⚠️  No data yet! Please add some income or expenses first.")
        return

    print("\n--- 📊 My Total Balance ---")
    total_income  = sum(income_list)
    total_expense = sum(expense_list)
    balance       = total_income - total_expense

    print(f"💵 Total Income   : ₹{total_income:,.2f}")
    print(f"🛒 Total Expenses : ₹{total_expense:,.2f}")
    print(f"------------------------------")

    if balance > 0:
        print(f"✅ Remaining Balance: ₹{balance:,.2f}  — Great job saving!")
    elif balance == 0:
        print(f"😐 Remaining Balance: ₹{balance:,.2f}  — You broke even!")
    else:
        print(f"⚠️  Remaining Balance: ₹{balance:,.2f}  — You're overspending!")


def view_chart():
    """Shows a bar chart of Income, Expenses and Balance using Matplotlib."""

    # Guard — don't show if no data
    if not income_list and not expense_list:
        print("\n⚠️  No data yet! Please add some income or expenses first.")
        return

    print("\n📊 Opening your chart...")

    total_income  = sum(income_list)
    total_expense = sum(expense_list)
    balance       = total_income - total_expense

    labels = ["Income", "Expenses", "Balance"]
    values = [total_income, total_expense, balance]
    colors = ["#2ecc71", "#e74c3c", "#3498db"]     # Nicer shades of green, red, blue

    plt.figure(figsize=(7, 5))
    bars = plt.bar(labels, values, color=colors, width=0.4, edgecolor="black")

    for bar, value in zip(bars, values):
        plt.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + max(values) * 0.02,
            f"₹{value:,.0f}",
            ha="center", fontsize=11, fontweight="bold"
        )

    plt.title("💰 My Budget Summary", fontsize=15, fontweight="bold", pad=15)
    plt.ylabel("Amount (₹)", fontsize=11)
    plt.ylim(0, max(values) * 1.2)
    plt.tight_layout()
    plt.show()


def show_exit_summary():
    """Shows a final summary before the program closes."""
    print("\n" + "=" * 40)
    print("       📋 FINAL SUMMARY")
    print("=" * 40)

    if not income_list and not expense_list:
        print("No data was entered this session.")
    else:
        total_income  = sum(income_list)
        total_expense = sum(expense_list)
        balance       = total_income - total_expense
        print(f"💵 Total Income   : ₹{total_income:,.2f}")
        print(f"🛒 Total Expenses : ₹{total_expense:,.2f}")
        print(f"🏦 Final Balance  : ₹{balance:,.2f}")

    print("=" * 40)
    print("👋 Goodbye! Keep budgeting smart! 💪")
    print("=" * 40)


# ============================================
#   MAIN ENGINE
# ============================================

def main():
    show_banner()        # Show the welcome banner
    load_data()          # Load any previously saved data

    while True:

        show_menu()

        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            add_income()

        elif choice == "2":
            add_expense()

        elif choice == "3":
            see_balance()

        elif choice == "4":
            view_chart()

        elif choice == "5":
            save_data()

        elif choice == "6":
            save_data()
            show_exit_summary()   # 🆕 Show a final summary before closing
            break

        else:
            print("\n⚠️  Oops! Please type a number between 1 and 6.")


# --- Start the program ---
main()