from typing import Literal
from fastapi import FastAPI
app = FastAPI()
from pydantic import BaseModel
class Patient(BaseModel):       
    age:int
    medicine:str
    allergies:list[str]
    emergency:list[str]
    conditions:list[str]
    current_medicines:list[str]
    pregnant:Literal["no", "yes", "unknown"]
@app.get("/health")
def health():
    return{"message": "Health check passed"}
def check_allergies(medicine: str, allergies: list[str]):
    return medicine in allergies
def check_current_medicines(medicine: str, current: list[str]):
    return medicine in current
def check_conditions(conditions: list[str], medicine: str):
        return len(conditions)>0
def check_pregnancy(pregnant: str):
    return pregnant in ["yes", "unknown"]
@app.post("/check")
def check(patient: Patient):
    if patient.emergency:
        return{
            "level":"red",
            "action":"seek immediate medical attention"
            } 
    medicine = patient.medicine.strip().lower()
    allergies=[a.strip().lower() for a in patient.allergies]  
    current=[m.strip().lower() for m in patient.current_medicines]
    conditions=[c.strip().lower() for c in patient.conditions]
    pregnant= patient.pregnant.strip().lower()
    if not medicine:
        return {
        "level": "unknown",
        "reasons": ["Medicine name is missing"],
        "action": "Please provide a medicine name"
    }
    if check_allergies(medicine, allergies):
        return {
            "level": "red",
            "medicine": patient.medicine,
            "reasons": ["Medicine matches an allergy entry"],
            "action": "Contact a doctor or pharmacist before taking it"
    }
    if check_current_medicines(medicine, current):                                                        
        return{
         "level": "orange",
         "medicine": patient.medicine,
         "reasons": ["This medicine is already in your current medicines list"],
         "action": "Check with a pharmacist before making any changes"
    }  
    if check_conditions(conditions, medicine):
        return{
         "level":"orange",
         "medicine":patient.medicine,
         "reasons":["Existing health conditions require additional review"],
         "action":"consult a doctor or pharmacist"
        }
    if check_pregnancy(pregnant):
        return{
          "level":"orange",
          "medicine":patient.medicine,
          "reasons":["pregnancy status requires additional review"],
          "action":"consult a doctor or pharmacist"
        }
    return {
        "level": "unknown",
        "medicine": patient.medicine,
        "reasons": ["Medicine safety has not been verified"],
        "action": "Consult a doctor or pharmacist"
    }
        
        