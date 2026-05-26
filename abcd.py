from tkinter import *
x=Tk()
x.geometry("500x500")
def start():
    l1=Label(text='player 1')
    l1.grid()
    b1=Button(f,text='ROCK',width=10,height=6,font='100',bg='lawn green',fg='maroon')
    b1.grid(padx=10)
    b2=Button(f,text='PAPER',width=10,height=6,font='40',bg='lawn green',fg='maroon')
    b2.grid(padx=10)
    b3=Button(f,text='SCISSOR',width=10,height=6,font='40',bg='lawn green',fg='maroon')
    b3.grid(padx=10)
f=Frame(x,borderwidth=6,bg='grey',relief=SUNKEN)
f.grid()
l2=Label(text='=====Welcome to ROCK, PAPER, SCISSOR Game=====',font='20')
l2.grid(row=0,column=0)


l1=Label(text='For play press START button ',font='20')
l1.grid(row=1,column=0)
b4=Button(text='START''',bg='maroon',fg='red',command=start)
b4.grid(row=20,column=0)
destroy()

x.mainloop()
