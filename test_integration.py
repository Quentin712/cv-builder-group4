import os
from database import Database
from personal_info import PersonalInfo
from education import Education
from skills import Skills
from work_experience import WorkExperience
from cv_generator import CVGenerator

#using a separate test database so we don't mess with anyone's real data
TEST_DB = "test_cv_builder.db"

#start fresh every time this runs, so old test data doesn't cause false results
if os.path.exists(TEST_DB):
    os.remove(TEST_DB)

#setting up all the classes together, just like main.py will
db = Database(TEST_DB)
personal_info = PersonalInfo(db)
education = Education(db)
skills = Skills(db)
work_experience = WorkExperience(db)
cv_generator = CVGenerator(db, personal_info, education, skills, work_experience)

print("TEST 1: Add valid personal info")
#this should work since everything entered is valid
pid = personal_info.add_personal_info(
    "Fatima Test", "fatima.test@example.com", "0788123456",
    "Kigali, Rwanda", "Aspiring software engineer."
)
assert pid is not None, "FAILED: valid personal info was rejected"
print(f"  PASSED (personal_id={pid})")

print("TEST 2: Reject invalid email")
#this should fail because the email has no @ or domain in it
bad_id = personal_info.add_personal_info(
    "Bad Email", "not-an-email", "0788123456"
)
assert bad_id is None, "FAILED: invalid email was accepted"
print("  PASSED")

print("TEST 3: Reject invalid phone")
#this should fail since the phone number isn't actually made of numbers
bad_id2 = personal_info.add_personal_info(
    "Bad Phone", "bademail@example.com", "abc"
)
assert bad_id2 is None, "FAILED: invalid phone was accepted"
print("  PASSED")

print("TEST 4: Reject duplicate email")
#this should fail because that email was already used up in TEST 1
dup_id = personal_info.add_personal_info(
    "Duplicate", "fatima.test@example.com", "0788999999"
)
assert dup_id is None, "FAILED: duplicate email was accepted"
print("  PASSED")

print("TEST 5: Add education records")
#adding two different education entries for the same person
education.add_education(pid, "ALU", "BSc Software Engineering", 2025, None)
education.add_education(pid, "Green Hills Academy", "A-Levels", 2021, 2024)
edu_records = education.get_education(pid)
assert len(edu_records) == 2, f"FAILED: expected 2 education records, got {len(edu_records)}"
print(f"  PASSED ({len(edu_records)} records)")

print("TEST 6: Add skills")
#adding a few skills and checking they all actually got saved properly
skills.add_skill(pid, "Python")
skills.add_skill(pid, "SQLite")
skills.add_skill(pid, "Problem Solving")
skill_records = skills.get_skills(pid)
assert len(skill_records) == 3, f"FAILED: expected 3 skills, got {len(skill_records)}"
print(f"  PASSED ({len(skill_records)} skills)")

print("TEST 7: Add work experience")
#adding one work record and confirming it saved
work_experience.add_experience(
    pid, "Intern Developer", "Tech4Good", "01/2025",
    "Kigali", "Present", "Built internal tools."
)
exp_records = work_experience.get_experience(pid)
assert len(exp_records) == 1, f"FAILED: expected 1 experience record, got {len(exp_records)}"
print(f"  PASSED ({len(exp_records)} records)")

print("TEST 8: Update personal info")
#updating the phone number and making sure it actually changed in the database
updated = personal_info.update_personal_info(pid, "phone", "0788000000")
assert updated is True, "FAILED: update did not report success"
updated_info = personal_info.get_personal_info(pid)
assert updated_info[3] == "0788000000", "FAILED: phone number was not actually updated"
print("  PASSED")

print("TEST 9: Update rejects invalid field")
#trying to update a field that doesn't exist, this should get blocked
rejected = personal_info.update_personal_info(pid, "not_a_real_field", "x")
assert rejected is False, "FAILED: invalid field name was accepted"
print("  PASSED")

print("TEST 10: Generate CV file")
#generating the actual CV and checking the file got created with the right content
filename = cv_generator.generate(pid, filename="test_output_cv.txt")
assert filename is not None, "FAILED: CV generation returned None"
assert os.path.exists(filename), "FAILED: CV file was not created on disk"
with open(filename) as f:
    content = f.read()
assert "Fatima Test" in content, "FAILED: name missing from generated CV"
assert "ALU" in content, "FAILED: education missing from generated CV"
assert "Python" in content, "FAILED: skills missing from generated CV"
assert "Tech4Good" in content, "FAILED: work experience missing from generated CV"
print("  PASSED - CV file content verified")

print("TEST 11: Delete a skill")
#deleting one skill and making sure only that one actually disappears
skill_id_to_delete = skill_records[0][0]
skills.delete_skill(skill_id_to_delete)
remaining_skills = skills.get_skills(pid)
assert len(remaining_skills) == 2, f"FAILED: expected 2 skills after delete, got {len(remaining_skills)}"
print("  PASSED")

print("TEST 12: Generate CV for nonexistent ID returns None")
#there's no person with this ID, so this should fail gracefully instead of crashing
result = cv_generator.generate(9999)
assert result is None, "FAILED: generating CV for missing ID should return None"
print("  PASSED")

#cleaning up after ourselves so the test database doesn't stick around
db.close()
os.remove(TEST_DB)
if os.path.exists("test_output_cv.txt"):
    os.remove("test_output_cv.txt")

print("\nALL 12 TESTS PASSED. The full CV Builder pipeline works correctly.")
