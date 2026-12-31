#!/usr/bin/env python
# coding: utf-8

# In[137]:


import tkinter as tk
from itertools import combinations

root = tk.Tk()
root.title("Sum Calculator")
root.geometry("600x700")

label = tk.Label(root, text = "Enter values seperated by a comma:", font = ("arial", 14))
label.pack(pady = 10)

value_enter = tk.Text(root, font = ("arial", 12), width = 48, height = 10)
value_enter.pack(pady = 5)

sub_label = tk.Label(root, text = "Enter target value:", font = ("arial", 14))
sub_label.pack(pady = 5)

target_enter = tk.Text(root, font = ("arial", 12), width = 48, height = 8)
target_enter.pack(pady = 5)

def clean_value():

    values = []

    numbers = value_enter.get("1.0", "end-1c")
    split_numbers = numbers.split(",")

    for i in split_numbers:
        i = i.strip()
        if i:
            try:
                values.append(float(i))
            except ValueError:
                break
    return values

def clean_target():
    target_text = target_enter.get("1.0", "end-1c").strip()
    if not target_text:
        return None
    return float(target_text)

def calculate(value, target):

    results = []

    for r in range(1, len(value) + 1):
        for j in combinations(value, r):
            if float(sum(j)) == target:
                 results.append(j)
            else: 
                continue
    return results

def show_results(text):
    result.config(state="normal")
    result.delete("1.0", "end")
    result.insert("1.0", text)
    result.config(state="disabled")

def button():
    value = clean_value()
    target = clean_target()

    final_sum = calculate(value, target)

    lines = []
    for combo in final_sum:
        line = ", ".join(str(num) for num in combo)
        lines.append(f"[{line}]")

    show_results("\n".join(lines))

result = tk.Text(root, font = ("arial", 12), width = 48, height = 4)
button = tk.Button(root, text="Calculate", font = ("arial", 14), command=button)
button.pack(pady = 5)
result.pack(pady = 5)

root.mainloop()


# In[ ]:




