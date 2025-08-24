from tkinter import *

cal_app=Tk()
cal_app.title("Calculator Application ")
cal_app.geometry("500x500")
cal_app.resizable(0,0)

text= Entry(cal_app,font=("Verdana ",16, "bold"), bg="Light blue")
text.pack(fill=X,padx=10,pady=10,ipadx=10,ipady=10)

def addtoText(n):
    text.insert(END,n)

def calculate():
    result = eval(text.get())
    text.delete(0,END)
    text.insert(0,result)
    
frame=Frame(cal_app)
frame.pack(side=TOP,anchor=NW)

rightFrame=Frame(frame)
rightFrame.pack(side=RIGHT)

frame1 = Frame(frame)
frame1.pack()

button1=Button(frame1,text="1",width=10,height=4, command=lambda:addtoText("1"),bg='light yellow')
button1.pack(side=LEFT)
button2=Button(frame1,text="2",width=10,height=4, command=lambda:addtoText("2"),bg='light yellow')
button2.pack(side=LEFT)
button3=Button(frame1,text="3",width=10,height=4, command=lambda:addtoText("3"),bg='light yellow')
button3.pack(side=LEFT)

frame2 = Frame(frame)
frame2.pack()

button4=Button(frame2,text="4",width=10,height=4, command=lambda:addtoText("4"),bg='orange')
button4.pack(side=LEFT)
button5=Button(frame2,text="5",width=10,height=4, command=lambda:addtoText("5"),bg='orange')
button5.pack(side=LEFT)
button6=Button(frame2,text="6",width=10,height=4, command=lambda:addtoText("6"),bg='orange')
button6.pack(side=LEFT)

frame3 = Frame(frame)
frame3.pack()

button7 = Button(frame3,text="7",width=10,height=4, command=lambda:addtoText("7"),bg='light blue')
button7.pack(side=LEFT)
button8 = Button(frame3,text="8",width=10,height=4, command=lambda:addtoText("8"),bg='light blue')
button8.pack(side=LEFT)
button9 = Button(frame3,text="9",width=10,height=4, command=lambda:addtoText("9"),bg='light blue')
button9.pack(side=LEFT)


frame4 = Frame(frame)
frame4.pack()

buttonpoint = Button(frame4,text=".",width=10,height=4, command=lambda:addtoText("."),bg='light gray')
buttonpoint.pack(side=LEFT)
buttonzero= Button(frame4,text="0",width=10,height=4, command=lambda:addtoText("0"),bg='light gray')
buttonzero.pack(side=LEFT)
buttonequal = Button(frame4,text="=",width=10,height=4, command=lambda:calculate(),bg='light gray')
buttonequal.pack(side=LEFT)

buttonplus = Button(rightFrame,text="/",width=10,height=4, command=lambda:addtoText("/"))
buttonplus.pack()
buttonsub = Button(rightFrame,text="*",width=10,height=4, command=lambda:addtoText("*"))
buttonsub.pack()
buttonmul = Button(rightFrame,text="-",width=10,height=4, command=lambda:addtoText("-"))
buttonmul.pack()
buttondiv = Button(rightFrame,text="+",width=10,height=4, command=lambda:addtoText("+"))
buttondiv.pack()


cal_app.mainloop()
