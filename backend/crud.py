from sqlalchemy import * 
from .data_base_tables import taches_table  , engine
from .file import name
def insert_data(table_name , data : list) -> str :
    data = insert(table_name).values(data)
    excute_query(data)
    return "inserted Succefully"
def delete(table_name  , id : int) -> str:
    stmt = delete(table_name).where(table_name.c.id == id)
    return "deleted succesfully"
def update(table_name,id ,  value)->str: 
        update(table_name).where(table_name.c.id == id).values(
             name=value)
        return "updated succefully"
def excute_query(query) :
    with engine.begin() as conn  : 
        result =  conn.execute(query)

