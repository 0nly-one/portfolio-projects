import re
import tkinter
import tkinter.messagebox
Control = tkinter.Tk()
Control.geometry('300x270+400+100')
Control.resizable(False, False)
Control.title('计算器')
def Key(btn):
    Get_content = contentVar.get()
    if Get_content.startswith('.'):
        Get_content='0'+Get_content
    if btn in '0123456789':
        Get_content+=btn
    elif btn == '.':
        lastPart = re.split(r'\+|-|\*|/', Get_content)[-1]
        if '.' in lastPart:
            tkinter.messagebox.showerror('错误', '小数点重复出现')
            return
        else:
            Get_content+=btn
    elif btn in '()':
        if btn == '(':
            Get_content += '('
        else:
            if Get_content.count('(') <= Get_content.count(')'):
                 tkinter.messagebox.showerror('错误', '括号不匹配')
                 return
            last_part = re.search(r'\([^)]*$', Get_content)
            if last_part and len(last_part.group(0)) == 1:
                 tkinter.messagebox.showerror('错误', '括号内不能为空')
                 return
            Get_content += ')'
    elif btn == '←':
        if len(Get_content) > 0:
             Get_content = Get_content[:-1]
    elif btn =='C':
        Get_content = ''
    elif btn =='=':
        try:
            Get_content=str(eval(Get_content))
        except:
            tkinter.messagebox.showerror('错误', '算式有误')
            return
    elif btn in operators:
        if Get_content.endswith(operators):
            tkinter.messagebox.showerror('错误', '不允许存在连续运算符')
            return
        Get_content += btn
    elif btn == 'Sqrt':
        n = Get_content.split('.')
        if all(map(lambda x:x.isdigit(),n)):
            Get_content=eval(Get_content)**0.5
        else:
            tkinter.messagebox.showerror('错误','无法开平方')
            return
    contentVar.set(Get_content)
contentVar=tkinter.StringVar(Control, '')
contentEntry=tkinter.Entry(Control,textvariable=contentVar)
contentEntry['state']='readonly'
contentEntry.place(x=10, y=10, width=280, height=20)
btnClear=tkinter.Button(Control, text='C', bg='green', command=lambda:Key('C'))
btnClear.place(x=10, y=40, width=65, height=30)
btnCompute=tkinter.Button(Control, text='=', bg='yellow', command=lambda:Key('='))
btnCompute.place(x=112.5, y=40, width=65, height=30)
btnDelete=tkinter.Button(Control, text='←', bg='orange', command=lambda:Key('←'))
btnDelete.place(x=225, y=40, width=65, height=30)
digits=list('0123456789.') + ['Sqrt', '(', ')']
index=0
for row in range(4):
    for col in range(4):
        if index >= len(digits):
            break
        d = digits[index]
        index += 1
        btnDigit=tkinter.Button(Control, text=d, command=lambda x=d:Key (x))
        btnDigit.place(x=10+col*60, y=90 + row*40, width=40, height=30)
operators=('+', '-', '*', '/', '**', '//')
for index, operator in enumerate(operators):
    btnOperator=tkinter.Button(Control, text=operator, bg='pink', command=lambda x = operator:Key(x))
    btnOperator.place(x=250, y=75 + index * 32, width=40, height=30)
Control.mainloop()
