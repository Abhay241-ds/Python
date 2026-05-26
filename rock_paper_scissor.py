from tkinter import *
from tkinter import messagebox
import random
x=Tk()
x.geometry("500x500")
def start():
    b1.destroy()
    l2.destroy()
    l1.destroy()
    b2=Button(text='ROCK',width=10,height=6,font='100',bg='lawn green',fg='maroon',command=lambda : result('rock'))
    b2.grid(row=0,column=0,padx=20)
    b3=Button(text='PAPER',width=10,height=6,font='40',bg='lawn green',fg='maroon',command=lambda : result('paper'))
    b3.grid(row=0,column=10,padx=20)
    b4=Button(text='SCISSOR',width=10,height=6,font='40',bg='lawn green',fg='maroon',command=lambda : result('scissor'))
    b4.grid(row=0,column=20,padx=20)
    l3=Label(text='====Chose one button=====',font='20')
    l3.grid(row=8,column=10)
def result(c):
    a=['rock','paper','scissor']
    cc=random.choice(a)
    if c==cc:
        r='Match tie'
    elif c=='rock'and cc=='paper'or c=='paper'and cc=='rock'or c=='scissor'and cc=='paper':
        r='Congrats! you win'
    else:
        r='Alas! you loss'
    messagebox.showinfo('result',f'{r} you show {c} and computer show {cc}')
    
    
l1=Label(text='=====Welcome to ROCK, PAPER, SCISSOR Game=====',font='20')
l1.grid(row=0,column=0)
l2=Label(text='For play press START button ',font='20')
l2.grid(row=1,column=0)
b1=Button(text='START',width=5,height=3,font='20',bg='maroon',fg='red',command=start)
b1.grid(row=10,column=0)


x.mainloop()