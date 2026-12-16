from sqlalchemy import Integer,String,ForeignKey,Date,Numeric
from sqlalchemy.orm import Mapped,mapped_column,relationship

from database import Base

class Department(Base):
    __tablename__="departments"
    id:Mapped[int]=mapped_column(Integer,primary_key=True,index=True)
    name:Mapped[str]=mapped_column(String(100),unique=True,nullable=False)
    employees:Mapped[list["Employee"]]=relationship(back_populates="department")

class Employee(Base):
    __tablename__="employees"
    id:Mapped[int]=mapped_column(Integer,primary_key=True,index=True)
    name:Mapped[str]=mapped_column(String(100),nullable=False)
    department_id:Mapped[int]=mapped_column(ForeignKey("departments.id"),nullable=False)

    department:Mapped["Department"]=relationship(back_populates="employees")

    salaries:Mapped[list["Salary"]]=relationship(back_populates="employee")

class Salary(Base):
    __tablename__="salaries"
    id:Mapped[int]=mapped_column(Integer,primary_key=True,index=True)
    employee_id:Mapped[int]=mapped_column(ForeignKey("employees.id"),nullable=False)
    amount:Mapped[float]=mapped_column(Numeric(10,2),nullable=False)
    payment_date:Mapped[Date]=mapped_column(Date,nullable=False)
    employee:Mapped["Employee"]=relationship(back_populates="salaries")






    
