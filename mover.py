"""
Mover - A subtle reminder application to encourage movement
Sends toast notifications every 45 minutes, respecting DND mode and screen sharing
"""

import time
import ctypes
import subprocess
import sys
from datetime import datetime
from threading import Event

# Windows API constants
QUERY_USER_NOTIFICATION_STATE = 5
QUNS_NOT_PRESENT = 1
QUNS_BUSY = 2
QUNS_RUNNING_D3D_FULL_SCREEN = 3
QUNS_PRESENTATION_MODE = 4
QUNS_ACCEPTS_NOTIFICATIONS = 5
QUNS_QUIET_TIME = 6
QUNS_APP = 7

# Notification interval in seconds (45 minutes)
INTERVAL_SECONDS = 45 * 60

# List of reminder messages to rotate through
REMINDER_MESSAGES = [
    "Time to stretch! Your body will thank you. 🚶",
    "Quick movement break? Even a short walk helps! 💪",
    "Stand up and stretch - your health matters! 🌟",
    "Movement reminder: Take a brief walk! 🏃",
    "Desk break time! Move those muscles! ✨",
    "Your body needs movement - take a quick break! 🎯",
    "Stretch reminder: Get up and move around! 🌈",
    "Health check: Time for a movement break! ❤️",
]


def check_focus_assist_status():
    """
    Check Windows Focus Assist (Do Not Disturb) status.
    Returns True if notifications should be suppressed.
    """
    try:
        shell32 = ctypes.windll.shell32
        state = ctypes.c_int()
        result = shell32.SHQueryUserNotificationState(ctypes.byref(state))
        
        if result == 0:  # S_OK
            # Suppress notifications if not in "accepts notifications" state
            return state.value != QUNS_ACCEPTS_NOTIFICATIONS
        return False
    except Exception as e:
        print(f"[{datetime.now()}] Error checking Focus Assist: {e}")
        return False


def check_screen_sharing():
    """
    Check if screen is being shared by detecting common video conferencing apps
    in presentation/sharing mode.
    """
    try:
        # Check for presentation mode via Windows API (covers most cases)
        shell32 = ctypes.windll.shell32
        state = ctypes.c_int()
        result = shell32.SHQueryUserNotificationState(ctypes.byref(state))
        
        if result == 0 and state.value == QUNS_PRESENTATION_MODE:
            return True
        
        # Additional check: look for screen sharing indicators in common apps
        # This uses PowerShell to check for processes with specific window titles
        ps_script = '''
        $sharingApps = @(
            "Teams", "Zoom", "Webex", "Slack", "Discord", "Skype", 
            "Google Meet", "Microsoft Teams"
        )
        $sharingIndicators = @(
            "*sharing*", "*presenting*", "*screen share*", "*share screen*"
        )
        
        $windows = Get-Process | Where-Object {$_.MainWindowTitle -ne ""} | 
            Select-Object ProcessName, MainWindowTitle
        
        foreach ($window in $windows) {
            foreach ($indicator in $sharingIndicators) {
                if ($window.MainWindowTitle -like $indicator) {
                    Write-Output "SHARING"
                    exit
                }
            }
        }
        Write-Output "NOT_SHARING"
        '''
        
        result = subprocess.run(
            ["powershell", "-Command", ps_script],
            capture_output=True,
            text=True,
            timeout=5,
            creationflags=subprocess.CREATE_NO_WINDOW
        )
        
        return "SHARING" in result.stdout
        
    except Exception as e:
        print(f"[{datetime.now()}] Error checking screen sharing: {e}")
        return False


def send_toast_notification(title, message):
    """
    Send a Windows toast notification using PowerShell.
    """
    try:
        # PowerShell script to show toast notification
        ps_script = f'''
        [Windows.UI.Notifications.ToastNotificationManager, Windows.UI.Notifications, ContentType = WindowsRuntime] | Out-Null
        [Windows.Data.Xml.Dom.XmlDocument, Windows.Data.Xml.Dom.XmlDocument, ContentType = WindowsRuntime] | Out-Null

        $template = @"
        <toast duration="short">
            <visual>
                <binding template="ToastGeneric">
                    <text>{title}</text>
                    <text>{message}</text>
                </binding>
            </visual>
            <audio src="ms-winsoundevent:Notification.Default" />
        </toast>
"@

        $xml = New-Object Windows.Data.Xml.Dom.XmlDocument
        $xml.LoadXml($template)
        
        $appId = "Mover.MovementReminder"
        $toast = [Windows.UI.Notifications.ToastNotification]::new($xml)
        [Windows.UI.Notifications.ToastNotificationManager]::CreateToastNotifier($appId).Show($toast)
        '''
        
        subprocess.run(
            ["powershell", "-Command", ps_script],
            capture_output=True,
            timeout=10,
            creationflags=subprocess.CREATE_NO_WINDOW
        )
        print(f"[{datetime.now()}] Notification sent: {message}")
        return True
        
    except Exception as e:
        print(f"[{datetime.now()}] Error sending notification: {e}")
        return False


def should_show_notification():
    """
    Determine if a notification should be shown based on current system state.
    """
    if check_focus_assist_status():
        print(f"[{datetime.now()}] Skipping notification: Focus Assist/DND is active")
        return False
    
    if check_screen_sharing():
        print(f"[{datetime.now()}] Skipping notification: Screen sharing detected")
        return False
    
    return True


def main():
    """
    Main application loop.
    """
    print(f"[{datetime.now()}] Mover started - Movement reminders every 45 minutes")
    print(f"[{datetime.now()}] Will respect Do Not Disturb mode and screen sharing")
    print("-" * 60)
    
    message_index = 0
    stop_event = Event()
    
    try:
        while not stop_event.is_set():
            # Wait for the interval
            print(f"[{datetime.now()}] Next reminder in 45 minutes...")
            stop_event.wait(INTERVAL_SECONDS)
            
            if stop_event.is_set():
                break
            
            # Check if we should show notification
            if should_show_notification():
                message = REMINDER_MESSAGES[message_index % len(REMINDER_MESSAGES)]
                send_toast_notification("🚶 Movement Reminder", message)
                message_index += 1
            
    except KeyboardInterrupt:
        print(f"\n[{datetime.now()}] Mover stopped by user")
    except Exception as e:
        print(f"[{datetime.now()}] Error: {e}")
    finally:
        print(f"[{datetime.now()}] Mover shutting down...")


if __name__ == "__main__":
    main()
