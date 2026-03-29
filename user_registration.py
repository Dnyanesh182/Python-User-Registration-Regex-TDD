# UC1 – Validate First Name
# UC2 – Validate Last Name
# UC3 – Validate Email

import re


class ValidationError(Exception):
    pass


class UserRegistration:

    NAME_PATTERN = re.compile(r'^[A-Z][a-zA-Z]{2,}$')
    EMAIL_PATTERN = re.compile(r'^[a-zA-Z0-9]+[._%+-]?[a-zA-Z0-9]+@[a-zA-Z0-9-]+\.[a-zA-Z]{2,}$')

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


def main():
    validator = UserRegistration()

    try:
        first_name = input("Enter First Name: ")
        last_name = input("Enter Last Name: ")
        email = input("Enter Email: ")

        validator.validate_first_name(first_name)
        validator.validate_last_name(last_name)
        validator.validate_email(email)

        print("Valid User Details ✅")

    except ValidationError as error:
        print(f"Invalid Input ❌ | Reason: {error}")


if __name__ == "__main__":
    main()