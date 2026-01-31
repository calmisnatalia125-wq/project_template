"""
TUI is short for Text-User Interface. This module is responsible for communicating with the user.
The functions in this module will display information to the user and/or retrieve a response from the user.
Each function in this module should utilise any parameters and perform user input/output.
A function may also need to format and/or structure a response e.g. return a list, tuple, etc.
Any errors or invalid inputs should be handled appropriately.
Please note that you do not need to read the data file or perform any other such processing in this module.
"""


def print_title():
    print("--------------------------")
    print("DISNEYLAND REVIEW ANALYSER")
    print("--------------------------\n")


def print_data_loaded(num_reviews):
    print(f"Data loaded: {num_reviews} reviews\n")


def _read_choice():
    text = input("Your choice: ")
    return text.strip().upper()


def display_menu():
    print("Main Menu")
    print("[A] View Data")
    print("[B] Visualise Data")
    print("[C] Export Data")
    print("[X] Exit")
    return _read_choice()


def display_view_data_menu():
    print("\nView Data Menu")
    print("[A] Show all reviews for a park")
    print("[B] Number of reviews by park and reviewer location")
    print("[C] Average rating by park and year")
    print("[D] Average rating per park by reviewer location (no input)")
    return _read_choice()


def display_visualise_data_menu():
    print("\nVisualise Data Menu")
    print("[A] Most reviewed parks (pie chart)")
    print("[B] Park ranking by nationality (top 10 bar chart)")
    print("[C] Most popular month by park (bar chart)")
    return _read_choice()


def display_export_menu():
    print("\nExport Data")
    print("Choose a format: TXT, CSV, JSON")


def ask_export_format():
    while True:
        fmt = input("Enter format (TXT/CSV/JSON): ").strip().upper()
        if fmt in ["TXT", "CSV", "JSON"]:
            return fmt
        print("Invalid format. Try again.")


def ask_export_filename():
    name = input("Enter output file name (example: output): ").strip()
    if name == "":
        name = "output"
    return name


def ask_park_name():
    return input("Please enter the park name: ").strip()


def ask_reviewer_location():
    return input("Please enter the reviewer location: ").strip()


def ask_year():
    while True:
        year_text = input("Please enter the year (example 2019): ").strip()
        if year_text.isdigit():
            return year_text
        print("Invalid year. Try again.")