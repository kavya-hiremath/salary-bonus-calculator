import os

# Read salary from environment variable or use default
salary = float(os.getenv("SALARY", "50000"))

bonus = salary * 0.10
total_salary = salary + bonus

print("Bonus Amount:", bonus)
print("Total Salary After Bonus:", total_salary)
