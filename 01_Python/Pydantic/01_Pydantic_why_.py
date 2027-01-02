



def insert_patient_data(name: str,age: int):
    if(type(name) == str)and (type(age) == int):
        if age < 0:
            raise ValueError('Age should not be negative')
        else:
            print(name)
            print(age)
            print('inserted in database')
    else:
        raise TypeError('Incorrect datatype')


def update_patient_data(name: str,age: int):
    if(type(name) == str)and (type(age) == int):
        print(name)
        print(age)
        print('updated in database')
    else:
        raise TypeError('Incorrect datatype')


insert_patient_data('noor',19)