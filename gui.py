from tkinter import *
from tkinter.filedialog import *
from tkinter.messagebox import showerror

filename = None

def newFile():
    global filename
    filename = "Untitled"
    text.delete(0.0, END)

def saveFile():
    global filename
    t = text.get(0.0, END)
    f = open(filename, 'w')
    f.write(t)
    f.close()

def saveAs():
    f = asksaveasfile(mode='w', defaultextension='.txt')
    t = text.get(0.0, END)
    try:
        f.write(t.rstrip())
    except:
        showerror(title="Ой!", message="Божечки...мдэээ")

def openFile():
    f = askopenfile(mode='r')
    t = f.read()
    text.delete(0.0, END)
    text.insert(0.0, t)

root = Tk()
root.title("Супер Мега Редактор 3000 Жесть")
root.minsize(width=400, height=400)
root.maxsize(width=400, height=400)

text = Text(root, width=400, height=400)
text.pack()

menubar = Menu(root)
filemenu = Menu(menubar)
filemenu.add_command(label="Новый файл", command=newFile)
filemenu.add_command(label="Открыть файл", command=openFile)
filemenu.add_command(label="Сохранить файл", command=saveFile)
filemenu.add_command(label="Сохранить файл как...", command=saveAs)
filemenu.add_separator()
filemenu.add_command(label="Выйти", command=root.quit)
menubar.add_cascade(label="File", menu=filemenu)

root.config(menu=menubar)
root.mainloop()