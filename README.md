Cross-border Meeting Planner

Purpose

This is a small Python program that helps two people or two teams in different time zones find a meeting time. It's designed for teams that work across Germany and the United States. The program uses the Open-Meteo API to find the correct time zone for each city and the Nager.Date API to check public holidays. It looks out for overlapping time slots from the chosen start date until the upcoming Friday + saves it in a file.

Requirements

Python 3.9 or higher
tzdata package if you run the program on Windows

Installation

On Windows, open a terminal and type:

py -m pip install tzdata

On macOS and Linux you usually do not need this step.

How to run

Open a terminal in the project folder and type:

py main.py

What the program asks for

1. The program asks for your country code, for example DE. 
2. Then it asks for your city, for example Mainz.
3. Then it asks for the other person's country code, for example US.
4. Then it asks for the other person's city, for example Chicago.
5. Then it asks for the start date in yyyy-mm-dd format.
6. Then it asks for your available time slots in yyyy-mm-dd hh:mm - hh:mm format.
7. Then it asks for the other person's available time slots.
8. Type done when you are finished.

Example session

Cross-border Meeting Planner
Country Codes: DE and US
Your country code: DE
Your city: Mainz
Other country code: US
Other city: Chicago
Start date (yyyy-mm-dd): 2026-12-03

Own available slots. Format: yyyy-mm-dd hh:mm - hh:mm, 'done' for finish.

2026-12-03 09:00 - 18:00
done

Other available slots. Format: yyyy-mm-dd hh:mm - hh:mm, 'done' for finish.

2026-12-03 08:00 - 12:00
done

Suggested meeting slots:

2026-12-03:
Own time: 15:00 - 18:00
Other time: 08:00 - 12:00

The same result is saved in results.txt.

Known limitations

1. Only Germany and the United States are supported. Other countries might work but are not tested.
2. The program only searches from the start date until the upcoming Friday. If the start date is Friday, Saturday, or Sunday, it tells the user to try again next week.
3. City names must be clear enough for Open-Meteo. Small villages or cities might not work.

Who wrote which module

api.py: Written by Carter. It contains the API calls to Open-Meteo and Nager.Date.
main.py: Written by Eric + support from AI tools (no contribution from third member, so his stuff was done with AI). It contains the user input, the main logic for finding slots, and the output formatting.
README.md: Written by the remaining active team members with support from AI tools.

Files in this project

main.py: the program logic
api.py: the API calls
results.txt: an example output file
README.md: this file

Errors the program handles

The program handles wrong date format, wrong time slot format, city not found, no internet connection, and a start date on Friday, Saturday, or Sunday.

Security note

No passwords or API keys are stored in this repository. The program only sends city and country code to the APIs. All personal data stays on the user's computer. The result is saved as results.txt in the project folder.
