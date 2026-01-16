from tkinter import *

window = Tk()

#photo = PhotoImage(file='//home//mannamzoza//Documents//bro code//img.jpg')

label = Label(window,
                    text="hello world",
                    font=('Arial',25,'bold'),
                    fg='green',
                    bg='white',
                    relief=RAISED,
                    bd=10,
                    padx=20,
                    pady=20)

label.pack()

#label.place(x=0,y=0)

window.mainloop()