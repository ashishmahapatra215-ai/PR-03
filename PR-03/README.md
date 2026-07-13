# 🧾 Bill Splitter App

A simple, beginner-friendly Python console program that splits a restaurant bill (including tip) equally among a group of people.

---

## 🎯 Objective

The objective of this program is to help a group of people quickly and accurately split a shared bill, including a tip, so that each person knows exactly how much they owe — without manual calculation.

---

## ❓ Problem Statement

When a group of friends or colleagues eat out together, splitting the bill fairly (especially after adding a tip) can be confusing and time-consuming to do by hand. This program solves that problem by:

- Taking the total bill amount as input
- Taking the number of people sharing the bill
- Taking the tip percentage to be added
- Automatically calculating the tip amount, total bill, and the amount each person needs to pay

---

## ⚙️ Program Flow

```
START
  │
  ▼
Print welcome message
  │
  ▼
Take input: Bill Amount (float)
  │
  ▼
Take input: Number of People (int)
  │
  ▼
Take input: Tip Percentage (int)
  │
  ▼
Calculate Tip Amount = (Bill Amount × Tip %) / 100
  │
  ▼
Calculate Total Bill = Bill Amount + Tip Amount
  │
  ▼
Calculate Per Person Share = Total Bill / Number of People
  │
  ▼
Display Tip Amount, Total Bill, and Per Person Share
  │
  ▼
Print thank-you message
  │
  ▼
END
```

---

## 💻 Source Code

The full source code is available here: [`PR-03.py`](./PR-03.py)

```python
print("Welcome To The Bill splitter App !")

print()
Enter_bill_amount = float(input("Enter_bill_amount :"))
Enter_number_of_people = int(input("Enter_number_of_people  : "))
Enter_tip_percentage = int(input("Enter_tip_percentage:"))
print()
tip_amount = (Enter_bill_amount * Enter_tip_percentage) / 100
total_bill = Enter_bill_amount + tip_amount
per_person = total_bill / Enter_number_of_people


print("Tip Amount :" , tip_amount)
print("Total Bill with tip :" , total_bill)
print("Each person should pay :" , per_person)

print()
print("Thank You For Useing Bill splitter app")
```

---

## 🖥️ Sample Output

Below is a screenshot of the program running in IDLE:

![Bill Splitter App Output](./output_png.png)

**Example run:**

| Input               | Value |
|----------------------|-------|
| Bill Amount           | 500   |
| Number of People      | 5     |
| Tip Percentage        | 20%   |

**Result:**

| Output                     | Value |
|------------------------------|-------|
| Tip Amount                    | 100.0 |
| Total Bill with Tip           | 600.0 |
| Each Person Should Pay        | 120.0 |

---

## 🚀 How to Run

1. Make sure Python is installed on your system.
2. Save the file as `PR-03.py`.
3. Run it using the terminal or IDLE:
   ```bash
   python PR-03.py
   ```
4. Enter the bill amount, number of people, and tip percentage when prompted.

---

## ✍️ Author

**Ashish**
Guided by: **Girish Sir**

---

## 📌 Notes / Future Improvements

- Add input validation (e.g., prevent division by zero if number of people = 0)
- Round outputs to 2 decimal places for currency formatting
- Add support for unequal bill splitting
- Build a GUI version using Tkinter
