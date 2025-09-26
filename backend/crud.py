from sqlalchemy import * 
from .data_base_tables import taches_table  , engine
from .file import name
def insert_data(table_name , data : list) -> str :
    data = insert(table_name).values(data)
    excute_query(data)
    return "inserted Succefully"
def delete(table_name  , id : int) -> str:
    print(table_name , id)
    stmt = delete(table_name).where(table_name.c.id == id)
    return "deleted succesfully"
def update_table(table_name , id ,  value): 
        print(taches_table , id , value)
        query = update(table_name).where(table_name.c.id == id)
        query = query.values(status=value)
        excute_query(query)
        return "updated succefully"
def excute_query(query) :
    with engine.begin() as conn : 
        result =  conn.execute(query)
update_table(taches_table , 6 , "kamal"  )


