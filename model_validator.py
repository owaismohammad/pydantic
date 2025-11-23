from pydantic import BaseModel, EmailStr, model_validator
from typing import List, Optional, Dict

class Patient(BaseModel):
    
    name: str
    age: int
    email: EmailStr
    weight: float
    married: bool
    allergies: List[str]
    contact_details: Dict[str, str]
    
    @model_validator(mode = 'after')
    def validate_emergency_contact(cls, model):
        if model.age>60 and 'emergency_contact' not in model.contact_details:
            raise ValueError('Patients greater than 60 must have an emegency contact no')
        return model
    
    
patient_info = {
    'name': "owais",
    'age': 70,
    'weight': 49.9,
    'email': 'abc@hdfc.com',
    'married': True,
    'allergies': ['pollen', 'dust'],
    'contact_details': {
        'email': 'abc@gmail.com',
        'phone_no': "785843",
    }
}

patient = Patient(**patient_info)
print(patient)