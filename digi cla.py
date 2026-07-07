from tkinter import *

# Window
root = Tk()
root.title("Digital Calculator")
root.geometry("350x500")
root.configure(bg="#1e1e1e")
root.resizable(False, False)

# Display
expression = ""

entry = Entry(
    root,
    font=("Arial", 24),
    bd=10,
    relief=RIDGE,
    justify="right",
    bg="white",
    fg="black"
)
entry.pack(fill="both", padx=10, pady=10, ipady=10)

# Functions
def press(num):
    global expression
    expression += str(num)
    entry.delete(0, END)
    entry.insert(END, expression)

def clear():
    global expression
    expression = ""
    entry.delete(0, END)

def equal():
    global expression
    try:
        result = str(eval(expression))
        entry.delete(0, END)
        entry.insert(END, result)
        expression = result
    except:
        entry.delete(0, END)
        entry.insert(END, "Error")
        expression = ""

# Button Frame
frame = Frame(root, bg="#1e1e1e")
frame.pack()

buttons = [
    ["7", "8", "9", "/"],
    ["4", "5", "6", "*"],
    ["1", "2", "3", "-"],
    ["0", ".", "=", "+"],
]

for row in buttons:
    row_frame = Frame(frame, bg="#1e1e1e")
    row_frame.pack(expand=True, fill="both")

    for btn in row:
        if btn == "=":
            Button(
                row_frame,
                text=btn,
                font=("Arial", 18, "bold"),
                bg="#00C853",
                fg="white",
                command=equal
            ).pack(side=LEFT, expand=True, fill="both", padx=3, pady=3, ipady=15)
        else:
            Button(
                row_frame,
                text=btn,
                font=("Arial", 18, "bold"),
                bg="#424242",
                fg="white",
                command=lambda x=btn: press(x)
            ).pack(side=LEFT, expand=True, fill="both", padx=3, pady=3, ipady=15)

Button(
    root,
    text="CLEAR",
    font=("Arial", 18, "bold"),
    bg="#D50000",
    fg="white",
    command=clear
).pack(fill="both", padx=10, pady=10, ipady=10)

root.mainloop()