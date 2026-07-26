class Education:
    """Manages education records for CV Builder application."""

    def __init__(self, db):
        # the databse connection that we'll be used for all queries.
        self.db = db
        # this makes sure the education table exists as soon as execution starts.
        self._create_table()

    def _create_table(self):
        self.db.execute(
            """
            CREATE TABLE IF NOT EXISTS education (
                education_id INTEGER PRIMARY KEY AUTOINCREMENT,
                personal_id INTEGER NOT NULL,
                institution TEXT NOT NULL,
                degree TEXT NOT NULL,
                start_year INTEGER NOT NULL,
                end_year INTEGER,
                FOREIGN KEY (personal_id) REFERENCES personal_info(personal_id)
            )
            """
        )
# this matches each education record back to person x through personal_id
    
    def add_education(self, personal_id, institution, degree, start_year, end_year=None):
        # this inserts one new education record for person x.
        self.db.execute(
            """INSERT INTO education (personal_id, institution, degree, start_year, end_year)
               VALUES (?, ?, ?, ?, ?)""",
            (personal_id, institution, degree, start_year, end_year),
        )

    def get_education(self, personal_id):
        # grabs every education record that belongs to person x.
        return self.db.fetchall(
            "SELECT * FROM education WHERE personal_id = ?", (personal_id,)
        )

    def update_education(self, education_id, field, new_value):
        allowed_fields = ["institution", "degree", "start_year", "end_year"]
        # only these columns are allowed to be changed, so no random input gets in
        if field not in allowed_fields:
            print("Error: Invalid field name.")
            return False
        self.db.execute(
            f"UPDATE education SET {field} = ? WHERE education_id = ?",
            (new_value, education_id),
        )
        return True

    def delete_education(self, education_id):
        # removes one education record by its unique id
        self.db.execute(
            "DELETE FROM education WHERE education_id = ?", (education_id,)
        )
