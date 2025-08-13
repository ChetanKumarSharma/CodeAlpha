import re

# Input and output file paths
input_file = "input.txt"
output_file = "emails.txt"

# Regex pattern for email addresses
email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'

try:
    # Read the input file
    with open(input_file, 'r') as file:
        content = file.read()

    # Find all emails using regex
    emails = re.findall(email_pattern, content)

    # Remove duplicates (optional)
    unique_emails = sorted(set(emails))

    # Write emails to the output file
    with open(output_file, 'w') as file:
        for email in unique_emails:
            file.write(email + '\n')

    print(f"Extracted {len(unique_emails)} email(s) and saved to '{output_file}'.")

except FileNotFoundError:
    print(f"Error: '{input_file}' not found. Please make sure the file exists.")
