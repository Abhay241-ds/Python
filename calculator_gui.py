from tkinter import *
x=Tk()

x.title('Calculator')
x.config(background='sky blue')
a1=StringVar()
def press_d(n):
    c = e.get()
    e.delete(0,END)
    e.insert( 0,c + str(n))
def clear():
    a1.set('')
def equal():
    try:
        r = str(eval(a1.get()))
        e.delete(0, END)
        e.insert(0, r)
    except:
        e.delete(0, END)
        e.insert(0, "Error")
    

e=Entry(width=25,border=8,insertwidth=1,font='4',textvariable=a1)
e.grid(row=0,column=0,columnspan=6)
e.config(bg='black',fg='red')
b1=Button(text='1',font='6',border=8,width=3,height=2,bg='black',fg='red',command=lambda: press_d('1'))
b1.grid(row=1,column=0,padx=2,pady=2)
b2=Button(text='2',font='6',border=8,width=3,height=2,bg='black',fg='red',command=lambda: press_d('2'))
b2.grid(row=1,column=1,padx=2,pady=2)
b3=Button(text='3',font='6',border=8,width=3,height=2,bg='black',fg='red',command=lambda: press_d('3'))
b3.grid(row=1,column=2,padx=2,pady=2)
ba=Button(text='+',font='6',border=8,width=3,height=2,bg='Teal',fg='black',command=lambda: press_d('+'))
ba.grid(row=1,column=3,padx=2,pady=2)

b4=Button(text='4',font='6',border=8,width=3,height=2 ,bg='black',fg='red',command=lambda: press_d('4'))
b4.grid(row=2,column=0,padx=2,pady=2)
b5=Button(text='5',font='6',border=8,width=3,height=2,bg='black',fg='red' ,command=lambda: press_d('5'))
b5.grid(row=2,column=1,padx=2,pady=2)
b6=Button(text='6',font='6',border=8,width=3,height=2,bg='black',fg='red' ,command=lambda: press_d('6'))
b6.grid(row=2,column=2,padx=2,pady=2)
bs=Button(text='-',font='6',border=8,width=3,height=2,bg='Teal',fg='black' ,command=lambda: press_d('-'))
bs.grid(row=2,column=3,padx=2,pady=2)

b7=Button(text='7',font='6',border=8,width=3,height=2 ,bg='black',fg='red',command=lambda: press_d('7'))
b7.grid(row=3,column=0,padx=2,pady=2)
b8=Button(text='8',font='6',border=8,width=3,height=2,bg='black',fg='red' ,command=lambda: press_d('8'))
b8.grid(row=3,column=1,padx=2,pady=2)
b9=Button(text='9',font='6',border=8,width=3,height=2,bg='black',fg='red' ,command=lambda: press_d('9'))
b9.grid(row=3,column=2,padx=2,pady=2)
bm=Button(text='x',font='6',border=8,width=3,height=2,bg='Teal',fg='black',command=lambda: press_d('*'))
bm.grid(row=3,column=3,padx=2,pady=2)

bc=Button(text='AC',font='6',border=8,width=3,height=2 ,bg='Teal',fg='black',command=clear)
bc.grid(row=4,column=0,padx=2,pady=2)
b0=Button(text='0',font='6',border=8,width=3,height=2 ,bg='black',fg='red',command=lambda: press_d('0'))
b0.grid(row=4,column=1,padx=2,pady=2)
be=Button(text='=',font='6',border=8,width=3,height=2,bg='Teal',fg='black',command=equal )
be.grid(row=4,column=2,padx=2,pady=2)
bd=Button(text='/',font='6',border=8,width=3,height=2 ,bg='Teal',fg='black',command=lambda: press_d('/'))
bd.grid(row=4,column=3,padx=2,pady=2)

x.mainloop()