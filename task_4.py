class EmployeeSalary:
    hourly_payment = 400
    
    
    def __init__(self, name, hours, rest_days, email):
        self.name = name
        self.hours = hours
        self.rest_days = rest_days
        self.email = email

    @classmethod
    def get_hours(cls, name, hours, rest_days, email):
        if cls.hours is None:
            return (7 - rest_days) * 8
        return cls(name, hours, rest_days, email)


    @classmethod
    def get_email(cls, name, hours, rest_days, email):    
        if cls.email is None:
            return f"{name}@email.com"
        return cls(name, hours, rest_days, email)
        

    @classmethod
    def set_hourly_payment(cls, new_payment_for_an_hour):
        cls.hourly_payment = new_payment_for_an_hour



    def salary(self):
        return self.hours * self.hourly_payment
    
    
employee1 = EmployeeSalary.get_hours("Иван Иванов", rest_days=2)
print(f'Зарплата Ивана Иванова за неделю: {employee1.salary()} рублей')

EmployeeSalary.set_hourly_payment(500)
employee2 = EmployeeSalary.get_email("Анна Петрова")
print(f'Зарплата Анны Петровой за неделю: {employee2.salary()} рублей')