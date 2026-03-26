from tkinter import *

root = Tk()
root.title("Multiplier App")
root.geometry("400x300")

lbl = Label(text="MULTIPLIER APP", fg="white", bg="#072F5F", height=1, width=300)
num_lbl_1 = Label(text="NUMBER 1", fg="white", bg="#072F5F", height=1, width=300)
num_lbl_2 = Label(text="NUMBER 2", fg="white", bg="#072F5F", height=1, width=300)

num_entry_1 = Entry(root)
num_entry_2 = Entry(root)

def display():
    val1 = num_entry_1.get()
    val2 = num_entry_2.get()

    try:
        num_1 = float(val1)
        num_2 = float(val2)
        
        result = num_1 * num_2

        result_text.delete('1.0', END)
        
        message = "The Product of {} and {} is: {}".format(num_1, num_2, result)
        result_text.insert(END, message)
        
    except ValueError:
        result_text.delete('1.0', END)
        result_text.insert(END, "Please enter valid numbers!")

result_text = Text(height=1)


btn = Button(text="Calculate", command=display, height=1, bg="#1261A0", fg="white")

lbl.pack()
num_lbl_1.pack()
num_entry_1.pack()
num_lbl_2.pack()
num_entry_2.pack()
btn.pack()
result_text.pack()

root.mainloop()