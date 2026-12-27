# Q8. Application Log Analyzer
# Create application.log containing:
# INFO: Application started
# ERROR: Database connection failed
# INFO: Retrying connection
# WARNING: Slow response
# ERROR: Request failed
# INFO: Application stopped
# Check whether a keyword exists, find its first line, display all
# matching line numbers and count its total occurrences.
# Return -1 when the keyword is not found. Example input: ERROR.
# Expected: True; first line 2; matching lines [2, 5]; occurrences 2.
# Set up the sample log.
with open("application.log", "w") as file:
    file.write("INFO: Application started\nERROR: Database connection failed\n")
    file.write("INFO: Retrying connection\nWARNING: Slow response\n")
    file.write("ERROR: Request failed\nINFO: Application stopped\n")
# Collect matching line numbers and count all occurrences.
def analyze_log(keyword):
    matches = []
    total = 0
    with open("application.log", "r") as file:
        for number, line in enumerate(file, 1):
            if keyword in line:
                matches.append(number)
                total += line.count(keyword)
    if not matches:
        return -1
    return matches, total
# Display the results, including -1 for a missing keyword.
def display_log_result(keyword):
    result = analyze_log(keyword)
    print("Keyword found:", result != -1)
    if result == -1:
        print("First occurrence:", -1)
        return -1
    matches, total = result
    print("First occurrence: Line", matches[0])
    print("Matching lines:", matches)
    print("Total occurrences:", total)
display_log_result("ERROR")