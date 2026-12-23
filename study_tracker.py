"""Weekly Study Time Tracker - a menu-driven study log."""
import csv
import os

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

FOLDER = os.path.dirname(os.path.abspath(__file__))
CSV_FILE = os.path.join(FOLDER, "study_log.csv")
COLUMNS = ["day", "subject", "minutes"]
DAYS = {1: "Mon", 2: "Tue", 3: "Wed", 4: "Thu", 5: "Fri", 6: "Sat", 7: "Sun"}


class StudySession:
    """One study session."""

    def __init__(self, day, subject, minutes):
        self.day = day
        self.subject = subject
        self.minutes = minutes

    def to_row(self):
        return [self.day, self.subject, self.minutes]


def get_day():
    while True:
        try:
            day = int(input("Day (1=Monday ... 7=Sunday): "))
            if 1 <= day <= 7:
                return day
            print("Error: day must be between 1 and 7.")
        except ValueError:
            print("Error: day must be a whole number.")


def get_subject():
    while True:
        subject = input("Subject: ").strip()
        if subject:
            # "python" and "Python" are treated as the same subject
            return subject[0].upper() + subject[1:]
        print("Error: subject cannot be empty.")


def get_minutes():
    while True:
        try:
            minutes = int(input("Minutes studied: "))
            if minutes > 0:
                return minutes
            print("Error: minutes must be greater than 0.")
        except ValueError:
            print("Error: minutes must be a positive whole number.")


def add_session():
    session = StudySession(get_day(), get_subject(), get_minutes())
    try:
        new_file = not os.path.exists(CSV_FILE) or os.path.getsize(CSV_FILE) == 0
        with open(CSV_FILE, "a", newline="") as file:
            writer = csv.writer(file)
            if new_file:
                writer.writerow(COLUMNS)
            writer.writerow(session.to_row())
        print("Session saved.")
    except OSError as error:
        print(f"Error: could not save the session ({error}).")


def load_data():
    """Return the saved sessions as a DataFrame, or None if unavailable."""
    try:
        data = pd.read_csv(CSV_FILE)
        if data.empty:
            print("No sessions saved yet. Choose option 1 to add one.")
            return None
        if list(data.columns) != COLUMNS:
            raise ValueError("the header must be day,subject,minutes")
        data = data.astype({"day": int, "subject": str, "minutes": int})
        if not data["day"].between(1, 7).all() or (data["minutes"] <= 0).any():
            raise ValueError("a day or minutes value is out of range")
        return data
    except FileNotFoundError:
        print("study_log.csv was not found. Add a session to create it.")
    except pd.errors.EmptyDataError:
        print("study_log.csv is empty. Add a session first.")
    except (ValueError, TypeError, OSError) as error:
        print(f"Error: could not read study_log.csv ({error}).")
    return None


def view_sessions():
    data = load_data()
    if data is not None:
        print("\n--- Saved Sessions ---")
        print(data.to_string(index=False))


def show_summary():
    data = load_data()
    if data is None:
        return
    minutes = np.array(data["minutes"])
    longest = data.iloc[np.argmax(minutes)]

    print("\n--- Study Summary ---")
    print(f"Total study time : {np.sum(minutes)} minutes")
    print(f"Average session  : {np.mean(minutes):.2f} minutes")
    print(f"Longest session  : {np.max(minutes)} minutes "
          f"({longest['subject']}, {DAYS[longest['day']]})")

    print("\nTotal minutes by subject:")
    print(data.groupby("subject")["minutes"].sum().to_string())
    print("\nTotal minutes by day:")
    print(data.groupby("day")["minutes"].sum().to_string())


def show_charts():
    data = load_data()
    if data is None:
        return
    by_subject = data.groupby("subject")["minutes"].sum()
    by_day = data.groupby("day")["minutes"].sum().sort_index()

    try:
        plt.figure(figsize=(7, 4.5))
        bars = plt.bar(by_subject.index, by_subject.values, color="steelblue")
        plt.bar_label(bars)
        plt.title("Total Study Time by Subject")
        plt.xlabel("Subject")
        plt.ylabel("Total minutes")
        plt.tight_layout()
        plt.savefig(os.path.join(FOLDER, "chart_by_subject.png"), dpi=150)

        plt.figure(figsize=(7, 4.5))
        labels = [DAYS[day] for day in by_day.index]
        plt.plot(labels, by_day.values, marker="o", color="darkorange")
        plt.title("Total Study Time by Day")
        plt.xlabel("Day of week")
        plt.ylabel("Total minutes")
        plt.ylim(bottom=0)
        plt.grid(alpha=0.3)
        plt.tight_layout()
        plt.savefig(os.path.join(FOLDER, "chart_by_day.png"), dpi=150)

        print("Charts saved: chart_by_subject.png and chart_by_day.png")
        plt.show()
    except OSError as error:
        print(f"Error: could not save the charts ({error}).")
    finally:
        plt.close("all")


def main():
    actions = {"1": add_session, "2": view_sessions,
               "3": show_summary, "4": show_charts}
    while True:
        print("\n===== Weekly Study Time Tracker =====")
        print("1. Add a study session")
        print("2. View saved sessions")
        print("3. Show summary")
        print("4. Display charts")
        print("5. Exit")
        choice = input("Enter your choice (1-5): ").strip()
        if choice == "5":
            print("Goodbye! Keep studying.")
            break
        if choice in actions:
            actions[choice]()
        else:
            print("Error: please enter a number from 1 to 5.")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nProgram closed.")
