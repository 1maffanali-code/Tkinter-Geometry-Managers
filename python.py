import tkinter as tk

root = tk.Tk()
root.title("ATM PIN Setup Interface")
root.geometry("400x600")
root.configure(bg="#f0f0f0")

form_frame = tk.LabelFrame(root, text=" Account Details ", font=("Arial", 10, "bold"), padx=10, pady=10, bg="#f0f0f0", relief=tk.GROOVE)
form_frame.pack(padx=20, pady=10, fill="x")

tk.Label(form_frame, text="Full Name:", bg="#f0f0f0").grid(row=0, column=0, sticky="w", pady=5)
name_entry = tk.Entry(form_frame, width=25)
name_entry.grid(row=0, column=1, pady=5)

tk.Label(form_frame, text="Email ID:", bg="#f0f0f0").grid(row=1, column=0, sticky="w", pady=5)
email_entry = tk.Entry(form_frame, width=25)
email_entry.grid(row=1, column=1, pady=5)

tk.Label(form_frame, text="Password / PIN:", bg="#f0f0f0").grid(row=2, column=0, sticky="w", pady=5)
pass_entry = tk.Entry(form_frame, show="*", width=25)
pass_entry.grid(row=2, column=1, pady=5)

def add_digit(char):
    pass_entry.insert(tk.END, char)

keypad_frame = tk.LabelFrame(root, text=" Keypad ", font=("Arial", 10, "bold"), padx=10, pady=10, bg="#f0f0f0", relief=tk.RAISED)
keypad_frame.pack(padx=20, pady=10)

keys = [
    ['7', '8', '9'],
    ['4', '5', '6'],
    ['1', '2', '3'],
    ['*', '0', '#']
]

for r, row in enumerate(keys):
    for c, val in enumerate(row):
        btn = tk.Button(
            keypad_frame, 
            text=val, 
            width=5, 
            height=2, 
            font=("Arial", 10, "bold"),
            command=lambda char=val: add_digit(char)
        )
        btn.grid(row=r, column=c, padx=5, pady=5)

def register():
    name = name_entry.get()
    email = email_entry.get()
    pin = pass_entry.get()
    
    textbox.delete("1.0", tk.END)  
    if name and email and pin:
        textbox.insert(tk.END, f"Congratulations {name}!\nAccount registered with {email}.")
    else:
        textbox.insert(tk.END, "Please fill in all fields (Name, Email, and PIN).")

btn_submit = tk.Button(root, text="Create Account", bg="#209503", fg="white", font=("Arial", 10, "bold"), command=register)
btn_submit.pack(pady=10)

textbox = tk.Text(root, height=3, width=42, bg="#e6e6e6")
textbox.pack(pady=5)

root.mainloop()