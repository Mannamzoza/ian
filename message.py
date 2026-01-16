from tkinter import *
from tkinter import messagebox # import messagebox library

def click():
    #messagebox.showinfo(title="this is an info message box",message="kumamaye")
    #while True:
        #messagebox.showwarning(title='WARNING',message="VIRUSI!!!VIRUSI!!")
    #messagebox.showerror(title='ERRORR!!!',message="something went wrong!")
   #if messagebox.askokcancel(title='Ask Ok Cancel',message='Kabish!!'):
        #print("you did it")
   #else:
        #print("You fuck!!")
    #if messagebox.askretrycancel(title='Ask Ok Cancel',message='Kabish!!'):
        #print("you retried it")
    #else:
        #print("You annoying fuck!!")
    
   #if messagebox.askyesno(title='ask yes or no',message='Do you like cake ?'):
     #print('I like cake to')
   #else:
    #print("You annoying fat fuck")
    #answer = messagebox.askquestion(title='ask question',message="Do you like pancakes ? ")
    #if (answer == 'yes'):
        #print('You feastig day')
    #else:
        #print("welcome to the team")

   answer = messagebox.askyesnocancel(title='yes no cancel',message='Do yo like to code',icon='warning')
   if(answer==True):
        print('Welcome to the team bro')
   elif(answer==False):
        print("Ingia ingia budaa!")
   else:
    print('stupid boy')

window = Tk()

button = Button(window,command=click,text='click me')
button.pack()


window.mainloop()