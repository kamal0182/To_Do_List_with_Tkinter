from .touches_functions import select_all
import tkinter as tk
from tkinter.ttk import *
def drag_start(event) :
   Widget = event.widget
   Widget.start_x = event.x
   Widget.start_y = event.y
def drag_motion(event) :
   Widget = event.widget
   x = Widget.winfo_x() - Widget.start_x  + event.x
   y = Widget.winfo_y() - Widget.start_y  + event.y
   Widget.place(x=x, y=y)
   print(event.y  , Widget.start_x , Widget.winfo_x())
def show_frame_with_user_taches(root) :
    all_taches = list(select_all())
    count = 1 
    columns = 2
    ys = 235
    rows = 7
    mytasks = tk.Label(root,text="my Tasks : ") 
    mytasks.place(x=1,y=190)
    header = tk.Label(root, text= "______________________________________________________________________________________________________")
    header.place(x=1 ,y= 210)
    for i in all_taches :
        print(i)
        label = tk.Label(
            root,
            text=f"{count} : {i.name}",
            
            # borderwidth=5,  # Set the border width (in pixels)
            # relief="solid", # Set the border style (e.g., "solid", "raised", "sunken", "ridge", "groove")
            # padx=10,        # Add horizontal padding between text and border
            # pady=10         # Add vertical padding between text and border
        )
        
        label.place(x=columns , y=ys)
        label.bind("<Button-1>" , drag_start)
        label.bind("<B1-Motion>" , drag_motion)
        columns+= 120
        count +=1 
        print(columns)
        if columns > 420 :
            columns = 0 
            ys += 45