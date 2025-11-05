class Employee:
    def __init__(self, name, salary_uzs=0):
        self.name = name
        self.salary_uzs = salary_uzs
        self.__kurs = 12000

    @property
    def salary_usd(self):
        return self.salary_uzs / self.__kurs

    @salary_usd.setter
    def salary_usd(self, value):
        self.salary_uzs = value * self.__kurs

    def __str__(self):
        return f"Xodim: {self.name}, Ish haqi: {self.salary_uzs:,.0f} so‘m ({self.salary_usd:.2f} USD)"



e1 = Employee("Jasur", 9_600_000)
e2 = Employee("Malika", 6_000_000)
e3 = Employee("Bekzod")


print(e1)
print(e2)
print(e3)

e3.salary_usd = 800
print("\nDollar bilan ish haqi belgilangandan keyin:")
print(e3)
