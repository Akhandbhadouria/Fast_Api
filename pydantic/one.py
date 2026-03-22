from pydantic import BaseModel

class Patient(BaseModel):
    name:str
    age:int

def insert_patient(patient:Patient):
    print(patient.name)
    print(patient.age)

person1=Patient(name="John Doe",age=30)
insert_patient(person1)
