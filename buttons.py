from tkinter import *

#button = you click it ,then it does some staff
count = 0
def click():
    global count
    count+=1
    print(count)

window = Tk()

#photo = PhotoImage(file='img.jpg')

button = Button(window,
                text='click me',
                command=click,
                font=("Comic sans",30),
                fg="green",
                bg="white",
                activeforeground="green",
                activebackground="white",
                state=ACTIVE
                )



button.pack()



window.mainloop()