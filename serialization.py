from pydantic import BaseModel, field_validator
from typing import List , Dict



class Address(BaseModel):
    city: str
    state: str
    pin : int
    
class Patient(BaseModel):
    name: str
    age: int
    gender: str
    address: Address
    
    @field_validator('gender')
    @classmethod
    def upper(cls, model):
        b = model.upper()
        return b
    
address_dict = {'city':'Lucknow',
                'state': 'Uttar Pradesh',
                'pin': 110025}

address = Address(**address_dict)
patient_info = {'name': 'owais',
                'age': 21,
                'gender': 'M',
                'address': address
                }

patient = Patient(**patient_info)
print(patient)

temp = patient.model_dump() # or can also use .model_dump_json()
print(type(temp))