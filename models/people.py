class People:
    def __init__(self, name:str, age:int, email:str):
        if age >= 1:
            self.age:int = age
            self.name:str = name 
            self.email:str = email
        else:
            raise ValueError("The required age should be higher than that")
        

    def __str__(self):
        return f"Name: {self.name}, {self.age} years old, email: {self.email}"
    
    def aniversary(self):
        self.age += 1

firstRegister = People("Eduardo", 19, "oedu2303@gmail.com")
secondRegister = People("Murilo", 20, "murilo@gmail.com") 
# thirdRegister = People("Gabriel", 0, "gabriel@gmail.com")


# print(firstRegister)

# firstRegister.aniversary()

# print(firstRegister)