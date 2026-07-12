from tkinter import *
from tkinter import filedialog
import re
import os
gui = Tk("toepad")
gui.geometry("750x500")
gui.minsize(300,150)
gui.title("toepad")
tbox = Text(gui)
tbox.pack(padx=5,pady=5,fill=BOTH,expand=True)
currentfile = StringVar()




    
    
    


#def showcmenu(event):
    
    #cmenu = Menu(gui,tearoff=0)
    #cmenu.tk_popup(event.x_root,event.y_root)
    
    
    

#tbox.bind("<Button-3>", showcmenu)

def newfile():
    tbox.delete("1.0",END)
    currentfile.set("")
def openfile():
    f = filedialog.askopenfilename(filetypes=[("Text Files", "*.txt")])
    if f != '':
        txt = open(f, 'r', encoding='utf-8-sig').read()
        tbox.delete("1.0",END)
        tbox.insert("1.0",txt)
        currentfile.set(f)
def createfile(txt,dir):
    file = open(dir,"w")
    file.write(txt)
    currentfile.set(dir)
    

def save():
    saved = ""
    if currentfile.get() == "":
        txt = tbox.get("1.0",'end')
        dir = filedialog.asksaveasfilename(defaultextension="txt")
        if dir != '':
            createfile(dir=dir,txt=txt)
            saved = currentfile.get()
    else:
        file = open(currentfile.get(),"w")
        file.write(tbox.get("1.0",'end'))
        saved = currentfile.get()
    return saved
def saveas():
    txt = tbox.get("1.0",'end')
    dir = filedialog.asksaveasfilename(defaultextension="txt")
    if dir != '':
        createfile(dir=dir,txt=txt)



def find():
    sub = StringVar()
    def remove_highlight():
        tbox.tag_remove("tempFlash", "1.0", END)
    def change_color():
        if tbox.tag_cget("tempFlash","background") == "yellow":
            tbox.tag_config("tempFlash",background="blue")
        else:
            tbox.tag_config("tempFlash",background="yellow")
    def find():
        for m in re.finditer(sub.get(), tbox.get("1.0",'end')):
            startchar = f"1.0 + {m.span()[0]} chars"
            endchar = f"1.0 + {m.span()[1]} chars"
            tbox.tag_add("tempFlash",startchar,endchar)
            tbox.tag_config("tempFlash",background="blue")
        gui.after(400,change_color)
        gui.after(800,change_color)
        gui.after(1200,change_color)
        gui.after(1600,change_color)
        gui.after(2000, remove_highlight)
    fwin = Toplevel()
    fwin.geometry("315x25")
    fwin.resizable(False,False)
    fwin.title("Find")
    fbox= Entry(fwin,width=30,textvariable=sub)
    fbox.config(font="Arial")
    fbox.place(x=0,y=0)
    sbutton = Button(fwin,text="find",command=lambda:find()).place(x=280,y=0)
    
def print():
    savedres = save()
    if savedres != "":
        os.startfile(savedres,"print")

        



    
mbar = Menu(gui)
fmenu = Menu(mbar,tearoff=0)
emenu = Menu(mbar,tearoff=0)
emenu.add_command(label="Find",command=find)
fmenu.add_command(label="New",command=newfile)
fmenu.add_command(label="Open",command=openfile)
fmenu.add_command(label="Save",command=save)
fmenu.add_command(label="Save as",command=saveas)
fmenu.add_command(label="Print",command=print)
mbar.add_cascade(label="File", menu=fmenu)
mbar.add_cascade(label="Edit", menu=emenu)
gui.config(menu=mbar)
gui.mainloop()