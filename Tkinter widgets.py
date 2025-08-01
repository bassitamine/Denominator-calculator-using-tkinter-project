from tkinter import*
from tkinter import messagebox


def open_calculator():
    top = Toplevel()
    top.title("Denomination Calculator")
    top.geometry("300x250")

    Label(top, text="Enter amount:").pack(pady=5)
    entry = Entry(top)
    entry.pack()

    result_labels = [Label(top, text="") for _ in range(3)]
    for label in result_labels:
        label.pack()

    def calculate():
       try:
            amount = int(entry.get())
            notes_2000 = amount // 2000
            amount %= 2000
            notes_500 = amount // 500
            amount %= 500
            notes_100 = amount // 100

            result_labels[0].config(text=f"2000: {notes_2000}")
            result_labels[1].config(text=f"500: {notes_500}")
            result_labels[2].config(text=f"100: {notes_100}")

        except:
            messagebox.showerror("Error", "Enter a valid number")

    Button(top, text="Calculate", command=calculate).pack(pady=10)

root = Tk()
root.title("Denomination Counter")
root.geometry("300x150")

Label(root, text="Welcome to Denomination Counter").pack(pady=20)
Button(root, text="Start", command=open_calculator).pack()

root.mainloop()
