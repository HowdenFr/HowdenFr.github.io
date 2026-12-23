# U.S. Hurricane Frequency Data Visualization

A Davidson College CSC-362 final project exploring the history and inland impact of hurricanes affecting the United States. The interactive visualization uses historical storm data to help users explore how hurricane activity and its geographic footprint vary over time. It is an educational visualization, not a climate attribution study.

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

This project was created as a final college project by two Davidson College students. It visualizes U.S. hurricane activity using the HURDAT2 dataset from the National Hurricane Center (NHC) and NOAA. The data in the current project covers 1851–2024 (rather than 1870–2025) and includes storm locations and characteristics. The goal is to make long-term patterns and the geographic impact of hurricanes easier to explore; the visualization alone does not establish that climate change caused any particular trend.

## Features

- Interactive map of U.S. states with hurricane frequency shading.
- Filter activity by a selected year range (1851–2024), with a minimum 10-year span.
- Animate through time ranges or move backward and forward between them.
- View the number of storms and the five most active years for the selected range.
- Search for a storm by name and year, display its path, and step or play through its track.
- Inspect storm date, maximum sustained wind, and classification.
- Intro.js walkthrough to explain the map controls and visualization.
- A data section and a limitations note are available in the page.

## Tech Stack

- HTML5 and CSS3 for the page and styling.
- JavaScript with D3.js v6 for data loading and visualization.
- TopoJSON for the state map geometry.
- Turf.js and Intro.js loaded from jsDelivr CDNs.
- Static JSON, CSV, and TopoJSON files for the prepared hurricane and geographic data.
- Python and pandas in the optional data-cleaning script.

## Architecture

```mermaid
flowchart LR
    A[HURDAT2 source data] --> B[Prepared hurricane JSON and CSV]
    C[State TopoJSON] --> E[index.html]
    B --> E
    E --> F[main.js loads data and wires controls]
    F --> G[map.js renders map and hurricane tracks with D3]
    G --> H[Interactive map, filters, summaries, and storm details]
    I[Intro.js and Turf.js CDNs] --> E
```

The browser loads the local state geometry and `data/hurricanes.json`. `js/main.js` connects the data to the page controls and the `map` implementation in `js/map.js`; D3 renders the map and storm information. The page also loads Intro.js and Turf.js from jsDelivr. The Python script is a separate, optional data-preparation utility; it is not needed to run the visualization.

## Project Structure

```text
CSC-362-Data-Vis-Final-Project/
├── index.html                 # Page structure and control elements
├── css/
│   └── style.css              # Page styles
├── data/
│   ├── hurricanes.json        # Storm records used by the visualization
│   ├── Hurricane_Data_Final.csv
│   ├── original.json
│   ├── state-capitals.json
│   └── states-10m.json        # U.S. state map geometry
├── js/
│   ├── d3.v6.min.js           # Local D3 library
│   ├── main.js                # Loads data and handles user interactions
│   ├── map.js                 # Map and hurricane visualization
│   └── topojson.v3.js          # Local TopoJSON library
└── python/
    └── excel sheet filter.py  # Optional hurricane spreadsheet cleanup script
```

## Getting Started

You need a modern web browser and a local static web server. No Node.js build step or package installation is required. Because the page fetches local JSON files, serve it over HTTP rather than opening `index.html` directly with `file://`.

1. Clone the repository and move into the project directory:

   ```bash
   git clone https://github.com/HowdenFr/HowdenFr.github.io.git
   cd HowdenFr.github.io/CSC-362-Data-Vis-Final-Project
   ```

2. Start a local server using Python 3:

   ```bash
   python3 -m http.server 8000
   ```

   Alternatively, open the repository in Visual Studio Code and use the Live Server extension.

3. Open [http://localhost:8000](http://localhost:8000) in your browser.

The optional Python cleanup script is intended to process an Excel workbook named `data/Hurricane Dataset.xlsx`. That workbook is not included in the current project files. To run the script, provide the source workbook and install Python 3 with `pandas` and an Excel reader such as `openpyxl`.

## Configuration

There is no application configuration file or build configuration. The visualization loads its data using paths relative to `index.html`, so run the server from this project directory and keep the `data/`, `js/`, and `css/` folders in place. Intro.js and Turf.js are fetched from jsDelivr, so an internet connection is needed for those CDN-hosted libraries. The displayed year range and some summary text are currently defined in the JavaScript source.

## Security

The project is a static, client-side visualization. It has no user accounts, authentication, MFA, backend API, or server-side data processing. Do not enter or store sensitive information in it. If deploying publicly, serve it over HTTPS and keep dependencies current. MFA would need to be configured for the hosting or source-control account; it is not implemented by this application.

## How to Contribute?

Contributions can improve the visualization, accessibility, data workflow, or documentation. A typical contribution workflow is:

1. Fork the repository and create a branch for your change.
2. Make and test the change locally using the static server described above.
3. Open a pull request with a summary and screenshots when a visual change is involved.

Ideas include modernizing the UI, migrating the visualization to React, and designing a reliable data-update pipeline. To publish the site, configure GitHub Pages or another static host to serve the project directory, then verify the published page and its JSON data requests. An automated weather or hurricane data service would need a documented upstream source, refresh schedule, validation, and error handling; the current visualization uses static prepared files and does not provide a live API.

## What's Next?

- Publish the project on a web server so it is accessible to others.
- Improve the interface and consider a React-based implementation.
- Explore an automated, maintained source for up-to-date hurricane information.
- Add appropriate account-level MFA if contributors or maintainers need it; application login is not currently part of the project.

## Author

- [@taft_harrell](https://github.com/taft_harrell)
- [@Frank_Howden](https://github.com/Frank_Howden)
