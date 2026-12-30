class car:
    student=0
    feel='deppressed'
    def __init__(self,a,b,c):
        self.a=a
        self.b=b
        self.c=c
        car.student+=1
    def ex1(self):
        self.a,self.b,self.c=self.c,self.a,self.b
        print(f"a={self.a}, b={self.b}, c={self.c}")
    def add(self):
        print(self.a+self.b)
        print(self.c+self.a)
    def ex2(self):
        self.a,self.b,self.c=self.c,self.a,self.b
        print(f"a={self.a}, b={self.b}, c={self.c}")
c1=car(1,2,3)
c2=car(4,5,6)
c3=car(7,8,9) 
c4=car(1,1,1)  
print(car.student)
