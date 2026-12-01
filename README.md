# BTAOo (LAN Messenger)

Serverless LAN chat for Windows offices, with Super Admin IP approval. Python + tkinter, no internet needed.

## Features
- Private chat and group chat, online/offline status (auto discovery over UDP broadcast)
- File sharing, picture sharing, Excel cell copy/paste (arrives as a table), screenshot crop, live screen sharing
- **Super Admin**: only IPs approved by the admin can join
- Window docked to the right edge of the screen, 2.5 inches wide
- A different font and colour for every user (assigned by the admin)
- Password for install, exit, settings, admin panel and uninstall
- Message history (SQLite), popup + beep notifications, optional "auto-open window on new message"

## Quick start
1. Run it on the **Super Admin PC** first: choose "Yes, Super Admin" and set a password.
2. Run it on the other PCs: enter a name, the Admin PC's IP address and the admin's password.
3. In the admin's 👑 panel, **Approve** the new IPs.
4. Allow **UDP 50500** and **TCP 50501** in the firewall (Private network).

## Run from source
```
pip install -r requirements.txt
python lan_messenger.py
```

## Build the .exe
**Option A - GitHub (no Windows PC needed):**
Push the repo, then go to *Actions -> Build BTAOo Windows EXE -> Run workflow*. When it finishes,
download the `BTAOo-exe` artifact. Or push a tag (`git tag v1.0 && git push --tags`)
and the exe is attached to *Releases* automatically.

**Option B - on a Windows PC:** run `build_exe.bat`; the output is `dist\BTAOo.exe`.

## Settings in `lan_messenger.py`
| Name | Default | Meaning |
|---|---|---|
| `APP_NAME` | `BTAOo` | app name shown everywhere (title, header, autostart) |
| `DOCK_INCHES` | `2.5` | window width in inches |
| `CHECKBOX_NEEDS_PASSWORD` | `True` | ask for the password when the auto-open checkbox is changed |

## Notes
- Data is stored in `%USERPROFILE%\.lan_messenger`.
- Messages are not encrypted. Offline users do not receive messages.
- A user can still kill the app from Task Manager; Python cannot prevent that.
- Unsigned PyInstaller exes are sometimes flagged by antivirus. Whitelist it, or sign the exe.

## Icon
The icon is drawn by the code itself (`make_icon`). `python lan_messenger.py --make-icon` writes `btaoo.ico` (used by the exe build).

## Changing the admin password
Settings -> *Change admin password*: enter the current password, then the new one twice. Users' PCs receive the new password automatically while they are online.
