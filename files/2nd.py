from tkinter import *
from tkinter import messagebox

win = Tk()
win.geometry("300x250")
win.title("hello")

bol1 = IntVar()
Radiobutton(win,text='bmw',variable=bol1,value="bmw").pack()
bol2 = IntVar()
Checkbutton(win,text='bmw',variable=bol2).pack()

win.mainloop()