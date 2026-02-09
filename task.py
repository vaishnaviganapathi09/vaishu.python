#task 1
class User:
    def __init__(self,name,email):
        self.name=name
        self.email=email
    def login(self):
        print(f"{self.name} login successful ")

 #task 2
class Patient (User):   
    def __init__(self,name,email,health_id):
        super().__init__(name,email)
        self.__health_id=health_id
    def get_health_id(self):
            return self.__health_id
    def set__health_id(self,new_id):
            if  new_id:
                self.new_id=new_id
                print("health id updated successfully")
            else:    

                print("Invalid health id")

class Doctor(User):
    def __init__(self,name,email,specification):
        super().__init__(name,email)
        self.specification=specification
    def __str__(self):
        return F"Dr.{self.name} - {self.specification}"
#task 3   
from abc import ABC,abstractmethod 
class Consultation(ABC):
    @abstractmethod
    def prescribe(self):
        pass    
class GeneralCheckup(Consultation):
    def prescribe(self):
        print("general checkup: take vitamins and take some rest")
class SpecialistSurgery(Consultation):
    def prescribe(self):
            print("specialist surgery: surgery procedure is advised")
#task 4
#patient input
print("ENTER PATIENT DETAILS")
Pname=input("enter your name:")
Pemail=input("enter your email:")
Phealth_id=input("enter your health id:")
p=Patient(Pname,Pemail,Phealth_id)


p.login()
print("Patient Health ID: " ,p.get_health_id())


new_id = input("Enter new Health ID to update: ")
p.set__health_id(new_id)


#doctor input
print("ENTER DOCTOR DETAILS")
Dname=input("enter doctor name:")
Demail=input("enter doctor email:")
Dspecialist=input("enter doctor specification:")
d=Doctor(Dname,Demail,Dspecialist)

d.login()

Consultation=[GeneralCheckup(), SpecialistSurgery()]      
for consult in Consultation:
    consult.prescribe()


     
       
           


