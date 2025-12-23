# Spam Friend Requests API

This is a standalone API that allows you to send friend requests from multiple accounts to a specific target user ID simultaneously.

## Features

- Uses all accounts from `account.json` to send friend requests concurrently
- Fast execution using multi-threading
- Configurable number of concurrent requests and delays
- Detailed results for each account's attempt

## Prerequisites

- Python 3.7 or higher
- pip (Python package installer)

## Installation

1. Clone or download this repository
2. Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Configuration

1. Add your accounts to `account.json` in the following format:

```json
[
  {
    "uid": "your_uid_here",
    "password": "your_password_here"
  },
  {
    "uid": "another_uid_here",
    "password": "another_password_here"
  }
]
```

## Usage

1. Start the server:

```bash
python server.py
```

2. Send spam friend requests by making a GET request to:

```
http://localhost:5000/spam_friend_requests?target_uid=TARGET_USER_ID
```

### Parameters

- `target_uid` (required): The user ID to send friend requests to
- `max_workers` (optional): Number of concurrent requests (default: 10)
- `delay` (optional): Delay between requests in seconds (default: 0.1)

### Example

```
http://localhost:5000/spam_friend_requests?target_uid=1234567890&max_workers=20&delay=0.05
```

## Response Format

The API returns a JSON response with the following structure:

```json
{
  "status": "completed",
  "target_uid": "1234567890",
  "total_accounts": 50,
  "successful_requests": 45,
  "failed_requests": 5,
  "results": [
    {
      "uid": 1234567890,
      "status": "success",
      "message": "success",
      "nickname": "User123"
    },
    {
      "uid": 1234567891,
      "status": "failed",
      "message": "HTTP 400"
    }
  ]
}
```

## Deployment

This API can be deployed to various platforms:

### Heroku

1. Create a `Procfile` with the content: `web: gunicorn server:app`
2. Deploy using the Heroku CLI

### Render

1. Create a web service
2. Set the build command to: `pip install -r requirements.txt`
3. Set the start command to: `python server.py`

### Local Deployment

Simply run `python server.py` and the server will start on port 5000.

## Security Note

⚠️ **Important**: This tool is intended for educational purposes and authorized testing only. Please ensure you have permission before using it and comply with the platform's terms of service.