from tkinter import *
import datetime
from datetime import date, datetime

root = Tk()
root.title('Age Calculator App')
root.geometry('400x400')

frame = Frame(master=root, height=300, width=360, bg="#10a1ea")

lbl1 = Label(frame, text = "Full name:", bg = "#ea1010", fg="white", width=12)
lbl4 = Label(frame, text = "Year you were born:", bg = "#121212", fg="white", width=17)

name_entry = Entry(frame)
year_entry = Entry(frame, show="")

year = date.today().year

def display():
    name = name_entry.get()
    greet = "Hey "+name
    
    age = year - int(year_entry.get())
    #age = a,b,c
    message = "\nYou are {0} years old!".format(age)
    textbox.insert(END, greet)
    textbox.insert(END, message)

textbox = Text(bg="#ea10e3", fg="black")

btn = Button (text = "Calculate age", command=display, bg="red")

frame.place(x=20,y=0)
lbl1.place(x=20,y=20)
name_entry.place(x=150, y=20)
lbl4.place(x=20, y=200)
year_entry.place(x=150, y=200)
btn.place(x=130, y=250)
textbox.place(y=300)

root.mainloop()

#Hello miss, you told me I could do the code with only year because the other calculation would be complex