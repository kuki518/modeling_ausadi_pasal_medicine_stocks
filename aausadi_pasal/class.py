class Student:
    
    def __init__(self, name, maths, science, english):
        self.name = name
        self.maths = maths
        self.science = science
        self.english = english

    def get_lname(self):
        return self.name.split()[-1]

    def get_average(self):
        return (self.maths + self.science + self.english) / 3
    
    def add_grades(self):
        return(self.maths + self.science + self.english)
    
    def get_fname(self):
        return self.name.split()[:1:]

# object creation
s1 = Student("Harry Potter", 80, 80, 80)

print(s1.get_lname())   
print(s1.get_average()) 
print(s1.add_grades())
print(s1.get_fname())