from tkinter import  * 
import tkinter as tk
from tkinter import ttk
from .show_frame_with_tache_data import show_frame_with_user_taches
from .touches_functions import select_all
from functools import partial
from .touches_functions import create
from tkinter.ttk import *
x_labels = []
def add_labels_postion (x) :
   # label = ;abel_name.winfo_x()
   x_labels.append(x) 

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
   # add_labels_postion()
   print(x_labels)
root =Tk( baseName="todolist", useTk=1)
frame = Frame(root)
name1= tk.StringVar()
input_name = tk.Entry(root,textvariable=name1 , font=('calibre',10,'normal'))
Label_name = tk.Label(root , text="name : " )
to_do = tk.Label(root, text="To do" ,font=("Arial", 16, "bold") ,
                 foreground="blue" , bg="lightgray",width=14)
doing = tk.Label(root, text="Doing" ,font=("Arial", 16, "bold") ,
                 foreground="blue" , bg="lightgray" ,width=14)
done = tk.Label (root , text="done " , font=("Arial", 16, "bold") ,
                 foreground="blue" , bg="lightgray"  ,width=14 )

# to_do.grid(row=0 , column=0 , pady= 10 ,sticky="nsew" )
to_do.place(x=0 , y = 0)
add_labels_postion(0)
# doing.grid(row=0 , column=1 , padx=20 ,sticky="nsew" ,pady=10)
doing.place(x=200 , y = 0)
add_labels_postion(200)

done.place(x=400 , y = 0)
add_labels_postion(400)
def add_a_task() :
   name = input_name.get()
   create(name)
   name1.set("")
   show_frame_with_user_taches

submit = Button(root , text="sunbmit"  , command=lambda: add_a_task())
input_name.grid(row=4,column=1) 
input_name.place(x= 20,  y = 170)
add_labels_postion(input_name)
Label_name.place(x=6,  y = 170)
add_labels_postion(Label_name)
submit.place(x=170 , y=168) 
add_labels_postion(submit)
show_frame_with_user_taches(root)
root.geometry('600x400')
root.mainloop()
