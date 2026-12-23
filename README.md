# Weekly Study Time Tracker

A menu-driven Python application that helps a student record and analyse study time over one week. Built as a capstone project.

## Features

- Add study sessions with input validation
- Save sessions to a CSV file and view them later
- Total, average and longest session using NumPy
- Totals by subject and by day using Pandas
- Bar and line charts using Matplotlib
- Clear error messages for invalid input and a missing CSV file

## Files

| File | Purpose |
|---|---|
| `study_tracker.py` | The application |
| `study_log.csv` | 12 sample sessions |
| `chart_by_subject.png` | Total minutes by subject |
| `chart_by_day.png` | Total minutes by day |
| `README.md` | Project documentation |

## Student details

**Name:** Shivam Dhiman  
**Program:** B.Tech CSE (AI&ML)  
**Section:** C  
**Roll No.:** 2601730297

## Program plan

Goal: record one week of study sessions, save them, analyse and chart them.

| Field | Type | Rule |
|---|---|---|
| day | integer | 1 to 7 (1 = Monday) |
| subject | text | not empty |
| minutes | integer | greater than 0 |

| Menu option | Function |
|---|---|
| 1. Add a study session | add_session() |
| 2. View saved sessions | view_sessions() |
| 3. Show summary | show_summary() |
| 4. Display charts | show_charts() |
| 5. Exit | ends the loop in main() |

**Flow:** main() repeats the menu in a while loop, uses conditions to check the choice and calls the matching function. StudySession represents one record, which is stored as one row of study_log.csv.

## Setup and run

1. Install Python 3.9 or newer.
2. Install the libraries: `pip install numpy pandas matplotlib`
3. Keep study_tracker.py and study_log.csv in the same folder.
4. Run: `python study_tracker.py`
5. Choose options 1 to 5. Charts are saved as PNG files in the same folder; close the chart windows to return to the menu.

## Test results

### Test 1: valid entry

```
===== Weekly Study Time Tracker =====
1. Add a study session
2. View saved sessions
3. Show summary
4. Display charts
5. Exit
Enter your choice (1-5): 1
Day (1=Monday ... 7=Sunday): 7
Subject: Python
Minutes studied: 40
Session saved.
```

Pass. The session 7,Python,40 was appended to the CSV.

### Test 2: invalid minutes (abc, then -10)

```
===== Weekly Study Time Tracker =====
1. Add a study session
2. View saved sessions
3. Show summary
4. Display charts
5. Exit
Enter your choice (1-5): 1
Day (1=Monday ... 7=Sunday): 7
Subject: English
Minutes studied: abc
Error: minutes must be a positive whole number.
Minutes studied: -10
Error: minutes must be greater than 0.
Minutes studied: 30
Session saved.
```

Pass. Both were rejected with clear messages; 30 was then accepted.

### Test 3: missing CSV file

```
===== Weekly Study Time Tracker =====
1. Add a study session
2. View saved sessions
3. Show summary
4. Display charts
5. Exit
Enter your choice (1-5): 2
study_log.csv was not found. Add a session to create it.
```

Pass. A message was shown and the program did not crash.

## Charts

![By subject](chart_by_subject.png)

![By day](chart_by_day.png)

## Observations

1. Python received the most study time: 265 of 525 minutes (about 50%). English received only 80 minutes (about 15%), so it may need more time next week.
2. Friday was the busiest recorded day (110 minutes) and Monday the lightest (75 minutes). The other recorded days stayed between 80 and 90 minutes. No sessions were recorded on Sunday. 
