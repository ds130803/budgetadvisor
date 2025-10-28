#!/usr/bin/env python
# coding: utf-8

# In[1]:


import pandas as pd
import matplotlib.pyplot as plt

def get_user_data():
    print("💰 Welcome to your Personal Budget Advisor 💰")
    income = float(input("Enter your total monthly income: $ "))

    expenses = {}
    while True:
        name = input("Enter an expense name (or 'done' to finish): ").strip()
        if name.lower() == 'done':
            break
        amount = float(input(f"Enter amount for {name}: $ "))
        expenses[name] = amount

    return income, expenses


def analyze_budget(income, expenses):
    df = pd.DataFrame(list(expenses.items()), columns=["Category", "Amount"])
    total_expenses = df["Amount"].sum()
    savings = income - total_expenses
    savings_rate = (savings / income) * 100

    print("\n📊 Budget Summary:")
    print(df.to_string(index=False))
    print(f"\nTotal Expenses: ${total_expenses:.2f}")
    print(f"Savings: ${savings:.2f} ({savings_rate:.1f}%)")

    # Simple advice
    if savings_rate < 10:
        print("⚠️ You’re saving too little. Try to cut down on non-essential expenses.")
    elif savings_rate < 20:
        print("💡 Decent, but aim for at least 20% savings for long-term goals.")
    else:
        print("✅ Excellent! You’re managing your budget well.")

    return df


def show_pie_chart(df):
    plt.figure(figsize=(6, 6))
    plt.pie(df["Amount"], labels=df["Category"], autopct="%1.1f%%", startangle=90)
    plt.title("Expense Distribution")
    plt.show()


def main():
    income, expenses = get_user_data()
    df = analyze_budget(income, expenses)
    show_pie_chart(df)


if __name__ == "__main__":
    main()


# In[ ]:




