from pydantic import BaseModel, EmailStr, computed_field, Field
from typing import Annotated, List, Dict


class Patient(BaseModel):
    name: str
    age: int
    email: EmailStr
    height: Annotated[float, Field(gt = 0 , description = 'Enter your height in meters')]
    weight: float
    married: bool
    allergies: List[str]
    contact_details: Dict[str, str]
    
    @computed_field
    @property
    def bmi(self) -> float:
        bmi = round(self.weight / self.height**2, 2)
        return bmi
        
        
        
    
patient_info = {
    'name': "owais",
    'age': 70,
    'weight': 49.9,
    'email': 'abc@hdfc.com',
    'height': 1.72,
    'married': True,
    'allergies': ['pollen', 'dust'],
    'contact_details': {
        'email': 'abc@gmail.com',
        'phone_no': "785843",
    }
}

patient = Patient(**patient_info)
print(patient)