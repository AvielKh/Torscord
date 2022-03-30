from functools import partial
from re import T
from client_message_sender import send_message as send
import tkinter as tk
import tkinter.font as tkFont
import platform
import json


class ScrollFrame(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent)  # create a frame (self)

        # place canvas on self
        self.canvas = tk.Canvas(self, borderwidth=0, background="#ffffff")
        # place a frame on the canvas, this frame will hold the child widgets
        self.viewPort = tk.Frame(self.canvas, background="#ffffff")
        # place a scrollbar on self
        self.vsb = tk.Scrollbar(self, orient="vertical",
                                command=self.canvas.yview)
        # attach scrollbar action to scroll of canvas
        self.canvas.configure(yscrollcommand=self.vsb.set)

        # pack scrollbar to right of self
        self.vsb.pack(side="right", fill="y")
        # pack canvas to left of self and expand to fil
        self.canvas.pack(side="left", fill="both", expand=True)
        self.canvas_window = self.canvas.create_window((4, 4), window=self.viewPort, anchor="nw",  # add view port frame to canvas
                                                       tags="self.viewPort")

        # bind an event whenever the size of the viewPort frame changes.
        self.viewPort.bind("<Configure>", self.onFrameConfigure)
        # bind an event whenever the size of the canvas frame changes.
        self.canvas.bind("<Configure>", self.onCanvasConfigure)

        # bind wheel events when the cursor enters the control
        self.viewPort.bind('<Enter>', self.onEnter)
        # unbind wheel events when the cursorl leaves the control
        self.viewPort.bind('<Leave>', self.onLeave)

        # perform an initial stretch on render, otherwise the scroll region has a tiny border until the first resize
        self.onFrameConfigure(None)

    def onFrameConfigure(self, event):
        '''Reset the scroll region to encompass the inner frame'''
        self.canvas.configure(scrollregion=self.canvas.bbox(
            "all"))  # whenever the size of the frame changes, alter the scroll region respectively.

    def onCanvasConfigure(self, event):
        '''Reset the canvas window to encompass inner frame when required'''
        canvas_width = event.width
        # whenever the size of the canvas changes alter the window region respectively.
        self.canvas.itemconfig(self.canvas_window, width=canvas_width)

    # cross platform scroll wheel event
    def onMouseWheel(self, event):
        if platform.system() == 'Windows':
            self.canvas.yview_scroll(int(-1 * (event.delta/120)), "units")
        elif platform.system() == 'Darwin':
            self.canvas.yview_scroll(int(-1 * event.delta), "units")
        else:
            if event.num == 4:
                self.canvas.yview_scroll(-1, "units")
            elif event.num == 5:
                self.canvas.yview_scroll(1, "units")

    # bind wheel events when the cursor enters the control
    def onEnter(self, event):
        if platform.system() == 'Linux':
            self.canvas.bind_all("<Button-4>", self.onMouseWheel)
            self.canvas.bind_all("<Button-5>", self.onMouseWheel)
        else:
            self.canvas.bind_all("<MouseWheel>", self.onMouseWheel)

    # unbind wheel events when the cursorl leaves the control
    def onLeave(self, event):
        if platform.system() == 'Linux':
            self.canvas.unbind_all("<Button-4>")
            self.canvas.unbind_all("<Button-5>")
        else:
            self.canvas.unbind_all("<MouseWheel>")


