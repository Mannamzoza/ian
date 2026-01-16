#radio button = similar to checkbox, but you can only selct one from a group

from tkinter import *

food = ["pizza","hamburger","hotdog"]

def order():
    if(x.get()==0):
        print("you ordered pizza")
    elif(x.get()==1):
        print("you ordered a hamburger")
    elif(x.get()==2):
        print("You ordered a hotdog")
    else:
        print("The  fvck")


window = Tk()

x = IntVar()

for index in range(len(food)):
    radiobutton = Radiobutton(window,
                            text=food[index],#adds text to radio bytton
                            variable=x,#groups radiobuttons together if they share
                            value=index,  #assigns each radiobutton a diffrent value
                            padx=25,
                            font=("Impact",30),
                            bg='blue',
                            indicator=0, #eliminates circle indicator
                            width=375,
                            command=order #set command for radio button to functiob
                            
                            )
    radiobutton.pack(anchor=W)




window.mainloop()