from pydantic import BaseModel,EmailStr,AnyUrl,Field,field_validator,model_validator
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


    @model_validator(mode='after')
    def validate_emergency_contact(cls,model):
        if model.age > 60 and 'emergency' not in model.contact_details:
            raise ValueError('patients older that 60 should have emergency contact in their contact details')
        else:
            return model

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