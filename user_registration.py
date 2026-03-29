# UC1 – UC8 validations
# UC9 – Structured Exception Handling

import re


class ValidationError(Exception):
    """Base validation exception."""
    pass


class NameValidationError(ValidationError):
    pass


class EmailValidationError(ValidationError):
    pass


class MobileValidationError(ValidationError):
    pass


class PasswordValidationError(ValidationError):
    pass


class UserRegistration:

    NAME_PATTERN = re.compile(r'^[A-Z][a-zA-Z]{2,}$')
    EMAIL_PATTERN = re.compile(r'^[a-zA-Z0-9]+[._%+-]?[a-zA-Z0-9]+@[a-zA-Z0-9-]+\.[a-zA-Z]{2,}$')
    MOBILE_PATTERN = re.compile(r'^[0-9]{1,3}\s[0-9]{10}$')
    UPPERCASE_PATTERN = re.compile(r'[A-Z]')
    DIGIT_PATTERN = re.compile(r'[0-9]')
    SPECIAL_PATTERN = re.compile(r'[^a-zA-Z0-9]')

    def validate_first_name(self, first_name: str) -> bool:
        if not first_name or not first_name.strip():
            raise NameValidationError("First name cannot be empty.")
        if not self.NAME_PATTERN.fullmatch(first_name.strip()):
            raise NameValidationError("Invalid first name format.")
        return True

    def validate_last_name(self, last_name: str) -> bool:
        if not last_name or not last_name.strip():
            raise NameValidationError("Last name cannot be empty.")
        if not self.NAME_PATTERN.fullmatch(last_name.strip()):
            raise NameValidationError("Invalid last name format.")
        return True

    def validate_email(self, email: str) -> bool:
        if not email or not email.strip():
            raise EmailValidationError("Email cannot be empty.")
        if not self.EMAIL_PATTERN.fullmatch(email.strip()):
            raise EmailValidationError("Invalid email format.")
        return True

    def validate_mobile_number(self, mobile: str) -> bool:
        if not mobile or not mobile.strip():
            raise MobileValidationError("Mobile number cannot be empty.")
        if not self.MOBILE_PATTERN.fullmatch(mobile.strip()):
            raise MobileValidationError("Invalid mobile number format.")
        return True

    def validate_password(self, password: str) -> bool:
        if not password or not password.strip():
            raise PasswordValidationError("Password cannot be empty.")

        password = password.strip()

        if len(password) < 8:
            raise PasswordValidationError("Minimum 8 characters required.")

        if not self.UPPERCASE_PATTERN.search(password):
            raise PasswordValidationError("At least one uppercase letter required.")

        if not self.DIGIT_PATTERN.search(password):
            raise PasswordValidationError("At least one numeric digit required.")

        if len(self.SPECIAL_PATTERN.findall(password)) != 1:
            raise PasswordValidationError("Exactly one special character required.")

        return True

    def validate_user(self, first_name, last_name, email, mobile, password):
        """
        Centralized validation pipeline (single entry point)
        """
        self.validate_first_name(first_name)
        self.validate_last_name(last_name)
        self.validate_email(email)
        self.validate_mobile_number(mobile)
        self.validate_password(password)
        return True


def main():
    validator = UserRegistration()

    try:
        first_name = input("Enter First Name: ")
        last_name = input("Enter Last Name: ")
        email = input("Enter Email: ")
        mobile = input("Enter Mobile Number: ")
        password = input("Enter Password: ")

        validator.validate_user(first_name, last_name, email, mobile, password)

        print("User Registration Successful ✅")

    except ValidationError as error:
        print(f"Validation Failed ❌ | {error}")


if __name__ == "__main__":
    main()