class student:
    def __init__(self,Id,name,Age,Course,Email):
        self.Id=Id
        self.name=name
        self.age=Age
        self.course=Course
        self.email=Email

if __name__ == '__main__':    
    obj=student(1,"sneha",20,"Data Engineering","snehasaini2@gmail.com")    
    print(obj)
