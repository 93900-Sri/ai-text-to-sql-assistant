print("seed script started....")
from database import SessionLocal
from models import Department,Employee,Salary

from datetime import date
from decimal import Decimal

db=SessionLocal()

try:
    python_dept=Department(name="Python Development")
    hr_dept=Department(name="Human Resources")
    finance_dept=Department(name="Finance")
    db.add_all([python_dept,hr_dept,finance_dept])
    db.flush()

    emp1=Employee(name="Srikanth",department_id=python_dept.id)
    emp2=Employee(name="sagar",department_id=python_dept.id)
    emp3=Employee(name="krishna",department_id=hr_dept.id)
    emp4=Employee(name="vishal",department_id=finance_dept.id)

    db.add_all([emp1,emp2,emp3,emp4])
    db.flush()

    salaries=[
        Salary(employee_id=emp1.id,amount=Decimal("50000.00"),payment_date=date(2026,1,1)),
        Salary(employee_id=emp2.id,amount=Decimal("40000.00"),payment_date=date(2026,1,1)),
        Salary(employee_id=emp3.id,amount=Decimal("35000.00"),payment_date=date(2026,1,1)),
        Salary(employee_id=emp4.id,amount=Decimal("60000.00"),payment_date=date(2026,1,1))]
    db.add_all(salaries)
    db.commit()
    print("Seed data inserted successfully")

except Exception as e:
    db.rollback()
    print("Error:",e)

finally:
    db.close()
    


