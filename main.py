from fastapi import FastAPI, Query, HTTPException
import json
from pydantic import BaseModel

app = FastAPI()

def load_data():
    try:
        with open('patients.json', 'r') as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}

class Patient(BaseModel):
    id: str
    name: str
    age: int
    gender: str
    height: float
    weight: float
    bmi: float  

    def calculate_bmi(self):
        self.bmi = self.weight / (self.height ** 2)
        if self.bmi < 18.5:
            return "Underweight"
        elif 18.5 <= self.bmi < 25:
            return "Normal weight"
        elif 25 <= self.bmi < 30:
            return "Overweight"
        else:
            return "Obesity"

@app.get("/")
def hello():
    return {"message": "hello"}

@app.get("/about")
def about():
    return {"message": "happy to manage your records"}

@app.get("/view")
def view():
    return load_data()

@app.get("/view/{patient_id}")
def view_detail(patient_id: str):
    data = load_data()
    if patient_id in data:
        return data[patient_id]
    return {"error": "user not found sorry"}

@app.get('/sort')
def sort(sort_by: str = Query(..., description="sort the data on the basis of height and weight"),
         order: str = Query("asc", description="sort the data in ascending order")):
    valid_sort = ["height", "weight", "bmi"]
    if sort_by not in valid_sort:
        raise HTTPException(status_code=400, detail=f"Invalid sort field. Use: {valid_sort}")
    
    valid_order = ["asc", "desc"]
    if order not in valid_order:
        raise HTTPException(status_code=400, detail=f"Invalid order. Use: {valid_order}")
    
    data = load_data()
    sorted_data = sorted(data.values(), key=lambda x: x.get(sort_by, 0), reverse=(order == "desc"))
    return sorted_data 

@app.post("/add_patient")
def add_patient(patient: Patient):
    data = load_data()
    if patient.id in data:
        raise HTTPException(status_code=400, detail="Patient already exists")
    
    data[patient.id] = patient.model_dump()
    with open('patients.json', 'w') as f:
        json.dump(data, f, indent=4)
    return {"message": "Patient added successfully"}