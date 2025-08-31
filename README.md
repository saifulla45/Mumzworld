# Mumzworld Mobile Automation Framework

This is a basic mobile automation framework for the Mumzworld app using Python, Appium 2.0, and pytest. It supports both Android and iOS platforms and uses the Page Object Model design pattern.

## Prerequisites

- Python 3.7+
- Appium server running (https://appium.io/)
- Android/iOS emulator or real device
- App should be installed in the device

## Setup

1. Clone this repository.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Start the Appium server:
   ```bash
   appium
   ```

## Running Tests

Run tests with pytest, specifying platform and app path:

```bash
pytest -v -k --platform=android --deviceName="Android Emulator"
```

For iOS:

```bash
pytest --platform=ios --deviceName="iPhone Simulator"
```

## Project Structure

- `pages/` - Page Object classes
- `tests/` - Test cases
- `conftest.py` - Pytest fixtures and driver setup
- `requirements.txt` - Python dependencies
