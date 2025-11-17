import tkinter as tk

class Queue:
    def __init__(self):
        self.data_input = []
    def enqueue(self, x):
        self.data_input.append(x)
    def dequeue(self):
        if self.data_input:
            self.data_input.pop(0)

class Stack:
    def __init__(self):
        self.data_input = []
    def push(self, x):
        self.data_input.append(x)
    def pop(self):
        if self.data_input:
            self.data_input.pop()

refer = tk.Tk()

mode = "Queue"

entry = tk.Entry(refer)
entry.pack()

output = tk.Label(refer)
output.pack()

qu = Queue()
st = Stack()

def switch_modes():
    global mode
    if mode == "Queue":
        mode_button.config(text="Mode: Stack")
        mode = "Stack"
    else:
        mode_button.config(text="Mode: Queue")
        mode = "Queue"

mode_button = tk.Button(refer, text="Mode: Queue", command=switch_modes)
mode_button.pack()

def addin():
    x = entry.get()
    if mode == "Queue":
        qu.enqueue(x)
        output.config(text=str(qu.data_input))
    else:
        st.push(x)
        output.config(text=str(st.data_input))
    entry.delete(0, tk.END)

def remove():
    if mode == "Queue":
        qu.dequeue()
        output.config(text=str(qu.data_input))
    else:
        st.pop()
        output.config(text=str(st.data_input))

tk.Button(refer, text="Add", command=addin).pack()
tk.Button(refer, text="Remove", command=remove).pack()

refer.mainloop()
