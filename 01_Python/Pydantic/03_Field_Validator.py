from pydantic import BaseModel,EmailStr,AnyUrl,Field,field_validator
from typing import List,Dict,Optional,Annotated


class Patient(BaseModel):

    name : str
    email : EmailStr
    linked_in_url : AnyUrl
    age : int
    weight : float
    married : bool
    allergies : List[str]
    contact_details : Dict[str,str]

    @field_validator('email')
    @classmethod
    def email_validator(cls,value):
        valid_domains = ['hdfc.com','icici.com']
        domain_name = value.split('@')[1]
        if(domain_name not in valid_domains):
            raise ValueError('not a valid domain')
        else:
            return value

    @field_validator('name')
    @classmethod
    def transform_name(cls,value):
        return value.upper()


    @field_validator('age',mode='after')
    @classmethod
    def validate_age(cls,value):
        if 0 < value < 100:
            return value
        else:
            raise ValueError('age should be between 0 and 100')


def insert_patient_data(patient: Patient):
    print(patient.name)
    print(patient.email)
    print(patient.age)
    print(patient.allergies)
    print('inserted in database')



patient_info = {
    'name': 'noor',
    'email': 'noor@hdfc.com',
    'linked_in_url': 'http://linkedin.com/5424',
    'age': '19',
    'weight': 70,
    'married': True,
    'allergies': ['pollen', 'dust'],
    'contact_details': {
        'phone': '38923847722'
    }
}

patient1 = Patient(**patient_info)

insert_patient_data(patient1)