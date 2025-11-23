from pydantic import BaseModel, AnyUrl, EmailStr, Field
from typing import List, Dict, Optional, Annotated

class Patient(BaseModel):
    name: str = Field(max_length=50)
    age: int = Field(gt = 0, lt= 120)
    weight: Annotated[float, Field(gt=0, strict=True)]
    linkedin_url : AnyUrl
    email: Optional[EmailStr] = None
    married: bool = False
    allergies: Annotated[Optional[List[str]], Field(default = None, max_length=5, description = 'Give a list of your allergies', examples = ['pollen', 'dust', 'peanut'])]
    contact_details: Dict[str, str]
    

patient_info = {
    'name': "owais",
    'age': 21,
    'weight': 49.9,
    'linkedin_url': 'http://abccom',
    'email': 'abc@gmail.com',
    'married': True,
    'allergies': ['pollen', 'dust'],
    'contact_details': {
        'email': 'abc@gmail.com',
        'phone_no': "785843"
    }
    
}

patient1 = Patient(**patient_info)
print(patient1)
def update_patient_infor(patient: Patient):
    print(patient.name)
    print(patient.age)
    print(patient.married)
    print("updated")
    
update_patient_infor(patient1)