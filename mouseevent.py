from tkinter import *

def doSomething(event):
    print("Mouse coordinates :" + str(event.x)+","+str(event.y))



window= Tk()

#window.bind("<Button-1>",doSomething) # - left click
#window.bind("<Button-2>",doSomething) - scroll button
#window.bind("<Button-3>",doSomething) - right click
window.bind("<Enter>",doSomething)

window.mainloop()