import sys  #exit program when the disease does not match
import random #provide random number when use with token or something else
import time #provide time lilke i use it when i want to stop program for 2 or 3 second
Doctor_Fee = 2200 #its doctor fee which included in the final bill
pin = 213 #pin is not given as evrybody has different pin
def receptionist(): #its the starting of the program like program started with the salam
    print("Assalamualykum")
receptionist()

class Hospital: #its the main class in which hospital name and location is stored
    def __init__(self , Hname , Hlocation):  #Hname means Hospital name
        self.Hname = Hname
        self.Hlocation = Hlocation
a = Hospital("\nCity Hospital\n","Karachi")
print(a.Hname , a.Hlocation )    

while True:
    try: #i use it for error handling like somone enter wrong gender or something else so the program does not crash not gives error
        gender = input("Enter Gender(Male/Female): ")
        if gender.lower() not in ["male" , "female"]:
          raise ValueError ("Enter Gender Is Wrong Choose Either Male Or Female")
       
        if gender.lower() == "male":
            class MDoctor(Hospital):
             def __init__(self , Dname , Dage):
              self.Dname = Dname
              self.Dage = Dage
              print("\nMale Staff")
            b = MDoctor("Dr.Ahmed Farooqi","\n38")
            print(b.Dname , b.Dage) 

        else:
            gender.lower() == "female"
            class FDoctor(Hospital):
                  def __init__(self, Fname, Fage):
                   self.Fname = Fname
                   self.Fage = Fage
                   print("\nFemale Staff")
            c = FDoctor("Dr.Sara" , "\n36") 
            print(c.Fname , c.Fage , )
        break    
    except ValueError as e:
      print(e)    

class Patient:  
    def __init__(self):
        self.Pname = ""
        self.Page = 0
    def Pinfo(self):
        self.Pname = input("\nEnter Patient Name: ")
        self.Page = input("\nEnter Pateint Age: ")
    def displayinfo(self):
        print(f"\nThe Name Of Patient Is: {self.Pname}")          
        print(f"\nThe Age Of Patient Is: {self.Page}")                      
d = Patient()
d.Pinfo()
d.displayinfo()

def token():
    tokenno = random.randint(188,234)
    print(f"Your Token Number Is: {tokenno}")
token()

print("Wait For Few Seconds")


def go():
    roomno = random.randint(52,97)
    print(f"Go To The Room: {roomno} To Meet The Doctor")
time.sleep(3)
go()    

time.sleep(2)

def disease():
   diseasename = input("Enter Your Disease: ")
   if(diseasename == "Fever" or diseasename == "fever"):
        print('''
              "It looks like you might have a viral infection.
               Get plenty of rest, drink lots of fluids,
               and take paracetamol if the fever is high.
               If it does not improve in 2 to 3 days
               or you develop other symptoms like a sore throat,
               cough, or body aches, come back for a follow-up check."             
              ''')
   elif(diseasename == "Cold And Cough" or diseasename == "cold and cough"):
        print('''
              "This is usually a common viral infection that happens
               especially during seasonal changes.Drinking warm fluids
               taking steam inhalation, and avoiding cold foods will help.
               If needed, I can prescribe some cough syrup or allergy medicine,
               But if your cough worsens or you develop a fever, do come back to see me."
             ''')   
   elif(diseasename == "Diarrhea" or diseasename == "diarrhea"):
        print('''
              "The most important thing with diarrhea is to stay hydrated.
               Drink oral rehydration salts (ORS), eat light and bland food
               like khichdi or porridge, and avoid spicy or oily foods.
               If you notice blood in your stool or have a high fever,
               come back immediately as you might need antibiotics."   
              ''')   
   elif(diseasename == "Diabetes" or diseasename == "diabetes"):
        print('''
              "It’s important to keep your blood sugar under control.
               Improve your diet by cutting down on sweets and refined carbs,
               and start light daily exercise. If your sugar levels remain high
               medication might be necessary. I will prepare a proper diabetes
               management plan for you."
              ''') 
   elif(diseasename == "High Blood Pressure" or  diseasename == "high blood pressure"):
        print('''
              "High blood pressure needs serious attention.
               Reduce your salt intake, manage stress,
               and check your blood pressure regularly at home. 
              If it stays high repeatedly, I will prescribe some 
              mild blood pressure medication. Along with that, 
              make sure to exercise regularly and get proper sleep."             
              ''')  
   else:
        print("\nGo To The Specilist Doctor")
        sys.exit()
disease()

time.sleep(2)

print("\nThese Are The Medicines Buy Them From The The Medical Store")

time.sleep(4)

def medical():
    print("\nMediacal:")
    print("\n\tGive Me Your Slip")
    print("\n\tThese Are The Medicine Pay The Bill To The Billing Counter")
    medical_bill = random.randint(3000,6400)
    print(f"\n\tYour Medicines Bill Is: {medical_bill}")
    return medical_bill


def bill(medical_bill):
    time.sleep(6)
    print("\nBilling Counter:")
    print("\n\tGive Me Your Medical Slip")
    print("\n\t1. Cash")
    print("\n\t2. Card")
    choice = input("\n\tEnter Your Choice (1 - 2): ")    
    total = Doctor_Fee + medical_bill
    if(choice == "1"):
        time.sleep(3)
        print(f"\n\tYour Bill Is: {Doctor_Fee + medical_bill} ")
        print("This Is Your Reciept")
    else:
        time.sleep(3)
        pin = input("\n\tEnter Your Pin: ")
        time.sleep(2)
        print(f"\n\tYour Bill Is: {Doctor_Fee + medical_bill} ")
        print("This Is Your Reciept")
bill(medical()) 

time.sleep(2.4)
print("Thank You!\n May Allah Grant You Health")