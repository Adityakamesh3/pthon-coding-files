import random
import time
import matplotlib.pyplot as plt
import re
import csv


#this section is the section for object oriented programming

class Person:
   # this is the main class that stores the information of every person registered in the hospital
    def __init__(self, name, age, email, phone):
        self.name = name
        self.age = age
        self.email = email
        self.phone = phone


class Patient(Person):
    #this is the patient class that stores the records related to the patient . it is an subclass of patient
    def __init__(self, name, age, email, phone, weight, height):
        super().__init__(name, age, email, phone)
        self.weight = weight
        self.height = height
        #this super().__init__(name, age, email, phone)helps bridge the gap between the person class and the patient class

    def calculate_bmi(self):
        height_meters = self.height / 100
        bmi = self.weight / (height_meters ** 2)
        return round(bmi, 2)
     #bmi=weight(kg)/height in m^(2)
     #im rounding the bmi upto 2 decimal points to avoid the numbers to get messy

    def bmi_category(self):
        # im using the bmi from the calculate_bmi function
        bmi = self.calculate_bmi()
        if bmi < 18.5:
            return "Underweight range "
        elif 18.5 <= bmi <= 24.9:
            return "Healthy Weight Range "
        elif 25.0 <= bmi <= 29.9:
            return "Overweight range"
        elif 30.0 <= bmi <= 39.9:
            return "Obese range "
        else:
            return " Severely obese"
# this function categorises and analyses the bmi value and sorts them into their respective categories
# these values are from the nhs website https://www.nhs.uk/conditions/obesity/


def run_tests():
    print("testing process")

    # test 1 calculation  of calculate_bmi
    p1 = Patient("jack ", 25, "jack @email.com", "07123456789", 70, 175)
    # 70 / (1.75^2) = 22.857 which is rounded to 22.86
    assert round(p1.calculate_bmi(), 2) == 22.86, "bmi  calculation failed"

    # testing underweight category of bmi_category
    p_under = Patient("Aaron ", 20, "aaron45@gmail.com", "07123456789", 45, 170)
    # Note: added .lower() to match your lowercase strings in the assertion
    assert p_under.bmi_category().strip().lower() == "underweight range", "underweight test failed"
    # 45/(1.70^2)=15.57<18.5

    # testing healthy category of bmi_category
    p_normal = Patient("B", 20, "bob@gmail.com", "07123456789", 65, 170)
    assert p_normal.bmi_category().strip().lower() == "healthy weight range", "healthy test failed"
    # 65/(1.70^(2)=22.49 which is in between 18.5 and 24.9

    # testing low
    p_low = Patient("Edge1", 1, "dan@gmail.com", "07123456789", 7.0, 50)
    assert p_low.calculate_bmi() > 0, "low  BMI failed"
    # 7.0/(0.50^2)=28.0 which is greater than 29.9
    print("code passed all tests ")


# this section is now the validation of input section using regex
def valid_name():
    while True:
        #this while true keeps looping the code until a valid alphabet name is entered'
        name_input = input("Enter Full Name: ").strip()
        if re.match(r"^[A-Za-z]+ [A-Za-z]+$", name_input):
            return name_input
        else:
            print("Invalid name. Use 'First Last' format (letters only).")

       # lets breakdown the regex validation  ^[A-Za-z]+ [A-Za-z]+
        # [A-Za-z] basically checks whether the name inputted is either in capital letters or small letters . it rejects any other character apart from it




def valid_email():
    while True:
        email_input = input("Enter Email Address: ").strip()
        if re.fullmatch(r"^\S+@\S+\.\S+$", email_input):
            return email_input
        else:
            print("Invalid email format.")
        #This regex checks that the email is valid
        #^\S+@\S+\.\S+$ matches anytext + @ + anyText + .+ Extension




def valid_age():
    while True:
        age_input = input("Enter Age: ")
        if re.fullmatch(r"^\d+$", age_input):
            age_value = int(age_input)
            if 0 < age_value < 120:
                return age_value
        print("Invalid age (1-119).")
        # this regex checks that the age is valid '
        # /d indicates that the string must strictly be a number , + indicates that there must be 1 or more strings, $signifies end of string



def valid_weight():
    while True:
        weight_input = input("enter weight in kg   : ")
        if re.fullmatch(r"^\d+(\.\d+)?$", weight_input):
            weight_value = float(weight_input)
            if 7.0 <= weight_value <= 250.0:
                return weight_value
            else:
                print("please enter an valid weight in kg")
        else:
            print("Invalid weight (7.0-250.0).")

     # the weight must be between a certain number . an realistic value range is between 7- 250 . this check acts as an extra security check .


