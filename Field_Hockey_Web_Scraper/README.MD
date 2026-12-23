# Field Hockey Scout Web Scraper

A Streamlit application for scouting college field hockey teams by scraping penalty corner and play-by-play data from SideArm Sports websites. The application accepts a team's schedule URL and team name or acronym, visits the linked box scores, analyzes the penalty corner sequences, and downloads a text-based scouting report.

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

This project was created to help field hockey coaches and analysts quickly summarize penalty corner performance across a team's schedule. It scrapes box scores from college athletics websites built with SideArm Sports, identifies the scouted team and its opponents, and compares offensive and defensive penalty corner results.

The generated report includes corners taken and conceded, re-corners, shots and goals from corners, shot and goal conversion percentages, and player-level offensive shots and goals. The scraper is intended as a scouting aid and is not a complete game-analysis system.

## Features

- Enter a SideArm Sports team schedule URL and team name or acronym.
- Validate schedule URLs and team name inputs before starting the browser.
- Automatically detect box-layout and non-box-layout SideArm schedules.
- Visit the unique box score links found on the schedule.
- Scrape penalty corner totals and play-by-play entries.
- Attribute penalty corners, shots, and goals to the scouted team or its opponents.
- Count re-corners and results within a 12-second penalty corner sequence window.
- Display player-level shot and goal totals for penalty corners.
- Generate and download a human-readable `.txt` scouting report.
- Provide a Davidson College-themed Streamlit interface.

## Tech Stack

- Python 3 for the scraper and report engine.
- Streamlit for the browser-based application interface.
- Selenium with Chrome or Chromium for browser automation.
- ChromeDriver or Selenium Manager for WebDriver setup.
- Regular expressions for play parsing and team/player attribution.
- Streamlit Cloud-compatible system packages for Chromium deployment.

## Architecture

```mermaid
flowchart LR
    A[Streamlit form] --> B[url_decider.py]
    B --> C[Create headless Chrome WebDriver]
    C --> D[Detect SideArm schedule layout]
    D -->|Box layout| E[box_layout.py]
    D -->|Non-box layout| F[non_box_layout.py]
    E --> G[Scrape box scores and play-by-play]
    F --> G
    G --> H[penalty_corner_stats.py]
    H --> I[Penalty corner and player statistics]
    I --> J[Downloadable text report]
```

`scout_app.py` provides the Streamlit interface and validates the submitted URL and team name. `url_decider.py` creates a headless browser, detects the SideArm page layout, and sends the scrape to the matching layout module.

The layout modules collect box score links and play strings. `penalty_corner_stats.py` parses timestamps and play types, determines which team is attacking, tracks re-corners and results within a 12-second sequence window, and builds the final report text.

## Project Structure

```text
Field_Hockey_Web_Scraper/
├── scout_app.py               # Streamlit interface and form validation
├── url_decider.py             # Layout detection and scraper routing
├── box_layout.py              # Scraper for box-layout SideArm schedules
├── non_box_layout.py          # Scraper for non-box-layout SideArm schedules
├── penalty_corner_stats.py    # Play parsing and penalty corner report engine
└── README.MD                  # Project documentation
```

Repository-level runtime dependencies are defined in [`requirements.txt`](../requirements.txt), and the Linux browser packages used for deployment are listed in [`packages.txt`](../packages.txt).

## Getting Started

You need Python 3 and Chrome or Chromium installed. A matching ChromeDriver is recommended for local development, although Selenium Manager may provide it automatically when no system driver is found.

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
   pip install -r requirements.txt
   ```

4. Start the Streamlit application:

   ```bash
   streamlit run Field_Hockey_Web_Scraper/scout_app.py
   ```

5. Open the local URL printed by Streamlit, enter a SideArm schedule URL, and enter the team name or acronym exactly as it appears in the box score play-by-play.

Example schedule URL:

```text
https://bucknellbison.com/sports/field-hockey/schedule/2025
```

The scraper is designed for college field hockey schedules and box scores built with SideArm Sports. Websites using another layout or an unsupported page structure may not be scraped correctly.

## Configuration

There is no separate application configuration file. The schedule URL and scouted team name are entered in the Streamlit interface.

Browser startup is configured in `url_decider.py`. It:

- Runs Chrome in headless mode by default.
- Disables sandboxing and GPU rendering for server compatibility.
- Uses a 1920 × 1080 browser window.
- Searches for Chromium and ChromeDriver in common Linux paths.
- Falls back to Selenium Manager when a system ChromeDriver is not available.

The timeout for page loading is 20 seconds. The penalty corner sequence analysis currently uses a 12-second window for related shots, goals, and re-corners.

For Streamlit Cloud or another Linux host, ensure Chromium and ChromeDriver system packages are available, such as those listed in `packages.txt`.

## Security

The application accepts a user-provided URL and opens it in an automated browser. Use schedule and box score URLs from trusted websites, and do not enter credentials or sensitive information in the application.

- There is no account system or application-level authentication.
- No user credentials are stored.
- Reports are generated locally and offered as downloadable text files.
- Selenium data is loaded from publicly accessible athletics pages.
- Scraping should respect the target site's terms of use and robots policy.

If deploying publicly, use HTTPS and keep Streamlit, Selenium, Chrome, ChromeDriver, and system packages current. Account-level MFA should be configured for GitHub, Streamlit, and other hosting accounts, but MFA is not implemented by this application.

## How to Contribute?

Contributions can improve layout compatibility, parsing accuracy, user experience, testing, or documentation. A typical contribution workflow is:

1. Fork the repository and create a branch for the change.
2. Install the dependencies and run the application locally.
3. Test the scraper against supported SideArm schedule layouts.
4. Open a pull request that describes the affected scraper path and includes a sample source URL when sharing it is permitted.

Useful improvements include support for additional schedule layouts, stronger handling of overtime and canceled games, retry and timeout behavior for unavailable pages, automated parser tests, and clearer reporting for unsupported page structures.

## What's Next?

- Add automated tests for layout detection and play parsing.
- Improve handling of additional SideArm schedule and box score variations.
- Improve overtime and incomplete-box-score handling.
- Add progress reporting while all schedule box scores are being scraped.
- Separate browser setup and scraping dependencies for easier local development.
- Add a preview of the report before download.

## Author

- [@Frank_Howden](https://github.com/Frank_Howden)
