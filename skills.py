class Skills:
    """It mainly manages the skills records of the user for the CV Builder application.
    It handles the CRUD operations(CREATE, READ, UPDATE and for the 'skills' table, which will perform the above
    operations and store the user's information or profile using the personal_id.
    """
    def __init__(self, db): 
        """Initializing the skills manager
            db: is the database connection object that exposes the execute() and fetchall() methods.
            """
        self.db = db 

        self.create_table() # This will simply ensure that the table exists as soon as the object is created

    def create_table(self): 
        """This is one of the methods that will create table if it doesn't already exists
            """
        #Columns: 
        #skill_id : Auto-incremeting identifier for each skill entered
        #personal_id: A foreign key linking this skill to an individual in personal_info
        #skill_name: the skill name or the skill text eg; "Python"
        self.db.execute(
            """
            CREATE TABLE IF NOT EXISTS skills(
                skill_id INTEGER PRIMARY KEY AUTOINCREMENT,    
                personal_id INTEGER NOT NULL,
                skill_name TEXT NOT NULL,
                FOREIGN KEY (personal_id) REFERENCES personal_info(personal_id) ON DELETE CASCADE
                )
                """
        #The FOREIGN KEY constraint ensures skills can't exist for a
        #personal_id that doesn't have a matching record in personal_info,
        #preserving referential integrity.
        )

    def add_skill(self, personal_id, skill_name):
        """This method is there for the user to insert or add a new skill
             """
        self.db.execute(
            "INSERT INTO skills (personal_id, skill_name) VALUES (?, ?)", # We use the "?" placeholder instead of string formatting or "%s"
                                                                        #to prevent SQL injection 
            (personal_id, skill_name),
        )

    def get_skills(self, personal_id):
        """ This method mainly helps the user to retrieve all skills belonging
          the user  """

        return self.db.fetchall(
            "SELECT * FROM skills where personal_id = ?", 
            (personal_id,)
        )

    def update_skill(self, skill_id, new_skill_name):
        """This method helps the user to update the name of an already existing 
        skill entry  """

        self.db.execute(
            "UPDATE skills SET skill_name = ? WHERE skill_id = ?",
            (new_skill_name, skill_id)
        )
    def delete_skill(self, skill_id):
        """This method is used to delete or remove a skill entered by the user using 
        its id """

        self.db.execute(
            "DELETE FROM skills WHERE skill_id = ?", 
            (skill_id,)
        )
    
