from database import Database
from personal_info import PersonalInfo
from education import Education
from skills import Skills
from work_experience import WorkExperience
from cv_generator import CVGenerator


def main():
    #set up the database and every class that depends on it
    db = Database()
    personal_info = PersonalInfo(db)
    education = Education(db)
    skills = Skills(db)
    work_experience = WorkExperience(db)
    cv_generator = CVGenerator(db, personal_info, education, skills, work_experience)

    current_id = None  #keeps track of who we're currently working with

    print("=" * 40)
    print("   Welcome to CV Builder")
    print("=" * 40)

    while True:
        print("\n=======Main Menu=======")
        print("1. Create a New CV")
        print("2. Update Existing CV")
        print("3. Generate and Save CV")
        print("4. Exit")
        choice = input("Please enter your choice: ").strip()

        if choice == "1":
            #creating a new CV - personal info first, then education, skills, and experience
            full_name = input("Enter your full name: ").strip()
            email = input("Enter your email address: ").strip()
            phone = input("Enter your phone number: ").strip()
            address = input("Enter your address (optional): ").strip()
            summary = input("Enter a short professional summary (optional): ").strip()

            current_id = personal_info.add_personal_info(
                full_name, email, phone, address, summary
            )
            if current_id is None:
                continue
            print(f"Personal information saved. Your ID is {current_id}.")

            while input("Add an education record? (Y/N): ").strip().lower() == "y":
                institution = input("Institution: ").strip()
                degree = input("Degree/Diploma: ").strip()
                start_year = input("Start year: ").strip()
                end_year = input("End year (leave blank if ongoing): ").strip()
                education.add_education(
                    current_id, institution, degree,
                    int(start_year), int(end_year) if end_year else None
                )

            while input("Add a skill? (Y/N): ").strip().lower() == "y":
                skill_name = input("Skill: ").strip()
                skills.add_skill(current_id, skill_name)

            while input("Add a work experience record? (Y/N): ").strip().lower() == "y":
                job_title = input("Job title: ").strip()
                company_name = input("Company name: ").strip()
                location = input("Location (optional): ").strip()
                start_date = input("Start date (MM/YYYY): ").strip()
                end_date = input("End date (or 'Present'): ").strip()
                description = input("Brief description (optional): ").strip()
                work_experience.add_experience(
                    current_id, job_title, company_name, start_date,
                    location, end_date, description
                )

            print("CV information saved successfully.")

        elif choice == "2":
            #updating an existing CV - ask for an ID if we don't already have one loaded
            if current_id is None:
                id_input = input("Enter your personal ID: ").strip()
                if not id_input.isdigit():
                    print("Invalid ID.")
                    continue
                current_id = int(id_input)

            info = personal_info.get_personal_info(current_id)
            if not info:
                print("No record found with that ID.")
                current_id = None
                continue

            print("\nWhat would you like to update?")
            print("1. Personal Information")
            print("2. Education")
            print("3. Skills")
            print("4. Work Experience")
            sub_choice = input("Enter your choice: ").strip()

            if sub_choice == "1":
                field = input(
                    "Field to update (full_name/email/phone/address/summary): "
                ).strip()
                new_value = input("New value: ").strip()
                personal_info.update_personal_info(current_id, field, new_value)

            elif sub_choice == "2":
                for record in education.get_education(current_id):
                    print(record)
                education_id = input("Enter education_id to update: ").strip()
                field = input(
                    "Field to update (institution/degree/start_year/end_year): "
                ).strip()
                new_value = input("New value: ").strip()
                education.update_education(int(education_id), field, new_value)

            elif sub_choice == "3":
                for record in skills.get_skills(current_id):
                    print(record)
                skill_id = input("Enter skill_id to update: ").strip()
                new_value = input("New skill name: ").strip()
                skills.update_skill(int(skill_id), new_value)

            elif sub_choice == "4":
                for record in work_experience.get_experience(current_id):
                    print(record)
                experience_id = input("Enter experience_id to update: ").strip()
                field = input(
                    "Field to update (job_title/company_name/location/"
                    "start_date/end_date/description): "
                ).strip()
                new_value = input("New value: ").strip()
                work_experience.update_experience(int(experience_id), field, new_value)

            else:
                print("Invalid choice.")

        elif choice == "3":
            #generating the CV for whoever's active right now, or asking for an ID
            if current_id is None:
                id_input = input("Enter your personal ID: ").strip()
                if not id_input.isdigit():
                    print("Invalid ID.")
                    continue
                current_id = int(id_input)
            cv_generator.generate(current_id)

        elif choice == "4":
            print("Thank you for using CV Builder. Goodbye!")
            db.close()
            break

        else:
            print("Invalid choice. Please enter a number between 1 and 4.")


if __name__ == "__main__":
    main()
