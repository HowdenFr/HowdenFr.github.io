# Baseball Player Analysis

A Streamlit application for grading Davidson baseball players using TrackMan and TruMedia data. The application accepts TrackMan and TruMedia CSV files, combines the data by batter, calculates player performance scores, and downloads an Excel analysis.

---

## Table of Contents

- [About](#about)
- [Features](#features)
- [Tech Stack](#tech-stack)
- [Architecture](#architecture)
- [Project Structure](#project-structure)
- [Getting Started](#getting-started)
- [Configuration](#configuration)
- [Security](#security)
- [How to Contribute?](#how-to-contribute)
- [What's Next?](#whats-next)
- [Author](#author)

---

## About

This project was created to help Davidson baseball coaches and analysts evaluate player batting performance across a set of games. It combines TrackMan pitch and batted-ball data with TruMedia player statistics, calculates run and pitch scores, and creates a downloadable Excel report.

The analysis includes total, run, pitch, and plate-appearance scores, as well as Chase%, InZoneWhiff%, maximum and 90th-percentile exit velocity, average exit velocity, launch angle, and xAVG. The application is intended as a coaching and analysis aid and is not a complete baseball analytics system.

## Features

- Upload multiple TrackMan CSV files and TruMedia CSV files through the Streamlit interface.
- Combine uploaded files and match Davidson batters with TruMedia records using the batter name and `entityKey`.
- Calculate run, pitch, damage-zone, and total scores from TrackMan data.
- Summarize player metrics by batter and export the analysis as an Excel workbook.
- Download the completed workbook from the application.
- Provide a simple browser-based interface for submitting data files and retrieving results.

**Application screen**
![Baseball Player Analysis app screen](pictures/app.png)

<!-- Insert an image of the app screen here: ![Baseball Player Analysis app screen](images/app-screen.png) -->
**Inspiration**
![Fordham_Player_Analysis_Excel_output](pictures/fordham_template.png)
**Final product**
![Baseball Player Analysis Excel output](pictures/final_product.png)

It should be noted that the color hue for the color are permanently set and were given to the developers as probable if not fabricated numbers. Thus more research is needed to for numbers which represent average, great, bad, etc. for the correct hue to display for each cell in the final product. 

<!-- Insert an image of the final Excel analysis here: ![Baseball Player Analysis Excel output](images/final-product.png) -->

**TruMedia export headers**
![Required TruMedia export headers](pictures/truMedia.png)

<!-- Insert an image showing the required TruMedia CSV headers here: ![Required TruMedia export headers](images/trumedia-headers.png) -->

The TruMedia export must include these column headers for the merge and report:

```text
entityKey,Chase%,InZoneWhiff%,MxExitVel,90thExitVel,ExitVel,Angle,xAVG
```

The TrackMan files must include the batter, team, pitch, result, batted-ball, and date fields used by `analysis.py`. Export the files as CSV before uploading them.

## Tech Stack

- Python 3 for data processing and score calculations.
- Streamlit for the browser-based application interface.
- pandas for reading, combining, merging, and summarizing CSV data.
- NumPy for numerical analysis support.
- openpyxl for creating the downloadable Excel workbook.

## Architecture

```mermaid
flowchart LR
    A[Streamlit file upload] --> B[Read TrackMan and TruMedia CSVs]
    B --> C[Combine files by source]
    C --> D[Merge Davidson batters with TruMedia]
    D --> E[Calculate batting performance scores]
    E --> F[Summarize player metrics]
    F --> G[Downloadable Excel workbook]
```

`app.py` provides the Streamlit interface for uploading files and downloading the finished workbook. `analysis.py` contains the data merge, batting performance calculations, and Excel output functions.

TrackMan batter names are converted to the format used for matching with the TruMedia `entityKey` field. The analysis filters TrackMan data to Davidson batters and calculates run, pitch, damage-zone, and plate-appearance scores before summarizing the results by player.

## Project Structure

```text
Game_Analysis/
├── app.py             # Streamlit interface and file upload workflow
├── analysis.py        # Data merge, player scoring, and Excel output
├── requirements.txt   # Python application dependencies
├── READ.md            # Project documentation
└── images/            # Optional README screenshots and examples
```

## Getting Started

You need Python 3 installed to run the application locally.

1. Clone the repository and move to the repository root:

   ```bash
   git clone https://github.com/HowdenFr/HowdenFr.github.io.git
   cd HowdenFr.github.io
   ```

2. Create and activate a virtual environment:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. Install the Python dependencies:

   ```bash
   pip install -r Game_Analysis/requirements.txt
   ```

4. Start the Streamlit application:

   ```bash
   streamlit run Game_Analysis/app.py
   ```

5. Open the local URL printed by Streamlit, upload the TrackMan and TruMedia CSV files, and select **Analyze**. When the analysis is complete, download the Excel workbook from the application.

The TrackMan and TruMedia files must contain compatible player names. The TruMedia CSV must include the required headers shown in the Features section. Use CSV exports for both data sources.

## Configuration

There is no separate application configuration file. TrackMan and TruMedia data files are selected in the Streamlit interface.

The analysis expects TrackMan fields including `Batter`, `BatterTeam`, `PlateLocHeight`, `PlateLocSide`, `PitchCall`, `KorBB`, `PlayResult`, `ExitSpeed`, `Angle`, `TaggedPitchType`, `RunsScored`, and `Date`. Only records with `BatterTeam` set to `DAV_WIL` are included in the merge.

The TruMedia CSV must contain `entityKey`, `Chase%`, `InZoneWhiff%`, `MxExitVel`, `90thExitVel`, `ExitVel`, `Angle`, and `xAVG`. `entityKey` is used to match the batter name generated from TrackMan. Column names should match the expected spelling and capitalization.

## Security

The application processes user-selected CSV files in the Streamlit session. Use trusted data sources, and do not upload credentials or sensitive information that is not needed for the analysis.

- There is no account system or application-level authentication.
- No user credentials are stored.
- The analysis workbook is generated for download by the application.
- Uploaded files should contain only data needed for baseball analysis.

If deploying publicly, use HTTPS and keep Streamlit and the Python dependencies current. Account-level MFA should be configured for GitHub, Streamlit, and other hosting accounts, but MFA is not implemented by this application.

## How to Contribute?

Contributions can improve data compatibility, scoring accuracy, user experience, testing, or documentation. A typical contribution workflow is:

1. Fork the repository and create a branch for the change.
2. Install the dependencies and run the application locally.
3. Test the analysis with representative TrackMan and TruMedia CSV exports.
4. Open a pull request that describes the affected analysis path and includes sample data headers when sharing them is permitted.

Useful improvements include stronger input validation, clearer reporting for unmatched player names, automated scoring tests, improved handling of missing data, and additional analysis metrics.

## What's Next?

- Add automated tests for CSV validation, player matching, and score calculations.
- Improve feedback for missing or incorrectly named data columns.
- Add reporting for batters that do not match a TruMedia `entityKey`.
- Provide a preview of the player analysis before download.
- Improve support for additional export formats and seasons.

## Author

- [@Frank_Howden](https://github.com/HowdenFr)
