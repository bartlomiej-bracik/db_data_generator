from faker import Faker
fake = Faker('pl_PL')
def generatorOfName (i:int):
    generatedValue = []
    for i0 in range(i):
        generatedValue.append(fake.name())
    return generatedValue

def generatorOfEmail (i:int):
    generatedValue = []
    for i0 in range(i):
        generatedValue.append(fake.email())
    return generatedValue

def generatorOfPhoneNumber (i:int):
    generatedValue = []
    for i0 in range(i):
        generatedValue.append(fake.phone_number())
    return generatedValue

def generatorOfJob (i:int):
    generatedValue = []
    for i0 in range(i):
        generatedValue.append(fake.job())
    return generatedValue

def generatorOfAddress (i:int):
    generatedValue = []
    for i0 in range(i):
        generatedValue.append(fake.address())
    return generatedValue