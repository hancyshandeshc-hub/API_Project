from fastapi import FastAPI, Path, HTTPException, Query
import json
app=FastAPI()
#Helper function to load the data
def load_data():
    with open("patients.json","r") as f:
        data=json.load(f)
    return data 

@app.get("/")
def hello():
    return{'message':'Patient Management System API'}

@app.get("/about")
def about():
    return{'about':'A fully functional API to manage your patients records'}

#Endpoint to view all the patients data
@app.get("/view")
def view():
    data=load_data()

    return data  

#Endpoint to view or retrieve the data of a particular patient
@app.get("/patients/{patient_id}")
def view_patient(patient_id: str=Path(...,description='ID of the Patient in the DB',example='P001')):
    data=load_data()
    if patient_id in data:
        return data[patient_id]
    raise HTTPException(status_code=404,detail='patient not found')

@app.get("/sort")
def sort(sort_by:str=Query(...,description='sort on the basis of height, weight or bmi'),order: str=Query('asc',description='sort in ascending or descending order')):
    valid_fields=['height','weight','bmi']
    if sort_by not in valid_fields:
        raise HTTPException(status_code=400,detail='Invalid Field. Select from {valid_fields}')
    if order not in ['asc','dsc']:
        raise HTTPException(status_code=400,detail='Invalid Field. Select asc or dsc')
    data=load_data()
    sort_order=True if order=='dsc' else False 
    sorted_data=sorted(data.values(),key=lambda x:x.get(sort_by,0),reverse=sort_order)
    return sorted_data

       


