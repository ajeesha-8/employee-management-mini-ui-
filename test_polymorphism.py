from employee import Employee
from developer import Developer
from manager import Manager
Employees=[
    Employee(101,"John","john@example.com"),
    Developer(102,"peter","peter@example.com","python"),
    Manager(103,"David","david@example.com",5)
]
for employee in Employees:
    print(employee.display_details())