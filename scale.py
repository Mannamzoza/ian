from tkinter import *

def submit():
    print("The tempratureis :"+str(scale.get())+"degree C")


window = Tk()

scale = Scale(window,from_=100,
                    to=0,
                    length=500,
                    orient=VERTICAL, #orientation of scale (vertical or horizontal)
                    font=('COnsolas',20),
                    tickinterval=10, # adds numeric indiicators for value
                    showvalue =0,#hides the current value
                    troughcolor= '#69FAFF',
                    fg='#FF1C00',
                    bg='white'
                    )

scale.set(37)

scale.pack()

button = Button(window,text='submit',command=submit)
button.pack()

window.mainloop()