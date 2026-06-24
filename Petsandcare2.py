class Hospital1:
    def __init__(self, hospitalname, pets, treatedpets):
        self.hospitalname = hospitalname      # private attribute
        self.pets  = pets   
        self.__treatedpets = treatedpets    # private attribute

    def info(self):                 # same method name as Football
        print(f"Hospital Name: {self.hospitalname}, Pets: {self.pets}, Treated Pets: {self.__treatedpets}")

    def get_treatedpets(self):            # getter — read private data
        return self.__treatedpets

    def set_treatedpets(self, new_amount):
        if new_amount >= 0:
            self.__treatedpets = new_amount
            print(f"Score updated to {self.__treatedpets}")
        else:
            print("Score cannot be negative.")


class Hospital2:
    def __init__(self, hospitalname, pets, treatedpets):
        self.hospitalname = hospitalname      
        self.pets  = pets   
        self.__treatedpets = treatedpets   

    def info(self):                 # same name, different output
        print(f"Hospital Name: {self.hospitalname}, Pets: {self.pets}, Treated Pets: {self.__treatedpets}")

    def get_treatedpets(self):
        return self.__treatedpets

    def set_treatedpets(self, new_amount):
        if new_amount >= 0:
            self.__treatedpets = new_amount
            print(f"Score updated to {self.__treatedpets}")
        else:
            print("Score cannot be negative.")

h1input = input("Enter a hospital name\n: ")
h2input = input("Enter second hospital name: ")

h1  = Hospital1(h1input,  0, 0)
h2 = Hospital2(h2input, 0, 0)

while True:
    print("\n1. Set Hospital 1 Pets  2. Set Hospital 2 Pets  3. Set Hospital 1 Treated pets  4. Set Hospital 2 Treated pets 5. Display Info")
    choices = input("Enter your choice: ")

    if choices == "1":
        petnum = int(input("Enter a number for pets: "))
        h1.pets = petnum
    
    elif choices == "2":
        petnum = int(input("Enter a number for pets: "))
        h2.pets = petnum
    
    elif choices == "3":
        petnum = int(input("Enter a number for treated pets: "))
        h1.set_treatedpets(petnum)
    
    elif choices == "4":
        petnum = int(input("Enter a number for treated pets: "))
        h2.set_treatedpets(petnum)
   
    elif choices == "5":
        for information in (h1, h2):
            information.info()
            print()
    
    else:
        print("Invalid choice. Enter 1, 2, 3, 4 or 5.")