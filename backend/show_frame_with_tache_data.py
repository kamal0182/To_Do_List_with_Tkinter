from .touches_functions import select_all
import tkinter as tk 
from tkinter  import Listbox, Button 
from tkinter.ttk import * 
from .data_base_tables import taches_table 
import re
list = None 
draged_item  = {"x" : 0 , "y" : 0 , "item" : None}
def drag_start(event) : 
   Widget = event.widget
   draged_item['item'] = Widget
#    item = Widget.find_closest(event.x, event.y)
   Widget.start_x = event.x
   Widget.start_y = event.y
#    print(item)
def drag_motion(event) :
   Widget = event.widget
   x = Widget.winfo_x() - Widget.start_x  + event.x
   y = Widget.winfo_y() - Widget.start_y  + event.y
   Widget.place(x=x, y=y)
def on_drop(event):
    widget = draged_item['item']
    item = widget.cget("text")
    numbers_re = re.findall(r'\d+', item)
    print(numbers_re)
def show_frame_with_user_taches(root) :
    all_taches  =select_all()
    count = 1 
    columns = 2
    ys = 235
    rows = 7
    mytasks = tk.Label(root,text="my Tasks : ") 
    mytasks.place(x=1,y=190)
    header = tk.Label(root, text= "______________________________________________________________________________________________________")
    header.place(x=1 ,y= 210)
    active_x = 0 
    active_y = 30
    pending_x = 400
    pending_y = 30
    for i in all_taches : 
        print(i.id ,i.status, i.name)
        if i.status == "inactive":
            label = tk.Label(
                root,
                text=f"{i.id} : {i.name}",
            )
            label.place(x=columns , y=ys)
            label.bind("<Button-1>" , drag_start)
            label.bind("<B1-Motion>" , drag_motion)
            label.bind("<ButtonRelease-1>", on_drop)
            columns+= 120
            count +=1
            if columns > 420 :
                columns = 0
                ys += 100
        elif i.status == "active" :
            label = tk.Label(
                root,
                text=f"{i.id} - {i.name}",
            )
            label.place(x=0 , y=active_y)
            active_y+=22 
        elif i.status == "pending" :
              print(i.status , i.name , i.id)
              label = tk.Label(
                root,
                text=f"{i.id} : {i.name}",
                # borderwidth=5,  # Set the border width (in pixels)
                # relief="solid", # Set the border style (e.g., "solid", "raised", "sunken", "ridge", "groove")
                # padx=10,        # Add horizontal padding between text and border
                # pady=10         # Add vertical padding between text and border
                )
              label.place(x=410 , y=pending_y)
              pending_y += 20
        count +=1 
            