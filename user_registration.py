# UC1 – Validate First Name
# UC2 – Validate Last Name
# UC3 – Validate Email
# UC4 – Validate Mobile Number
# UC5 – Validate Password Rule 1
# UC6 – Validate Password Rule 2
# UC7 – Validate Password Rule 3
# UC8 – Validate Password Rule 4

import re


class ValidationError(Exception):
    pass


class UserRegistration:

    NAME_PATTERN = re.compile(r'^[A-Z][a-zA-Z]{2,}$')
    EMAIL_PATTERN = re.compile(r'^[a-zA-Z0-9]+[._%+-]?[a-zA-Z0-9]+@[a-zA-Z0-9-]+\.[a-zA-Z]{2,}$')
    MOBILE_PATTERN = re.compile(r'^[0-9]{1,3}\s[0-9]{10}$')
    UPPERCASE_PATTERN = re.compile(r'[A-Z]')
    DIGIT_PATTERN = re.compile(r'[0-9]')
    SPECIAL_PATTERN = re.compile(r'[^a-zA-Z0-9]')  # any non-alphanumeric

    def validate_first_name(self, first_name: str) -> bool:
        if not first_name or not first_name.strip():
            raise ValidationError("First name cannot be empty.")
        first_name = first_name.strip()
        if not self.NAME_PATTERN.fullmatch(first_name):
            raise ValidationError("First name must start with a capital letter and have at least 3 alphabets.")
        return True

    def validate_last_name(self, last_name: str) -> bool:
        if not last_name or not last_name.strip():
            raise ValidationError("Last name cannot be empty.")
        last_name = last_name.strip()
        if not self.NAME_PATTERN.fullmatch(last_name):
            raise ValidationError("Last name must start with a capital letter and have at least 3 alphabets.")
        return True

    def validate_email(self, email: str) -> bool:
        if not email or not email.strip():
            raise ValidationError("Email cannot be empty.")
        email = email.strip()
        if not self.EMAIL_PATTERN.fullmatch(email):
            raise ValidationError("Invalid email format.")
        return True

    def validate_mobile_number(self, mobile: str) -> bool:
        if not mobile or not mobile.strip():
            raise ValidationError("Mobile number cannot be empty.")
        mobile = mobile.strip()
        if not self.MOBILE_PATTERN.fullmatch(mobile):
            raise ValidationError("Mobile number must be in format: <country_code> <10-digit-number> (e.g., 91 9876543210).")
        return True

    def validate_password(self, password: str) -> bool:
        if not password or not password.strip():
            raise ValidationError("Password cannot be empty.")

        password = password.strip()

        # UC5 – Minimum length
        if len(password) < 8:
            raise ValidationError("Password must be at least 8 characters long.")

        # UC6 – At least one uppercase letter
        if not self.UPPERCASE_PATTERN.search(password):
            raise ValidationError("Password must contain at least one uppercase letter.")

        # UC7 – At least one numeric digit
        if not self.DIGIT_PATTERN.search(password):
            raise ValidationError("Password must contain at least one numeric digit.")

        # UC8 – Exactly one special character
        special_chars = self.SPECIAL_PATTERN.findall(password)
        if len(special_chars) != 1:
            raise ValidationError("Password must contain exactly one special character.")

        return True


def main():
    validator = UserRegistration()

    try:
        first_name = input("Enter First Name: ")
        last_name = input("Enter Last Name: ")
        email = input("Enter Email: ")
        mobile = input("Enter Mobile Number: ")
        password = input("Enter Password: ")

        validator.validate_first_name(first_name)
        validator.validate_last_name(last_name)
        validator.validate_email(email)
        validator.validate_mobile_number(mobile)
        validator.validate_password(password)

        print("Valid User Details ✅")

    except ValidationError as error:
        print(f"Invalid Input ❌ | Reason: {error}")


if __name__ == "__main__":
    main()