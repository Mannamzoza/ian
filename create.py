from tkinter import *

def create_window():
    #new_window = Toplevel()# = a new window on top of other windows,linked to a bottom window
    new_window = Tk() # = new independent window
    old_window.destroy()  # close out of the old window


old_window = Tk()

Button(old_window,text="Create new window",command=create_window).pack()


old_window.mainloop()