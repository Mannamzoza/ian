from tkinter import*

def doSomething(event):
    #print("YoU PRESSED: " + event.keysym) # keysym - key symbol
    label.config(text=event.keysym)


window = Tk()

window.bind("<Key>",doSomething)

label = Label(window,font=("Helvatica",100))
label.pack()



window.mainloop()