from pydantic import BaseModel,EmailStr,AnyUrl,Field,field_validator,model_validator,computed_field
from typing import List,Dict,Optional,Annotated


class Patient(BaseModel):

    name : str
    email : EmailStr
    linked_in_url : AnyUrl
    age : int
    weight : float
    height : float
    married : bool
    allergies : List[str]
    contact_details : Dict[str,str]

    @computed_field
    @property
    def bmi(self) -> float:
        bmi = round(self.weight/(self.height**2),2)
        return bmi

def insert_patient_data(patient: Patient):
    print(patient.name)
    print(patient.email)
    print(patient.age)
    print(patient.allergies)
    print(patient.bmi)
    print('inserted in database')



patient_info = {
    'name': 'noor',
    'email': 'noor@hdfc.com',
    'linked_in_url': 'http://linkedin.com/5424',
    'age': '19',
    'weight': 70,
    'height': 1.72,
    'married': True,
    'allergies': ['pollen', 'dust'],
    'contact_details': {
        'phone': '38923847722'
    }
}

patient1 = Patient(**patient_info)

insert_patient_data(patient1)