
from sqlalchemy import * 
from .data_base_tables import taches_table  , engine
from .file import name
from .crud import insert_data



def return_data(query) :
    with engine.begin() as conn  : 
        result =     conn.execute(query).mappings().fetchall()
        return result if result else None
def select_all() :
    taches = select(taches_table)   
    return return_data(taches)
def create(name ) :
    names = [] 
    names.append({"name" : name })
    insert_data(taches_table , names)
# taches = [ { "name": "done the  tkinter interface"} ,{ "name" : "prepare to cme khrba9ta"}]
# print(insert_data(taches_table , taches))