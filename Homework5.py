import tkinter as tk

window = tk.Tk()
window.title("Калькулятор")
window.geometry("300x350")

entry = tk.Entry(window, width=25)
entry.pack(pady=10)

def click(symbol):
    entry.insert(tk.END, symbol)

def result():
    try:
        res = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, str(res))
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Помилка")

buttons = [
    "7","8","9","/",
    "4","5","6","*",
    "1","2","3","-",
    "0","+","=",
]

frame = tk.Frame(window)
frame.pack()

row = 0
col = 0

for btn in buttons:
    if btn == "=":
        tk.Button(frame, text=btn, width=5, height=2, command=result).grid(row=row, column=col)
    else:
        tk.Button(frame, text=btn, width=5, height=2, command=lambda b=btn: click(b)).grid(row=row, column=col)

    col += 1
    if col > 3:
        col = 0
        row += 1

window.mainloop()