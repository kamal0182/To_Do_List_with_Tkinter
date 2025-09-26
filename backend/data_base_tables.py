from sqlalchemy import create_engine , MetaData, Table, Column, Integer , String, ForeignKey , DECIMAL ,Text , func  , DateTime , CheckConstraint
                
try  : 
    engine = create_engine('postgresql://postgres:kamal1234@localhost:5432/todolist')
    print("connected Succes")
except ValueError : 
    print(ValueError)
metadata = MetaData()
enum_status = {"ACTIVE": "active" , "INACTIVE" :"inactive" , "PENDING" : "pending"}

taches_table= Table(
    "taches" , metadata,
    Column("id", Integer , primary_key=True ) ,
    Column("name", String ) ,
    Column("status" ,String ,  default=enum_status["INACTIVE"])
)
metadata.create_all(engine)
