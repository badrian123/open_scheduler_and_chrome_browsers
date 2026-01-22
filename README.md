# open_scheduler_and_chrome_browsers

## Overview

This project is a Python automation script designed to streamline how you launch and manage multiple Google Chrome windows and tabs. Instead of manually opening browsers, typing URLs, and arranging windows on your screen every time you work, this script automates the entire setup process.


---

## Features

- **Launch Multiple Chrome Windows**
  - Open several Chrome instances at once
  - Each window can contain multiple predefined tabs (URLs)

- **Custom Window Positioning**
  - Automatically move and resize Chrome windows
  - Position browsers on specific areas of your display or across multiple monitors

- **Persistent Workflow Setup**
  - Reload previously used tabs
  - Maintain consistent workspace layouts between script runs

---

## Requirements
- Python 3.x
- Google Chrome (installed locally)
- Windows 

---
## services.json Configuration

The `services.json` file controls how Chrome windows are launched, positioned, and what tabs are opened. Each object inside the `services` array represents **one Chrome window instance**.

By adding more objects, you can automatically launch multiple Chrome windows at once — each with its own tabs, screen position, and profile.

It is important to note that the value for key `"profile" ` must be unique for each service entry. If multiple services share the same profile name, the script will close those opened browsers.

### Example Configuration

```json
{
  "services": [
    {
      "profile": "sheets",
      "url": [
        "https://www.example.com",
        "https://www.example.com"
      ],
      "x": 3840, #X-Cordinate position for where chrome window will be placed on screen.
      "y": 200, #Y-Cordinate position for where chrome window will be placed on screen.
      "w": 1096, #Desired width for chrome window browser to be in.
      "h": 630 #Desired height for chrome window browser to be in.
    }
  ]
}
```
---

## License

MIT License (or update based on your preference)

