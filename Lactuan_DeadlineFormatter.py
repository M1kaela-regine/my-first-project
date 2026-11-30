from datetime import date

first_name = input("Enter student first name: ")
last_name = input("Enter student last name: ")
section = input("Enter section: ")
event_name = input("Enter event name: ")
event_year = int(input("Enter event year (YYYY): "))
event_month = int(input("Enter event month (1-12): "))
event_day = int(input("Enter event day (1-31): "))


full_name_proper = f"{first_name.strip()} {last_name.strip()}".title()
full_name_upper = full_name_proper.upper()
section_upper = section.strip().upper()
event_clean = " ".join(event_name.split()).title()

event_date = date(event_year, event_month, event_day)
readable_date = event_date.strftime("%B %d, %Y")

print("\n--- Event Registration Summary ---")
print(f"Full Name (Proper Format): {full_name_proper}")
print(f"Full Name (Uppercase):     {full_name_upper}")
print(f"Section (Uppercase):       {section_upper}")
print(f"Event Name (Clean Format): {event_clean}")
print(f"Event Date:                {readable_date}")
print("Language Used:             Python 3")
print("String Methods Used:       .strip(), .title(), .upper(), .split(), .join()")
print("Date/Time Feature Used:    datetime.date() and .strftime()")
