import client_message_sender as send
import tkinter as tk
import tkinter.font as tkFont

class MainChat:
    def __init__(self, root):
        #setting title
        root.title("undefined")
        #setting window size
        width=571
        height=315
        screenwidth = root.winfo_screenwidth()
        screenheight = root.winfo_screenheight()
        alignstr = '%dx%d+%d+%d' % (width, height, (screenwidth - width) / 2, (screenheight - height) / 2)
        root.geometry(alignstr)
        root.resizable(width=False, height=False)

        GListBox_453=tk.Listbox(root)
        GListBox_453["borderwidth"] = "1px"
        ft = tkFont.Font(family='Times',size=10)
        GListBox_453["font"] = ft
        GListBox_453["fg"] = "#333333"
        GListBox_453["justify"] = "center"
        GListBox_453.place(x=0,y=0,width=219,height=310)

        GListBox_163=tk.Listbox(root)
        GListBox_163["borderwidth"] = "1px"
        ft = tkFont.Font(family='Times',size=10)
        GListBox_163["font"] = ft
        GListBox_163["fg"] = "#333333"
        GListBox_163["justify"] = "center"
        GListBox_163.place(x=220,y=0,width=178,height=269)

        GListBox_916=tk.Listbox(root)
        GListBox_916["borderwidth"] = "1px"
        ft = tkFont.Font(family='Times',size=10)
        GListBox_916["font"] = ft
        GListBox_916["fg"] = "#333333"
        GListBox_916["justify"] = "center"
        GListBox_916.place(x=400,y=0,width=168,height=269)

        GLineEdit_868=tk.Entry(root)
        GLineEdit_868["borderwidth"] = "1px"
        ft = tkFont.Font(family='Times',size=10)
        GLineEdit_868["font"] = ft
        GLineEdit_868["fg"] = "#333333"
        GLineEdit_868["justify"] = "left"
        GLineEdit_868["text"] = "Entry"
        GLineEdit_868.place(x=220,y=270,width=350,height=40)

class App:
    def __init__(self, root):
        #setting title
        root.title("Login Window")
        #setting window size
        width=248
        height=302
        screenwidth = root.winfo_screenwidth()
        screenheight = root.winfo_screenheight()
        alignstr = '%dx%d+%d+%d' % (width, height, (screenwidth - width) / 2, (screenheight - height) / 2)
        root.geometry(alignstr)
        root.resizable(width=False, height=False)

        GButton_14=tk.Button(root)
        GButton_14["activebackground"] = "#ff0000"
        GButton_14["activeforeground"] = "#ff0000"
        GButton_14["bg"] = "#efefef"
        ft = tkFont.Font(family='Times',size=10)
        GButton_14["font"] = ft
        GButton_14["fg"] = "#000000"
        GButton_14["justify"] = "center"
        GButton_14["text"] = "Button"
        GButton_14.place(x=70,y=210,width=92,height=30)
        GButton_14["command"] = self.GButton_14_command

        GLineEdit_389=tk.Entry(root)
        GLineEdit_389["bg"] = "#ffffff"
        ft = tkFont.Font(family='Times',size=13)
        GLineEdit_389["font"] = ft
        GLineEdit_389["fg"] = "#000000"
        GLineEdit_389["justify"] = "center"
        GLineEdit_389["text"] = "Enter Username"
        GLineEdit_389["relief"] = "flat"
        GLineEdit_389.place(x=90,y=160,width=150,height=30)

        GLabel_468=tk.Label(root)
        ft = tkFont.Font(family='Times',size=14)
        GLabel_468["font"] = ft
        GLabel_468["fg"] = "#333333"
        GLabel_468["justify"] = "center"
        GLabel_468["text"] = "username:"
        GLabel_468.place(x=10,y=160,width=92,height=30)

        GLabel_910=tk.Label(root)
        ft = tkFont.Font(family='Times',size=18)
        GLabel_910["font"] = ft
        GLabel_910["fg"] = "#333333"
        GLabel_910["justify"] = "center"
        GLabel_910["text"] = "Welcome to torscord!"
        GLabel_910.place(x=20,y=20,width=214,height=32)

    def GButton_14_command(self):
        MainChat(root)

if __name__ == "__main__":
    root = tk.Tk()
    app = App(root)
    root.mainloop()
