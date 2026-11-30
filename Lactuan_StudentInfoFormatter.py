
first_name = input("Enter your first name: ").strip()
last_name = input("Enter your last name: ").strip()
section = input("Enter your section: ").strip()
favorite_subject = input("Enter your favorite subject: ").strip()

full_name = f"{first_name} {last_name}".title()
full_name_upper = full_name.upper()
section_upper = section.upper()
subject_proper = favorite_subject.title()

name_length = len(full_name.replace(" ", ""))

print("\n--- Formatted Student Information ---")
print(f"Full Name (Proper): {full_name}")
print(f"Full Name (Uppercase): {full_name_upper}")
print(f"Section: {section_upper}")
print(f"Favorite Subject: {subject_proper}")
print(f"Character Count (excluding spaces): {name_length}")
