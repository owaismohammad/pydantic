from pydantic import BaseModel, EmailStr, Field, field_validator, AnyUrl
from typing import Annotated, List, Optional, Dict


class Patient(BaseModel):
    name: Annotated[str, Field(description='Enter the Name of a Person')]
    age: Annotated[int, Field(description = 'Enter the age of a persong', gt= 0, lt= 120)]
    email: EmailStr
    weight: Annotated[float, Field(gt=0, strict=True)]
    linkedin_url : AnyUrl
    married: bool = False
    allergies: Annotated[Optional[List[str]], Field(default = None, max_length=5, description = 'Give a list of your allergies', examples = ['pollen', 'dust', 'peanut'])]
    contact_details: Dict[str, str]
    
    @field_validator('email')
    @classmethod
    def email_validator(cls, value):
        valid_domains = ['hdfc.com', 'icici.com']
        
        domain = value.split('@')[-1]
        if domain not in valid_domains:
            raise ValueError('Not a valid domain')
        return value

    @field_validator('name')
    @classmethod
    def transform_name(cls, value):
        return value.upper()
    
    
patient_info = {
    'name': "owais",
    'age': 21,
    'weight': 49.9,
    'linkedin_url': 'http://abccom',
    'email': 'abc@hdfc.com',
    'married': True,
    'allergies': ['pollen', 'dust'],
    'contact_details': {
        'email': 'abc@gmail.com',
        'phone_no': "785843"
    }
}

patient1 = Patient(**patient_info)

print("{}".format(patient1))