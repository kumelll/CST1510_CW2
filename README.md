# CST1510_CW2 - COVID-19 Global Data Dashboard

[![Python](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/built%20with-Streamlit-ff4b4b.svg)](https://streamlit.io/)

[Live App](https://cst1510cw2-7vuub3xwbobbsfguggbatp.streamlit.app/) · [Demo Video](https://link-to-video)

<img src="docs/dashboard.png" alt="Dashboard screenshot" width="800">

## Project Overview

This application makes it easy to explore, filter, analyse, and manage global COVID-19 country-level statistics—including total and daily cases, deaths, recoveries, active and critical cases, per-million rates, and population by continent—in one place. It is built with Python and Streamlit for students, researchers, and anyone who wants a clear, interactive way to inspect and query pandemic data without manually wrangling raw JSON or CSV files.

The dataset is collected from the [disease.sh Open Disease Data API](https://disease.sh/v3/covid-19/countries), cleaned using pandas, and stored locally in an SQLite database.

## Features

- **Secure login** - Registration and sign-in with bcrypt-hashed passwords and session protection.
- **SQLite database** - Full CRUD (Create, Read, Update, Delete) using parameterised queries.
- **Data page** - Interactive filters, metrics, and charts built with Streamlit.
- **AI chat page** - Ask questions about the data using *(name the AI service)*.
- **External data** - Fetched and loaded automatically from the [disease.sh COVID-19 API](https://disease.sh/v3/covid-19/countries).

## Tech Stack

| Area | Tools |
|---|---|
| Language | Python 3.11 |
| Web app | Streamlit |
| Database | SQLite |
| Security | bcrypt, Streamlit secrets |
| Data | pandas, requests |
| AI | *(e.g. OpenAI / Gemini API)* |

## Data Source

The COVID-19 dataset was collected from the disease.sh Open Disease Data API.

https://disease.sh/v3/covid-19/countries

The dataset includes country-level statistics across key metrics:

- Total and daily cases
- Deaths
- Recoveries
- Active and critical cases
- Per-million rates
- Population by continent

## Installation

Ensure that Python 3.11+ and Git are installed on your computer.

### 1. Clone the repository

```bash
git clone [https://github.com/kumelll/CST1510_CW2.git](https://github.com/kumelll/CST1510_CW2.git)
```

### 2. Open project folder

```bash
cd CST1510_CW2
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

Windows (PowerShell):

```powershell
.\.venv\Scripts\Activate.ps1
```

macOS / Linux:

```bash
source .venv/bin/activate
```

### 5. Install the required libraries

```bash
pip install -r requirements.txt
```

### 6. Configuration

API keys are stored in `.streamlit/secrets.toml`. **Never commit this file.**

```toml
# Add your API key here
```

## How to Run the Application

### 1. Fetch the dataset

```bash
python fetch_data.py
```

This command downloads the latest COVID-19 data from the API into the `DATA/` folder.

### 2. Load the dataset into the database

```bash
python load_data.py
```

This command cleans the dataset, creates the SQLite database, and loads the records into the database tables.

### 3. Launch the Streamlit application

```bash
streamlit run main.py
```

The application will open in your default web browser.

### 4. Access the application

1. **Register** a new account and **log in**.
2. Open the **Data** page to explore, filter, and chart the data.
3. Add, edit, or delete records.
4. Open the **Chat AI** page to ask questions about the data.

<img src="docs/login_page.png" alt="Login page" width="400"> <img src="docs/ChatAi.png" alt="Chat AI page" width="400">

## Project Structure

The project is divided into different files and folders, each responsible for a specific task.

| File / Folder | Purpose |
|---|---|
| `main.py` | Streamlit entry point (login / home). |
| `pages/1_Data.py` | Data dashboard, charts, and CRUD operations. |
| `pages/2_Chat_AI.py` | AI chat assistant for querying the data. |
| `app_model/db.py` | Establishes the SQLite database connection. |
| `app_model/schema.py` | Database table definitions. |
| `app_model/users.py` | Handles user registration, login, and password hashing. |
| `app_model/records.py` | CRUD functions for COVID-19 records. |
| `DATA/` | Stores the raw data and local SQLite database file. |
| `fetch_data.py` | Downloads data from the disease.sh API. |
| `load_data.py` | Cleans data and loads it into SQLite. |
| `.streamlit/secrets.toml` | Stores API keys (not committed). |
| `requirements.txt` | Lists the required Python libraries. |
| `.gitignore` | Prevents sensitive and unnecessary files from being committed. |
| `README.md` | Provides project information and installation instructions. |

## Security

- Passwords are hashed and salted with **bcrypt**; plain-text passwords are never stored.
- All SQL uses **parameterised queries** to prevent SQL injection.
- API keys are kept in `.streamlit/secrets.toml`, which is listed in `.gitignore`.
- Protected pages check `st.session_state` and redirect logged-out users to the login page.

## Testing Instructions

The following manual tests can be performed to check whether the application is working correctly.

| Test No. | Test Description | Expected Results |
|---|---|---|
| 1 | Access the Data or Chat AI page without logging in. | Access is restricted and the user is redirected to the login page. |
| 2 | Register a new account using valid details. | The account is successfully created with a bcrypt-hashed password. |
| 3 | Log in using an incorrect password. | An error message is displayed. |
| 4 | Log in using the correct credentials. | The user can access all protected pages. |
| 5 | Filter and view charts on the Data page. | Metrics and charts update for the selected filters. |
| 6 | Add a new record on the Data page. | The new record appears in the database and data table. |
| 7 | Edit an existing record on the Data page. | The updated value is saved and displayed. |
| 8 | Delete a test record on the Data page. | The record is successfully removed from the database. |
| 9 | Ask a question on the Chat AI page. | The AI assistant responds using the dataset context. |

## Deployment

To deploy on **Streamlit Community Cloud**:

1. Push the repository to GitHub.
2. Create a new app at [share.streamlit.io](https://share.streamlit.io) and select `main.py`.
3. Paste the contents of `secrets.toml` under *Settings → Secrets*.

**Live App:** https://cst1510cw2-7vuub3xwbobbsfguggbatp.streamlit.app/

## Acknowledgements

- **Data:** [disease.sh – Open Disease Data API](https://disease.sh/v3/covid-19/countries)
- **Libraries:** [requests](https://docs.python-requests.org/en/latest/index.html), [Streamlit](https://docs.streamlit.io/), [bcrypt](https://pypi.org/project/bcrypt/), [pandas](https://pandas.pydata.org/)
- **Generative AI:** *"Used for debugging database connectivity issues and troubleshooting database connection errors."*

## Author

**Kumel Aziz Shaikh**  
Student ID: M01141279  
GitHub: [https://github.com/kumelll/CST1510_CW2](https://github.com/kumelll/CST1510_CW2)  
Built for **CST1510**, Middlesex University.
