import sqlite3


class Database:
    """Handles the SQLite connection shared by every class in CV Builder."""

    def __init__(self, db_name="cv_builder.db"):
        self.db_name = db_name
        #This opens (or creates, if it doesn't exists yet )the SQLite database file
        self.connection = sqlite3.connect(self.db_name)
        #by default SQLite doesn't enforce foreign keys, so we have to turn it manually 
        #this part make sure like personal_id in other tables actually have to match
        # a real row in personal_info,not just point to nothing 
        self.connection.execute("PRAGMA foreign_keys = ON")
        #the cursor is what actually send our SQL commands and gets results back 
        self.cursor = self.connection.cursor()

    def execute(self, query, params=()):
        #runs any commads that changes the database like creating a table, 
        #adding a row, updating one, or deleting one.
        self.cursor.execute(query, params)
        self.connection.commit()#Save the changes permantly
        return self.cursor#useful if we need info like the new row's ID

    def fetchone(self, query, params=()):
        #runs a SELECT query and gives back just the first matching row 
        #useful when we know there's only one result, like looking up for a person's ID 
        self.cursor.execute(query, params)
        return self.cursor.fetchone()

    def fetchall(self, query, params=()):
        #runs a SELECT query and gives back every matching row as a list 
        #it's useful when there could be multiple results, like someone's skills 
        self.cursor.execute(query, params)
        return self.cursor.fetchall()

    def close(self):
        #closes the connection to the database once we're done with it 
        self.connection.close()