def valid_height():
    while True:
        height_input = input("Enter Height (cm): ")
        if re.fullmatch(r"^\d+$", height_input):
            height_value = int(height_input)
            if 50 <= height_value <= 250:
                return height_value
            else:
                print("Invalid height (50-250).")
        else:
            print("please re enter ur height ")
            #"^\d+$ ,\d +makes sure there is 1 or more numbers while^signifies start and $ signifies end


def valid_phone():
    while True:
        phone_input = input("Enter Phone Number: ")
        if re.match(r"^(\+44|0)7\d{9}$", phone_input):
            return phone_input
        else:
            print("Invalid Phone Number.")


#^(\+44|0): Starts with +44 or 0
# 7: Next digit must be 7
# \d{9}$: Followed by exactly 9 more digits until the end



# this is the heart rate simulator
def hr_simulation(patient):
        print("starting the heart simulation for the patient for a time limit of 30 seconds")
        heart_rates = []
        time_frame = []
        tachycardic_rates = []
        bradycardic_rates = []

        seconds = 0
        start_time = time.time()

        while time.time() - start_time < 30:
            heart_rate = random.randint(50, 220 - patient.age)
            heart_rates.append(heart_rate)
            seconds += 1# this count variable keeps incrementing after each second
            time_frame.append(seconds)

            print(f"Sec {seconds}: {heart_rate} BPM")
            if heart_rate < 60:
                print("Emergency Bradycardia ", heart_rate)
                bradycardic_rates.append(heart_rate)
                # bradycardia is an heart condition when the heart rate falls below a certain bpm

            elif heart_rate > 120:
                print(" Emergency Tachycardia ", heart_rate)
                tachycardic_rates.append(heart_rate)
            time.sleep(1)
            # tachycardia is a condition when the heart rate is above 120 bpm .

        print("these are ur heart rates", heart_rates)
        print("these are the seconds per heart rate", time_frame)
        print("these are tachycardic rates", tachycardic_rates)
        print("these are bradycardia rates", bradycardic_rates)
        plt.plot(time_frame, heart_rates, color='blue')
        plt.title(f"heart rate monitor: {patient.name} (BMI: {patient.bmi_category()})")
        plt.xlabel("Time (seconds)")
        plt.ylabel("Heart Rate (bpm)")
        plt.grid(True)
        plt.show()

        # this plt functions help plot and  label the graphs .

def save_to_file(all_patients, filename="hospital_records.csv"):
    #Writes all patient objects into a CSV file
    with open(filename, mode='w', newline='') as file: # the file is in write mode
        writer = csv.writer(file)
        writer.writerow(["Name", "Age", "Email", "Phone", "Weight", "Height"]) # we are creating an row that contains all the details of the person
        for p in all_patients:
            writer.writerow([p.name, p.age, p.email, p.phone, p.weight, p.height]) # we are extracting the data from the list of all_patients list
    print('all patients have been saved into patients.csv')

def load_from_file(filename="hospital_records.csv"):
    #Loads patients from CSV back into the program objects.
    patients = []
    try:
        with open(filename, mode='r') as file: # file is in read mode
            reader = csv.DictReader(file)
            for row in reader:
                p = Patient(row['Name'], int(row['Age']), row['Email'],
                            row['Phone'], float(row['Weight']), float(row['Height']))
                patients.append(p)
        print("all  patients have been loaded")
    except FileNotFoundError:
        print(" No previous records found. Starting fresh.")
    return patients


def display_patient_table(all_patients):
    #Displays patient records including the new BMI Status column.
    if not all_patients:
        print("\nNo records found.")
        return

    print(f"{'NAME':<20} {'AGE':<5} {'BMI':<8} {'STATUS':<20} {'EMAIL':<30}")

    for p in all_patients:
        print(f"{p.name:<20} {p.age:<5} {p.calculate_bmi():<8} {p.bmi_category():<20} {p.email:<30}")

# creating the main menu and finally using all the functions defined and compiling it together
def main():
    all_patients = load_from_file()

    while True:
        print("\nMenu ")
        print("1. Register New Patient")
        print("2. Run HR Monitor (Latest Patient)")
        print("3. View All Patient Records")
        print("4. Exit")
        print("5. Save Records")

        choice = input("Select an option: ")

        if choice == "1":
            name = valid_name()
            age = valid_age()
            email = valid_email()
            weight = valid_weight()
            height = valid_height()
            phone = valid_phone()

            new_patient = Patient(name, age, email, phone, weight, height)
            all_patients.append(new_patient)
            print(f"New Patient Registered: {new_patient.name}")

        elif choice == "2":
            if len(all_patients) < 1:
                print("Please register a patient first")
            else:
                hr_simulation(all_patients[-1])

        elif choice == '3':
            display_patient_table(all_patients)

        elif choice == '4':
            print("Closing system...")
            break

        elif choice == '5':
            save_to_file(all_patients)

        else:
            print("Invalid choice.")


if __name__ == "__main__":
    # We run the tests first so you can see the results before the menu appears
    run_tests()
    main()



