#listbox = A listing of selectable text items within its own container

def submit():
    food = []
    for i in listbox.curselection():
        food.insert(i,listbox.get(i))
    print("You have ordered: ")
    #print(listbox.get(listbox.curselection()))
    for i in food:
        print(i)

def add():
    listbox.insert(listbox.size(),entrybox.get())
    listbox.config(height=listbox.size())

def delete():
    for i in reversed(listbox.curselection()):
        listbox.delete(i)


    listbox.config(height=listbox.size())


from tkinter import *

window = Tk()

listbox = Listbox(window,
                  bg="#f7ffde",
                  font=('Constantia',25),
                  fg='black',
                  width=12,
                  selectmode=MULTIPLE)
listbox.pack()

listbox.insert(1,"pizza")
listbox.insert(2,"pasta")
listbox.insert(3,"garlic bread")
listbox.insert(4,"fries")
listbox.insert(5,"Chicken")

listbox.config(height=listbox.size())

entrybox = Entry(window)
entrybox.pack()


submitbutton = Button(window,text="submit",command=submit)
submitbutton.pack() 

addbutton = Button(window,text="add",command=add)
addbutton.pack()

deletebutton = Button(window,text='delete',command=delete)
deletebutton.pack()

window.mainloop()