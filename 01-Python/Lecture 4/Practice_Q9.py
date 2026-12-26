# required_skills = {"Python", "SQL", "Git", "Machine Learning"}
# candidate_skills = {"Python", "Git", "HTML", "CSS"}
# Perform the following operations:
# • Display the combined unique skills.
# • Display the candidate's matching skills.
# • Calculate the number of matching skills.
# • Calculate the skill-matching percentage.
# • Display "Shortlisted" if the matching percentage is at least 75%; otherwise, display "Not Shortlisted".
# Expected output (skill order may vary):
# Matching skills: Python, Git
# Matching count: 2
# Matching percentage: 50.0%
# Result: Not Shortlisted
# Hint: union(), intersection(), len(), if-else.

required_skills = {"Python", "SQL", "Git", "Machine Learning"}
candidate_skills = {"Python", "Git", "HTML", "CSS"}

combined_skills = required_skills.union(candidate_skills)
matching_skills = required_skills.intersection(candidate_skills)

matching_count = len(matching_skills)
matching_percentage = (matching_count / len(required_skills)) * 100

print("Combined skills:", ", ".join(sorted(combined_skills)))
print("Matching skills:", ", ".join(sorted(matching_skills)))
print("Matching count:", matching_count)
print("Matching percentage:", matching_percentage)

if matching_percentage >= 75:
    print("Result: Shortlisted")
else:
    print("Result: Not Shortlisted")