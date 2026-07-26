class WorkExperience:
    """Manages work experience records for the CV Builder application."""

    def __init__(self, db):
        # Store the database connection and create the table if it doesn't exist
        self.db = db
        self._create_table()

    def _create_table(self):
        # Create the work_experience table to store users' job history.
        self.db.execute(
            """
            CREATE TABLE IF NOT EXISTS work_experience (
                experience_id INTEGER PRIMARY KEY AUTOINCREMENT,
                personal_id INTEGER NOT NULL,
                job_title TEXT NOT NULL,
                company_name TEXT NOT NULL,
                location TEXT,
                start_date TEXT NOT NULL,
                end_date TEXT,
                description TEXT,
                FOREIGN KEY (personal_id)
                    REFERENCES personal_info(personal_id)
            )
            """
        )

    def add_experience(
        self,
        personal_id,
        job_title,
        company_name,
        start_date,
        location="",
        end_date="Present",
        description=""
    ):
        # Insert a new work experience record into the database.
        self.db.execute(
            """
            INSERT INTO work_experience
            (personal_id, job_title, company_name,
             location, start_date, end_date, description)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (
                personal_id,
                job_title,
                company_name,
                location,
                start_date,
                end_date,
                description
            )
        )

    def get_experience(self, personal_id):
        # Retrieve all work experience records for a specific user.
        return self.db.fetchall(
            "SELECT * FROM work_experience WHERE personal_id = ?",
            (personal_id,)
        )

    def update_experience(self, experience_id, field, new_value):
        # List of fields that are allowed to be updated.
        allowed_fields = [
            "job_title",
            "company_name",
            "location",
            "start_date",
            "end_date",
            "description"
        ]
        # Prevent updating fields that are not allowed.
        if field not in allowed_fields:
            print("Error: Invalid field name.")
            return False
        # Update the selected field with the new value.
        self.db.execute(
            f"UPDATE work_experience SET {field} = ? WHERE experience_id = ?",
            (new_value, experience_id)
        )
        # Indicate that the update was successful.
        return True

    def delete_experience(self, experience_id):
        self.db.execute(
            "DELETE FROM work_experience WHERE experience_id = ?",
            (experience_id,)
        )
