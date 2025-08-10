# Birthday Email Automation

This Python script automatically sends birthday wishes via email based on a CSV file of birthdays.

## Features

- Reads birthdays from `birthdays.csv`
- Sends personalized birthday emails using Gmail SMTP
- Logs sent wishes to avoid duplicate emails on the same day
- Uses environment variables to securely manage email credentials

## Setup

1. Clone this repo

2. Create a `.env` file in the project root with:

   ```env
   email=your_email@gmail.com
   password=your_gmail_app_password
3. Prepare birthdays.csv with columns: name,email,date (date format: YYYY-MM-DD)

4. Install dependencies:
    '''bash
    pip install pandas python-dotenv

## Usage
Run the script:
 python autoscript.py
Schedule it with cron or run on startup for automatic daily birthday wishes.

