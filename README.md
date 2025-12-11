# Mover 🚶

A subtle Windows application that reminds you to move every 45 minutes with gentle toast notifications.

## Features

- **Smart Notifications**: Sends a subtle toast notification every 45 minutes
- **Do Not Disturb Aware**: Automatically pauses when Windows Focus Assist is enabled
- **Screen Sharing Detection**: Won't interrupt you during presentations or video calls
- **Lightweight**: Runs silently in the background with minimal resource usage
- **Autostart Support**: Can be configured to start automatically with Windows

## Quick Start

### Step 1: Build the Executable

1. Open a terminal in the Mover folder
2. Run the build script:
   ```batch
   .\build.bat
   ```
   This will create `dist\Mover.exe`

### Step 2: Run the Application

Simply double-click `dist\Mover.exe` to start the reminder service.

### Step 3: Add to Windows Startup (Optional)

**Option A: Using the Setup Script**

```powershell
.\setup.ps1 -Install
```

**Option B: Manual Method**

1. Press `Win + R`
2. Type `shell:startup` and press Enter
3. Copy `dist\Mover.exe` to the opened folder

## Commands

| Command                  | Description               |
| ------------------------ | ------------------------- |
| `.\build.bat`            | Build the executable      |
| `.\setup.ps1 -Install`   | Add to Windows startup    |
| `.\setup.ps1 -Uninstall` | Remove from startup       |
| `.\setup.ps1 -Status`    | Check installation status |

## How It Works

1. **Timer**: Waits 45 minutes between reminders
2. **Status Check**: Before showing a notification, checks:
   - Windows Focus Assist / Do Not Disturb mode
   - Screen sharing / Presentation mode
3. **Notification**: If conditions allow, shows a friendly toast reminder
4. **Repeat**: Goes back to waiting for the next interval

## Requirements

- Windows 10 or 11
- Python 3.7+ (only for building)
- PyInstaller (installed automatically by build script)

## Troubleshooting

**Notifications not appearing?**

- Check that Windows notifications are enabled
- Ensure Focus Assist is not blocking Mover

**Want to stop the application?**

- Right-click the system tray → Task Manager
- Find "Mover" and end the task

**Change the interval?**

- Edit `mover.py` and change `INTERVAL_SECONDS = 45 * 60` to your preferred value

## License

Free to use and modify for personal use.
