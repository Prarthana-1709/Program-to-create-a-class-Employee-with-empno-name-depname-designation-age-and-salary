class Employee:
    def __init__(self,empno,name,depname,designation,age,salary):
        self.empno=empno
        self.name=name
        self.depname=depname
        self.designation=designation
        self.age=age
        self.salary=salary

    def display(self):
        print("Emp no :",self.empno)
        print("Name :",self.name)
        print("Dep name :",self.depname)
        print("Designation  :", self.designation)
        print("Age :",self.age)
        print("Salary :",self.salary)

emp_list=[]
n=int(input("enter the number of employees"))

for i in range(n): 
    print("\nEnter details of employee", i+1) 
    empno = int(input("Emp No: ")) 
    name = input("Name: ") 
    depname = input("Department: ") 
    designation = input("Designation: ") 
    age = int(input("Age: ")) 
    salary = float(input("Salary: ")) 

    e=Employee(empno,name,depname,designation,age,salary)
    emp_list.append(e)

search_id=int(input("enter the emp no to search"))
found=False
print("\n Employee details")
for emp in emp_list:
    if emp.empno==search_id:
        emp.display()
        found=True
        break
if not found:
    print("no employee found")
