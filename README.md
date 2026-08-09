# Weekly Motivation Email Automation

A simple Python automation project that sends a random motivational quote to an email address every Saturday. The program checks the current day, selects a random quote from a text file, and sends it automatically using Gmail's SMTP server.

## Features

* Checks the current day automatically
* Runs the email-sending process only on Saturday
* Selects a random motivational quote
* Reads quotes from a text file
* Sends the quote through Gmail SMTP
* Automates the process using Python

## Files

```text
Saturday-Motivation-Email/
│
├── main.py
├── quotes.txt
└── README.md
```

### `main.py`

Contains the main program logic for checking the day, selecting a quote, and sending the email.

### `quotes.txt`

Contains a collection of motivational quotes. The program randomly selects one quote from this file.

## Requirements

* Python 3.x
* Gmail account
* Gmail App Password

The following Python modules are used:

* `datetime`
* `random`
* `smtplib`

These modules are included with Python, so no additional installation is required.

## How It Works

1. The program gets the current date and time.
2. It checks the current day using `weekday()`.
3. If the day is Saturday, it reads the quotes from `quotes.txt`.
4. A random quote is selected.
5. The program connects to Gmail's SMTP server.
6. It securely starts a TLS connection.
7. It logs in using the email credentials.
8. The motivational quote is sent as an email.

## Example

If `quotes.txt` contains:

```text
Believe you can and you're halfway there.
Success is the sum of small efforts repeated every day.
Don't stop when you're tired. Stop when you're done.
```

The program randomly selects one quote and sends it as an email.

### Email

```text
Subject: Motivation for You

Believe you can and you're halfway there.
```

## Concepts Used

* Python
* `datetime` module
* `random` module
* `smtplib`
* File Handling
* Reading text files
* Random selection
* SMTP
* TLS encryption
* Email automation
* Conditional Statements

## Security

**Never store your email password or Gmail App Password directly in the Python source code.**

Use environment variables instead:

```python
import os

email = os.getenv("EMAIL")
password = os.getenv("EMAIL_PASSWORD")
```

This prevents sensitive credentials from being accidentally uploaded to GitHub.

Also add your environment file to `.gitignore`:

```text
.env
```

## Author

Vishnu K V
