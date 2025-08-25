from tkinter import *

from tkinter.filedialog import askopenfilename, asksaveasfilename

# Setup Root Window

window = Tk()

window.title("Uki's Text Editor")

window.geometry("600x500")

window.rowconfigure(0, minsize=800, weight=1)

window.columnconfigure(1, minsize=800, weight=1)
def openfile():
    filepath=askopenfilename(filetypes=[("Text Files","*.txt"),("All Files","*.*")])
    if not filepath:
        return
    txtedit.delete(1.0,END)
    with open(filepath,"r") as input_file:
        text=input_file.read()
        txtedit.insert(END,text)
        input_file.close()
def savefile():
    filepath=asksaveasfilename(filetypes=[("Text Files","*.txt"),("All Files","*.*")],defaultextension="txt")
    if not filepath:
        return
    with open(filepath,"w") as output_file:
        text=txtedit.get(1.0,END)
        output_file.write(text)
txtedit = Text(window)

fr_buttons = Frame(window, relief=RAISED, bd=5)

btn_open = Button(fr_buttons, text="Open", command=openfile)

btn_save = Button(fr_buttons, text="Save As...", command=savefile)

btn_open.grid(row=0, column=0, sticky="ew", padx=5, pady=5)

btn_save.grid(row=1, column=0, sticky="ew", padx=5)

fr_buttons.grid(row=0, column=0, sticky="ns")

txtedit.grid(row=0, column=1, sticky="nsew")

window.mainloop()
