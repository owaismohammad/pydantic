from pydantic import BaseModel

class Patient(BaseModel):
    name : str
    age : int
    
patient_info  = {'name':'owais' , 'age': 21}

patient1 = Patient(**patient_info)

def inser_patient_info(patient: Patient):
    print(patient.name)
    print(patient.age)
    
inser_patient_info(patient1)