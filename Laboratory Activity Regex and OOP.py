import re


# PART 1 — Regular Expression Tasks

# Task 1: Extract Student Data Using Regex
STUDENT_DATA_PATTERN = r"ID: (?P<id>[\d-]+)\s*\|\s*Name: (?P<name>[a-zA-Z\s]+)\s*\|\s*Email: (?P<email>[\w.@]+)\s*\|\s*Age: (?P<age>\d+)"

# Task 2: Validate Email Format
def validate_email_format(email):
    pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"
    return re.fullmatch(pattern, email) is not None

# Task 3: Replace Sensitive Info
def mask_sensitive_info(email):
    if not email: 
        return "No Email"
    # Matches everything before the '@' and replaces it with '*****'
    return re.sub(r"^[\w\.-]+(?=@)", "*****", email)

# Task 4: Find All Words in a Name (Function)
def extract_name_parts(name):
    return re.findall(r"[A-Za-z]+", name)


# PART 2 — Python OOP Tasks

# Task 5: Create a Student Class
class Student:
    def __init__(self, student_id, name, email, age):
        self.student_id = student_id
        self.name = name

        # Task 6: Implement Encapsulation
        self.__email = None
        self.__age = age

        self.set_email(email)

    def get_email(self):
        return self.__email

    def set_email(self, email):
        if validate_email_format(email):
            self.__email = email
        else:
            print(f" > Error: Invalid email format '{email}' for student {self.name}.")
            self.__email = None

    def get_age(self):
        return self.__age

    def display_masked_email(self):
        return mask_sensitive_info(self.__email)

    def display_info(self):
        print(f"Student ID: {self.student_id}")
        print(f"Name: {self.name}")
        print(f"Email: {self.get_email()}")
        print(f"Age: {self.get_age()}")

# Task 8: Inheritance
class Scholar(Student):
    def __init__(self, student_id, name, email, age, scholarship_type):
        super().__init__(student_id, name, email, age)
        self.scholarship_type = scholarship_type

    def display_scholar_info(self):
        super().display_info()
        print(f"Scholarship: {self.scholarship_type}")


# PART 3 — Integration Task (Final Output)

# Task 9: Full System Integration
def main():
    print("--- Full System Integration ---\n")

    # Task 7: Multiple Objects
    students_raw = [
        "ID: 2025-001 | Name: Juan Dela Cruz | Email: juan.cruz@example.com | Age: 20",
        "ID: 2025-002 | Name: Maria Santos | Email: maria.santos@school.edu | Age: 21",
        "ID: 2025-003 | Name: Invalid User | Email: bad-email-format | Age: 19"
    ]

    student_records = []

    for entry in students_raw:
        match = re.search(STUDENT_DATA_PATTERN, entry)

        if match:
            s_id = match.group("id")
            s_name = match.group("name").strip()
            s_email = match.group("email")
            s_age = match.group("age")

            # Task 4: Find All Words in a Name (Usage)
            words = extract_name_parts(s_name)
            print(f"Extracted words for {s_name}: {words}")

            if "Maria" in s_name:
                obj = Scholar(s_id, s_name, s_email, s_age, "Academic")
            else:
                obj = Student(s_id, s_name, s_email, s_age)

            student_records.append(obj)
        else:
            print(f"Failed to parse entry: {entry}")

    print("\n--- Full Student Details ---")
    for record in student_records:
        print("-------------------------")
        
        if isinstance(record, Scholar):
            record.display_scholar_info()
        else:
            record.display_info()
            
        print(f"Privacy Mode (Masked Email): {record.display_masked_email()}")

if __name__ == "__main__":
    main()