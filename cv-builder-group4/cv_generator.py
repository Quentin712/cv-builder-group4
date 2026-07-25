class CVGenerator:
    """
    Generates a formatted CV (.txt file) from data stored across the other
    four classes: PersonalInfo, Education, Skills, and WorkExperience.

    This class doesn't create its own database table — it just reads from
    the tables the other classes already created, and writes the result
    to a plain text file.
    """

    def __init__(self, db, personal_info, education, skills, work_experience):
        self.db = db
        self.personal_info = personal_info
        self.education = education
        self.skills = skills
        self.work_experience = work_experience

    def generate(self, personal_id, filename=None):
        # 1. Get the applicant's basic info first — if it doesn't exist,
        #    there's nothing to generate a CV for.
        info = self.personal_info.get_personal_info(personal_id)
        if not info:
            print("Error: No personal information found for this ID.")
            return None

        # info is a tuple in column order:
        # (personal_id, full_name, email, phone, address, summary)
        _, full_name, email, phone, address, summary = info

        # 2. Pull the related records for this person from the other tables.
        education_records = self.education.get_education(personal_id)
        skill_records = self.skills.get_skills(personal_id)
        experience_records = self.work_experience.get_experience(personal_id)

        # 3. Work out the output filename if the caller didn't provide one.
        if filename is None:
            safe_name = full_name.replace(" ", "_")
            filename = f"{safe_name}_CV.txt"

        # 4. Write everything out to the text file, section by section.
        with open(filename, "w") as file:
            # --- Header ---
            file.write("=" * 50 + "\n")
            file.write(f"{full_name}\n")
            file.write(f"{email} | {phone}\n")
            if address:
                file.write(f"{address}\n")
            file.write("=" * 50 + "\n\n")

            # --- Summary ---
            if summary:
                file.write("SUMMARY\n")
                file.write("-" * 50 + "\n")
                file.write(f"{summary}\n\n")

            # --- Education ---
            file.write("EDUCATION\n")
            file.write("-" * 50 + "\n")
            if education_records:
                for record in education_records:
                    # (education_id, personal_id, institution, degree, start_year, end_year)
                    _, _, institution, degree, start_year, end_year = record
                    end = end_year if end_year else "Present"
                    file.write(f"{degree}, {institution} ({start_year} - {end})\n")
            else:
                file.write("No education records added.\n")
            file.write("\n")

            # --- Skills ---
            file.write("SKILLS\n")
            file.write("-" * 50 + "\n")
            if skill_records:
                # (skill_id, personal_id, skill_name) -> we only need skill_name
                skill_names = [record[2] for record in skill_records]
                file.write(", ".join(skill_names) + "\n")
            else:
                file.write("No skills added.\n")
            file.write("\n")

            # --- Work Experience ---
            file.write("WORK EXPERIENCE\n")
            file.write("-" * 50 + "\n")
            if experience_records:
                for record in experience_records:
                    # (experience_id, personal_id, job_title, company_name,
                    #  location, start_date, end_date, description)
                    (_, _, job_title, company_name, location,
                     start_date, end_date, description) = record

                    file.write(f"{job_title} at {company_name}")
                    if location:
                        file.write(f" ({location})")
                    file.write(f"\n{start_date} - {end_date}\n")

                    if description:
                        file.write(f"{description}\n")
                    file.write("\n")
            else:
                file.write("No work experience added.\n")

        print(f"CV successfully generated and saved as {filename}")
        return filename
