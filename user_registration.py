# UC1 – Validate First Name

import re


class ValidationError(Exception):
    pass


class UserRegistration:

    NAME_PATTERN = re.compile(r'^[A-Z][a-zA-Z]{2,}$')

    def validate_first_name(self, first_name: str) -> bool:
        if not first_name or not first_name.strip():
            raise ValidationError("First name cannot be empty.")

        first_name = first_name.strip()

        if not self.NAME_PATTERN.fullmatch(first_name):
            raise ValidationError(
                "First name must start with a capital letter and have at least 3 alphabets."
            )

        return True


def main():
    validator = UserRegistration()

    try:
        first_name = input("Enter First Name: ")
        validator.validate_first_name(first_name)
        print("Valid First Name ✅")

    except ValidationError as error:
        print(f"Invalid First Name ❌ | Reason: {error}")


if __name__ == "__main__":
    main()