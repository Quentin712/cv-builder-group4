import re

class PersonalInfo:
    """Manages personal information for the CV Builder application."""

    def __init__(self, db):
        self.db = db
        self._create_table()

    # Create the personal_info table if it doesn't exist yet
    def _create_table(self):
        self.db.execute(
            """
            CREATE TABLE IF NOT EXISTS personal_info (
                personal_id INTEGER PRIMARY KEY AUTOINCREMENT,
                full_name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE,
                phone TEXT NOT NULL,
                address TEXT,
                summary TEXT
            )
            """
        )

    # Check that an email matches a standard email pattern
    @staticmethod
    def validate_email(email):
        pattern = r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$"
        return re.match(pattern, email) is not None

    # Check that a phone number has at least 7 digits once spaces and dashes are removed and accept country code
    @staticmethod
    def validate_phone(phone):
        cleaned = phone.replace(" ", "").replace("-", "")
        if cleaned.startswith("+"):
            cleaned = cleaned[1:]
        return cleaned.isdigit() and len(cleaned) >= 7

    # Validate and insert a new personal info record
    def add_personal_info(self, full_name, email, phone, address="", summary=""):
        if not full_name.strip():
            print("Error: Full name cannot be empty.")
            return None

        if not self.validate_email(email):
            print("Error: Invalid email format.")
            return None

        if not self.validate_phone(phone):
            print("Error: Invalid phone number.")
            return None

        existing = self.db.fetchone(
            "SELECT personal_id FROM personal_info WHERE email = ?", (email,)
        )
        if existing:
            print("Error: This email is already registered.")
            return None

        cursor = self.db.execute(
            """INSERT INTO personal_info (full_name, email, phone, address, summary)
               VALUES (?, ?, ?, ?, ?)""",
            (full_name, email, phone, address, summary),
        )
        return cursor.lastrowid

    # Fetch one personal info record by its id
    def get_personal_info(self, personal_id):
        return self.db.fetchone(
            "SELECT * FROM personal_info WHERE personal_id = ?", (personal_id,)
        )

    # Update a single allowed field on an existing record
    def update_personal_info(self, personal_id, field, new_value):
        allowed_fields = ["full_name", "email", "phone", "address", "summary"]
        if field not in allowed_fields:
            print("Error: Invalid field name.")
            return False
        if field == "email" and not self.validate_email(new_value):
            print("Error: Invalid email format.")
            return False
    # Checks for a duplicate email before inserting
        if field == "email":
            existing = self.db.fetchone(
                "SELECT personal_id FROM personal_info WHERE email = ? AND personal_id != ?",
                (new_value, personal_id),
            )
            if existing:
                print("Error: This email is already registered to another person.")
                return False

        if field == "phone" and not self.validate_phone(new_value):
            print("Error: Invalid phone number.")
            return False
        self.db.execute(
            f"UPDATE personal_info SET {field} = ? WHERE personal_id = ?",
            (new_value, personal_id),
        )
        return True

    # Delete a personal info record by its id
    def delete_personal_info(self, personal_id):
        self.db.execute(
            "DELETE FROM personal_info WHERE personal_id = ?", (personal_id,)
        )