class MainChat:
    def __init__(self, root, username):
        # setting title
        self.name = username
        self.dst_username = None
        self.textinchat = []
        self.all_buttons = {}
        self.debounce = False
        root.title("Chat")
        # setting window size
        width = 571
        height = 315
        screenwidth = root.winfo_screenwidth()
        screenheight = root.winfo_screenheight()
        alignstr = '%dx%d+%d+%d' % (width, height,
                                    (screenwidth - width) / 2, (screenheight - height) / 2)
        root.geometry(alignstr)
        root.resizable(width=False, height=False)

        # chat: x=220,y=0,width=348,height=271
        x = ScrollFrame(root)
        x["borderwidth"] = "1px"
        x["bg"] = "#333333"
        x.place(x=210, y=0, width=360, height=271)
        self.chat = x
        # list: x=0,y=0,width=219,height=310
        y = ScrollFrame(root)
        y["borderwidth"] = "1px"
        y["bg"] = "#333333"
        y.place(x=0, y=0, width=210, height=320)
        self.userlist = y

        GLineEdit_868 = tk.Entry(root)
        GLineEdit_868["borderwidth"] = "1px"
        ft = tkFont.Font(family='Times', size=10)
        GLineEdit_868["font"] = ft
        GLineEdit_868["fg"] = "#333333"
        GLineEdit_868["justify"] = "left"
        GLineEdit_868["text"] = "Entry"
        GLineEdit_868.place(x=210, y=270, width=300, height=40)
        self.textbox = GLineEdit_868

        GButton_245 = tk.Button(root)
        GButton_245["bg"] = "#efefef"
        ft = tkFont.Font(family='Times', size=10)
        GButton_245["font"] = ft
        GButton_245["fg"] = "#000000"
        GButton_245["justify"] = "center"
        GButton_245["text"] = "Send"
        GButton_245.place(x=510, y=270, width=62, height=41)
        GButton_245["command"] = self.GButton_245_command
        self.autoupdate()

    def init_users_online(self):
        userlist = send("online#" + self.name).decode()
        self.remove_old()
        if userlist:
            print(userlist)
            userlist = json.loads(userlist)
            for i in range(len(userlist)):
                f = tk.Button(self.userlist, text=userlist[i], command=partial(
                    self.openchat, userlist[i]))
                self.all_buttons[userlist[i]] = f
                f.place(x=0, y=i*25, width=200)

    def remove_old(self):
        for i, x in self.all_buttons.items():
            x.destroy()

    def clear_all_text(self):
        for x in self.textinchat:
            x.destroy()
        self.textinchat = []

    def openchat(self, dst):
        if self.dst_username != dst:
            self.clear_all_text()
            self.dst_username = dst
            log = send(f"getlog#{self.name}#{dst}").decode()
            self.init_chat_text(log)

    def update_chat(self):
        if self.dst_username:
            self.clear_all_text()
            data = send(f"getlog#{self.name}#{self.dst_username}").decode()
            print(data, type(data))
            self.init_chat_text(data)

    def init_chat_text(self, data):
        if data and data != "not found":
            data = json.loads(data)
            print(data, type(data))
            for sent in data:
                lab = tk.Label(self.chat,
                               text=sent[0] + ": " + sent[1])
                if self.name == sent[0]:
                    lab["fg"] = "#ff0000"
                lab.place(x=0, y=len(self.textinchat)*20, height=20, width=100)
                self.textinchat.append(lab)

    def GButton_245_command(self):
        if self.dst_username and not self.debounce:
            self.debounce = True
            send("messagesend#" + self.name + "#" +
                 self.dst_username + "#" + self.textbox.get())
            self.update_chat()

    def autoupdate(self):
        print("updating")
        if self.dst_username:
            self.update_chat()
        self.init_users_online()
        root.after(10000, self.autoupdate)


class App:
    def __init__(self, root):
        # setting title
        root.title("Login Window")
        # setting window size
        width = 248
        height = 302
        screenwidth = root.winfo_screenwidth()
        screenheight = root.winfo_screenheight()
        alignstr = '%dx%d+%d+%d' % (width, height,
                                    (screenwidth - width) / 2, (screenheight - height) / 2)
        root.geometry(alignstr)
        root.resizable(width=False, height=False)

        GButton_14 = tk.Button(root)
        GButton_14["activebackground"] = "#ff0000"
        GButton_14["activeforeground"] = "#ff0000"
        GButton_14["bg"] = "#efefef"
        ft = tkFont.Font(family='Times', size=10)
        GButton_14["font"] = ft
        GButton_14["fg"] = "#000000"
        GButton_14["justify"] = "center"
        GButton_14["text"] = "Button"
        GButton_14.place(x=70, y=210, width=92, height=30)
        GButton_14["command"] = self.GButton_14_command

        GLineEdit_389 = tk.Entry(root)
        self.line = GLineEdit_389
        GLineEdit_389["bg"] = "#ffffff"
        ft = tkFont.Font(family='Times', size=13)
        GLineEdit_389["font"] = ft
        GLineEdit_389["fg"] = "#000000"
        GLineEdit_389["justify"] = "center"
        GLineEdit_389["relief"] = "flat"
        GLineEdit_389.place(x=90, y=160, width=150, height=30)

        GLabel_468 = tk.Label(root)
        ft = tkFont.Font(family='Times', size=14)
        GLabel_468["font"] = ft
        GLabel_468["fg"] = "#333333"
        GLabel_468["justify"] = "center"
        GLabel_468["text"] = "username:"
        GLabel_468.place(x=10, y=160, width=92, height=30)

        GLabel_910 = tk.Label(root)
        ft = tkFont.Font(family='Times', size=18)
        GLabel_910["font"] = ft
        GLabel_910["fg"] = "#333333"
        GLabel_910["justify"] = "center"
        GLabel_910["text"] = "Welcome to torscord!"
        GLabel_910.place(x=20, y=20, width=214, height=32)

        GLabel_914 = tk.Label(root)
        self.err = GLabel_914
        ft = tkFont.Font(family='Times', size=11)
        GLabel_914["font"] = ft
        GLabel_914["fg"] = "#ff0000"
        GLabel_914["justify"] = "center"
        GLabel_914["text"] = ""
        GLabel_914.place(x=20, y=120, width=214, height=32)

    def GButton_14_command(self):
        name = self.line.get()
        try:
            x = send("login#" + name).decode()
            print(x)
            if x == "successful":
                root.destroy()
                MainChat(tk.Tk(), name)
            else:
                self.err["text"] = x
        except ConnectionRefusedError as e:
            self.err["text"] = "Server not available"


if __name__ == "__main__":
    root = tk.Tk()
    app = App(root)
    root.mainloop()
