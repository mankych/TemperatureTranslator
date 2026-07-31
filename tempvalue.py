from tkinter import *
import tkinter.messagebox as box
window = Tk()
window.title('Конвертер температур')
label = Label(window,text = ' ')
def c():
    try:
        temp = float(entry.get())
        result = (temp - 32) * 5/9
        label.config(text = f'{temp}f = {result}c')
    except ValueError:
        label.config(text ='Введите только число!')


def f():
    try:
        temp = float(entry.get())
        result = (temp * 9/5) + 32
        label.config(text = f'{temp}c = {result}f')
    except ValueError:
        label.config(text ='Введите только число!')


frame = Frame(window)
entry = Entry(frame)
buttonc = Button(frame, text = 'Перевести в цельсий',command = c)
buttonf = Button(frame,text = 'Перевести в фаренгейты', command = f)
buttonc.pack(side=RIGHT,pady = 5)
buttonf.pack(side=RIGHT,pady = 10)
label.pack(padx = 5, pady = 5)

entry.pack(side=LEFT)
frame.pack(padx = 20,pady = 20)






window.mainloop()
