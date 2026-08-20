from faker import Faker
fake = Faker('pl_PL')

def generatorOfName ():
    return fake.name()

def generatorOfEmail ():

    return fake.email()

def generatorOfPhoneNumber ():
 
 
    return fake.phone_number()

def generatorOfJob ():
 
    return fake.job()

def generatorOfAddress ():

    return fake.address()