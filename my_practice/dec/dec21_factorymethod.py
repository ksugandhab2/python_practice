class Company:
    # This is a class (static) variable
    company_name = "TechCorp"

    def __init__(self, employee_name):
        self.employee_name = employee_name  # Instance variable

    @classmethod
    def change_name(cls, new_name):
        # A class method can access and modify class variables using 'cls'
        cls.company_name = new_name

    @staticmethod
    def validate_name(name):
        # A static method cannot access 'company_name' directly.
        # It only works with the parameters passed to it.
        return len(name) > 2
class Company:
    # This is a class (static) variable
    company_name = "TechCorp"

    def __init__(self, employee_name):
        self.employee_name = employee_name  # Instance variable

    @classmethod
    def change_name(cls, new_name):
        # A class method can access and modify class variables using 'cls'
        cls.company_name = new_name

    @staticmethod
    def validate_name(name):
        # A static method cannot access 'company_name' directly.
        # It only works with the parameters passed to it.
        return len(name) > 2
    
# 1. Create an instance of the Company
emp1 = Company("Alice")

# 2. Access the class variable and instance variable
print(f"Company: {Company.company_name}") # Output: TechCorp
print(f"Employee: {emp1.employee_name}")  # Output: Alice

# 3. Use the class method to modify the class variable
Company.change_name("InnovateX")
print(f"New Company Name: {Company.company_name}") # Output: InnovateX

# 4. Use the static method for utility validation
is_valid = Company.validate_name("Alice")
print(f"Is 'Alice' a valid name? {is_valid}")      # Output: True

