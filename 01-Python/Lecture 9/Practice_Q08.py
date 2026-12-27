# Q8. Employee Attendance Analyzer
# Create a class named Attendance with employee name, total working days
# and present days. Use @property to calculate absent days, attendance
# percentage and eligibility status (minimum 75%).
# For Rahul with 25 working days and 20 present days, show the results.
# Change present days to 18; all calculated properties must update automatically.
class Attendance:
    def __init__(self, employee_name, total_working_days, present_days):
        self.employee_name = employee_name
        self.total_working_days = total_working_days
        self.present_days = present_days
    @property
    def absent_days(self):
        return self.total_working_days - self.present_days
    @property
    def attendance_percentage(self):
        return self.present_days * 100 / self.total_working_days if self.total_working_days else 0
    @property
    def eligibility_status(self):
        return "Eligible" if self.attendance_percentage >= 75 else "Not Eligible"
record = Attendance("Rahul", 25, 20)
print("Absent days:", record.absent_days)
print("Attendance:", str(record.attendance_percentage) + "%")
print("Status:", record.eligibility_status)
# The properties reflect the changed attendance automatically.
record.present_days = 18
print("Absent days:", record.absent_days)
print("Attendance:", str(record.attendance_percentage) + "%")
print("Status:", record.eligibility_status)
