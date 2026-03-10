# Zoom Prank Bot – Step-by-Step Setup Guide

This guide walks you through every step to get the Zoom prank bot running on your Windows PC. No coding experience needed.

---

## Part 1: Install Python

### Step 1.1: Download Python

1. Open your web browser and go to: **https://www.python.org/downloads/**
2. Click the yellow **"Download Python"** button.
3. Wait for the download to finish.

### Step 1.2: Install Python

1. Double-click the downloaded file (e.g. `python-3.12.x-amd64.exe`).
2. **Important:** Check the box that says **"Add python.exe to PATH"** at the bottom.
3. Click **"Install Now"**.
4. When it finishes, click **"Close"**.

### Step 1.3: Restart Your Computer

Restart your PC so Windows recognizes Python. (You can skip this if you're in a hurry, but it helps avoid issues.)

---

## Part 2: Install Google Chrome

The bot uses Chrome to join Zoom. You need Chrome installed.

1. Go to: **https://www.google.com/chrome/**
2. Download and install Chrome if you don't have it.

---

## Part 3: Install VB-Audio Virtual Cable (For Playing YouTube Audio in Zoom)

This creates a "virtual microphone" so the bot can play YouTube audio into the Zoom call.

### Step 3.1: Download VB-Cable

1. Go to: **https://vb-audio.com/Cable/**
2. Click **"Download"** for **VBCABLE_Driver**.
3. Download the version for your Windows (64-bit is most common).
4. Extract the ZIP file (right-click → "Extract All").

### Step 3.2: Install VB-Cable

1. Right-click **VBCABLE_Driver_x64.exe** (or the 32-bit version if needed).
2. Click **"Run as administrator"**.
3. Click **"Install Driver"**.
4. When it says "Driver installed", click **"OK"**.
5. Restart your computer if it asks you to.

### Step 3.3: Set VB-Cable as the Default Microphone (For the Bot)

1. Right-click the **speaker icon** in the Windows taskbar (bottom-right).
2. Click **"Sound settings"**.
3. Scroll to **"Input"** and click **"Choose a device for recording"**.
4. Select **"CABLE Output (VB-Audio Virtual Cable)"** as the default.
   - When you run the bot, Chrome will use this as the microphone, so Zoom will hear the YouTube audio.
   - When you're done with the bot, you can switch back to your real microphone.

---

## Part 4: Install FFmpeg (Required for YouTube Audio)

The bot needs FFmpeg to convert YouTube audio.

### Step 4.1: Download FFmpeg

1. Go to: **https://www.gyan.dev/ffmpeg/builds/**
2. Download **ffmpeg-release-essentials.zip**.
3. Extract it to a folder, e.g. `C:\ffmpeg`.
4. Inside, you'll see a folder like `ffmpeg-6.x-essentials_build`. Open it.
5. Copy the path, e.g. `C:\ffmpeg\ffmpeg-6.x-essentials_build\bin`.

### Step 4.2: Add FFmpeg to PATH

1. Press **Win + S** and search for **"Environment Variables"**.
2. Click **"Edit the system environment variables"**.
3. Click **"Environment Variables..."**.
4. Under **"User variables"**, select **"Path"** and click **"Edit"**.
5. Click **"New"** and paste the path to the `bin` folder (e.g. `C:\ffmpeg\ffmpeg-6.x-essentials_build\bin`).
6. Click **OK** on all windows.

---

## Part 5: Open the Zoom Prank Bot Folder

1. Press **Win + E** to open File Explorer.
2. Go to: `C:\Users\ivria\work\zoom-prank-bot`

---

## Part 6: Install the Bot’s Dependencies

### Step 6.1: Open a Terminal in the Project Folder

1. In File Explorer, go to the `zoom-prank-bot` folder.
2. Click in the address bar (where it shows the path), type `cmd`, and press **Enter**.
   - This opens Command Prompt in that folder.

### Step 6.2: Create a Virtual Environment (Recommended)

Type these commands one at a time and press **Enter** after each:

```
python -m venv venv
```

Then activate it:

```
venv\Scripts\activate
```

You should see `(venv)` at the start of the line.

### Step 6.3: Install Required Packages

```
pip install -r requirements.txt
```

Wait for it to finish. If you see any errors, make sure Python was installed with "Add to PATH" checked.

---

## Part 7: Run the Bot

### Step 7.1: Start the Bot

In the same terminal (with `venv` active), type:

```
python app.py
```

You should see:

```
Zoom Prank Bot - Open in browser: http://127.0.0.1:5000
```

### Step 7.2: Open the Web Interface

1. Open Chrome (or any browser).
2. Go to: **http://127.0.0.1:5000**

You should see the Zoom Prank Bot control panel.

---

## Part 8: How to Use It

### Join a Meeting

1. Paste a Zoom meeting link (e.g. `https://zoom.us/j/1234567890`) into **Zoom Meeting Link**.
2. Enter the name you want the bot to use in **Bot Display Name**.
3. (Optional) Upload an image for the profile picture.
4. Click **Join Meeting**.
5. A Chrome window will open and join the meeting. Wait 10–20 seconds.
6. If the meeting has a passcode, you may need to enter it manually in the Chrome window.

### Play YouTube Audio

1. Before or after joining, paste a YouTube link into **YouTube Link**.
2. Make sure **CABLE Output** is set as the default Windows microphone (see Part 3.3).
3. Click **Play Sound**.
4. The bot will download the audio and play it through the virtual microphone. Everyone in the Zoom call should hear it.

### Leave the Meeting

Click **Leave Meeting** to close the Chrome window and disconnect the bot.

---

## Troubleshooting

| Problem | Solution |
|--------|----------|
| "Python is not recognized" | Reinstall Python and check **"Add to PATH"**. Restart your PC. |
| "Could not find Chrome" | Install Chrome from https://www.google.com/chrome/ |
| "VB-Audio Virtual Cable not found" | Install VB-Cable (Part 3) and restart your PC. |
| "Could not download audio from YouTube" | Check the YouTube link. Make sure FFmpeg is installed and in PATH. |
| Zoom doesn't hear the audio | Set **CABLE Output** as the default Windows microphone (Part 3.3). |
| Bot doesn't join the meeting | Some Zoom meetings require a passcode—enter it manually in the Chrome window. |
| "Join" or "name" field not found | Zoom may have changed their page. Try again or check for updates to the bot. |

---

## Summary Checklist

- [ ] Python installed with "Add to PATH"
- [ ] Google Chrome installed
- [ ] VB-Audio Virtual Cable installed
- [ ] CABLE Output set as default Windows microphone (when using the bot)
- [ ] FFmpeg installed and added to PATH
- [ ] Dependencies installed (`pip install -r requirements.txt`)
- [ ] Bot started with `python app.py`
- [ ] Web interface opened at http://127.0.0.1:5000

---

**Important:** Use this bot responsibly. Respect others’ privacy and only use it in settings where pranks are appropriate and allowed.
