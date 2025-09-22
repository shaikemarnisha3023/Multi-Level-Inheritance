class mother():
  def __init__(self,name,age,salary):
    self.name=name
    self.age=age
    self.salary=salary
class daughter1(mother):
  def __init__(self,name,age,salary):
    self.name=name
    self.age=age
    self.salary=salary
class daughter2(daughter1):
  def __init__(self,name,age,salary):
    self.name=name
    self.age=age
    self.salary=salary
daug1=mother("Alekhya",36,10000)
daug2=daughter1("Marnisha",20,20000)
print(daug1.age)
print(daug2.age)
