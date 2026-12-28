# NIGEL Rainfall Monitor

A small Python/Tkinter desktop exercise for entering and summarising 30 daily rainfall values. It runs locally and has no external service or package dependency.

> **Project status:** Educational prototype only. Its rainfall bands are hard-coded program rules, not an official meteorological or flood-warning standard. Do not use them to make safety, crop or emergency decisions.

## Contents

- [Project goals](#project-goals)
- [Architecture and features](#architecture-and-features)
- [How it works](#how-it-works)
- [Setup and testing](#setup-and-testing)
- [Screenshot](#screenshot)
- [Security and precautions](#security-and-precautions)
- [Limitations](#limitations)
- [Context and value](#context-and-value)
- [Possible improvements](#possible-improvements)

## Project goals

1. Practise collecting numeric input in a desktop GUI and validating it.
2. Calculate a simple summary over a fixed 30-day set of readings.
3. Present a basic rule-based classification, while making its thresholds visible and testable.

## Architecture and features

The project is one Python file, `Rainfall  Monitor.py`, using Tkinter/ttk for the interface and Python’s `random` module for demo values. It does not use a database, network service, or external dependency.

- Thirty entry boxes accept rainfall amounts in millimetres from **0 to 60 inclusive**.
- On startup, each box is pre-filled with a randomly generated demo value. These are not measured rainfall records; replace all values with observations before interpreting the output.
- **Analyze Data** validates all entries and displays total rainfall, average per day, number of wet days and a month label.
- A “wet day” in this code means rainfall **greater than 30 mm** (exactly 30 mm is not counted).
- **Fill Random** replaces the values with new random demo amounts; **Clear All** empties the fields.

### Classification implemented in the source

| Total for the 30 entered days | Displayed label |
|---:|---|
| `<= 300 mm` | `Dry` |
| `> 300 mm` and `< 600 mm` | `Normal` |
| `>= 600 mm` | `Flood-risk` |

These are literal code thresholds, not a locally validated definition of drought, a normal month or flood risk. The label `Flood-risk` must not be interpreted as a flood forecast.

## How it works

1. Launching the app creates the window and generates 30 random values between 0 and 60 mm, rounded to one decimal place.
2. When **Analyze Data** is clicked, the program checks each entry can be parsed as a number within that range. The analysis stops at the first invalid value and shows an error.
3. For valid input, it sums all 30 readings, divides by 30 for the average, counts entries strictly greater than 30 mm, and applies the thresholds above.
4. Results appear in the window and a completion dialog. Values are held in memory only; the app does not save an observation file.

## Setup and testing

### Requirements

- Python 3.8 or later (as stated by the original project README).
- Tkinter, normally included with standard Python installations.
- No third-party packages.

### Run

Clone or download this repository, open a terminal in its folder, and run:

```bash
python "Rainfall  Monitor.py"
```

On Windows, `py "Rainfall  Monitor.py"` may be used instead. If Tkinter is unavailable, check the Python installation; the application requires a graphical desktop session.

### Manual checks

No automated test suite is included. Before relying on a change, manually try:

- `0`, `30`, `30.1` and `60` as input values, and verify the wet-day rule.
- Empty text, letters, a negative value, and a value above 60; each should be rejected.
- Totals at `300`, just above `300`, just below `600`, and `600` to verify classification boundaries.
- **Fill Random** and **Clear All**, then confirm random pre-filled data is replaced before any real interpretation.

These are suggested checks, not test results claimed by this README.

## Screenshot

The repository includes `screenshot.png`:

![NIGEL Rainfall Monitor GUI](screenshot.png)

## Security and precautions

- The program runs locally and makes no network requests; it does not ask for names or accounts.
- The app does not save values, but avoid capturing or sharing screenshots containing private records or identifying locations if the project is later extended.
- Do not present random values as observed measurements, or the built-in classification as an official alert or forecast.

## Limitations

- The period is always exactly 30 entries; the app does not associate readings with calendar dates, a station, a location or an observation source.
- There is no persistence, export, unit conversion, charting, missing-data handling or multiple-month comparison.
- The threshold values and names are hard-coded and have no stated scientific or local validation.
- The `Flood-risk` label can overstate what a simple 30-day total can establish. It does not examine intensity over time, drainage, river levels, geography or forecast conditions.
- No automated tests or calibration data are included.

## Context and value

This is a beginner-friendly demonstration of GUI input, validation, aggregation and conditional logic. It can serve as a starting point for a more careful rainfall-recording tool, but the current labels are not a decision-support product for farmers, weather services or emergency responders.

## Possible improvements

- Rename or reframe the classification as an explicitly illustrative rule until locally sourced thresholds are established.
- Start with blank inputs or clearly label all generated values as demo data, and add a confirmation before analysing unchanged sample values.
- Add date, station/location and source fields, plus CSV export and a clear way to manage missing observations.
- Separate calculations from the GUI and add automated unit tests for validation and threshold boundaries.
- Consult qualified local meteorological and agricultural experts before publishing any operational thresholds or risk labels.
