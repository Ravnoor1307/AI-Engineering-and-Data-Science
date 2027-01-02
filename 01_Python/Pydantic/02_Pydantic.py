from pydantic import BaseModel,EmailStr,AnyUrl,Field
from typing import List,Dict,Optional,Annotated


class Patient(BaseModel):

    name : Annotated[str,Field(max_length=50,title='name of the patient',description='give the name of the patient in less that 50 chars',examples=['Noot','Sahil'])]
    email : EmailStr
    linked_in_url : AnyUrl
    age : int = Field(gt=0 ,lt=120)
    weight : Annotated[float,Field(gt=0,strict=True)]
    married : Annotated[bool,Field(default=None,description='the patient is married or not')]
    allergies : Annotated[Optional[List[str]] , Field(max_length=5,default=None)]
    contact_details : Dict[str,str]



def insert_patient_data(patient: Patient):
    print(patient.name)
    print(patient.email)
    print(patient.age)
    print(patient.allergies)
    print('inserted in database')



patient_info = {
    'name': 'noor',
    'email': 'noor@gmail.com',
    'linked_in_url': 'http://linkedin.com/5424',
    'age': 19,
    'weight': 70,
    'married': True,
    'contact_details': {
        'phone': '38923847722'
    }
}

patient1 = Patient(**patient_info)

insert_patient_data(patient1)