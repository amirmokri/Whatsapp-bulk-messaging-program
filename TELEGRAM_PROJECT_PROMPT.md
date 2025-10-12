# 🚀 COMPLETE PROJECT PROMPT FOR TELEGRAM BULK SENDER

**Copy and paste this entire prompt into a new Cursor AI chat to create a professional Telegram bulk messaging application.**

---

## 📋 PROJECT SPECIFICATION

Create a **professional, world-class desktop application** for Telegram bulk messaging with the exact same quality, design, and functionality as the WhatsApp Pro Sender project. This should be a complete, production-ready application.

---

## 🎯 CORE FUNCTIONALITY REQUIREMENTS

### **1. Contact/User Analysis**
- Check if usernames/phone numbers exist on Telegram
- Validate user accounts before sending
- Display results in a table with color-coded status:
  - ✅ Green: Valid Telegram user
  - ❌ Red: Invalid/not found
- Export analysis results to CSV

### **2. Text Message Sending**
- Send bulk text messages to multiple users
- Support for:
  - Plain text
  - Markdown formatting (bold, italic, code)
  - Emojis
- Message preview before sending
- Character counter
- Configurable delays between messages (3-30 seconds)

### **3. Media Sending**

#### **Images:**
- Support formats: JPG, JPEG, PNG, GIF, WebP
- Optional caption (with Markdown support)
- Image preview thumbnail
- Compression options

#### **Videos:**
- Support formats: MP4, AVI, MOV, MKV
- Optional caption
- File size validation (Telegram limit: 2GB)
- Video duration display

#### **Documents:**
- Support: PDF, DOCX, XLSX, ZIP, etc.
- File name display
- File size display
- Custom caption

### **4. Combined Media Sending** (MOST IMPORTANT)
Send multiple media types together to each contact:
- Text message (optional)
- Image (optional)
- Video (optional)
- Document (optional)
- **Sequential sending** with humanized delays between each media
- **Anti-spam delays:**
  - 3-5 seconds between different media types
  - 8-15 seconds between different contacts
  - Random delays to mimic human behavior
- Progress tracking for each media type

### **5. Contact Import Options**
- **Excel files** (.xlsx, .xls) - extract phone numbers or usernames
- **CSV files** - standard import
- **TXT files** - one username/phone per line
- **Manual entry** - paste multiple lines
- **Username generator** - generate usernames from pattern
- Support for both:
  - Phone numbers (with country code)
  - Telegram usernames (@username)

### **6. Session Management**
- Save Telegram sessions for persistent login
- Multi-account support
- Switch between different Telegram accounts
- Session list with account names
- Add new account functionality

### **7. Export & Reporting**
- Export successful sends to CSV
- Export failed sends separately
- Campaign statistics:
  - Total contacts processed
  - Successful sends
  - Failed sends
  - Success rate percentage
- Save to Desktop in organized folders

---

## 🎨 UI/UX REQUIREMENTS (EXACT MATCH TO WHATSAPP PRO SENDER)

### **Design Philosophy**
- **Theme**: Professional Telegram-branded colors
  - Primary: Telegram Blue (#0088CC, #2AABEE)
  - Secondary: Dark charcoal (#2A2F32)
  - Accent: Bright blue (#64B5F6)
  - Success: Green (#4CAF50)
  - Warning: Orange (#FF9500)
  - Danger: Red (#FF3B30)
  - Background: Clean white/light gray (#F5F5F5)

### **Window Layout**

#### **Title Bar (Frameless)**
- App name: **"Telegram Pro Sender"**
- Language selector (English/Persian)
- Country/Area code input
- Window controls:
  - Close button (Red, macOS style)
  - Minimize button (Yellow)
  - Maximize/Restore button (Green)
- WhatsApp green gradient → **Change to Telegram blue gradient**

#### **Left Panel: Contact List Section**
- Header: "Contacts List" (with Telegram blue gradient background)
- Table view showing:
  - Username/Phone Number
  - Status (✓, ✓✓, ✓✓✓, ✓✓✓✓)
  - Result (☑ success, ☒ failed)
- Color-coded rows:
  - Green background: Successful
  - Red background: Failed
- Action buttons row:
  - **Load** - Import contacts
  - **Generator** - Generate username list
  - **Export** - Export results
  - **Clear** - Clear list
  - **Accounts List** - Manage Telegram sessions

#### **Right Panel: Tabs Section**

**Tab 1: Check (Analysis)**
- Info text explaining the feature
- Purpose: Verify which contacts exist on Telegram
- Simple, clean design

**Tab 2: Text Message**
- Label: "Message Text"
- Large text area for message input
- Character counter showing: X/4096 (Telegram limit)
- Markdown formatting toolbar (optional):
  - Bold, Italic, Code, Link buttons
- Delay settings frame:
  - Label: "Delay between each message"
  - Min delay input (3-30 seconds)
  - Max delay input (6-45 seconds)
  - Color: Purple gradient background

**Tab 3: Image**
- "Select Image" button (with 📷 emoji)
- Image preview (120x120 thumbnail)
- Image name display
- Caption input (optional)
- Delay settings frame
- Supported formats display

**Tab 4: Video**
- "Select Video" button (with 🎥 emoji)
- Video file name display
- File size display
- Duration display (if possible)
- Caption input (optional)
- Delay settings frame
- Supported formats display

**Tab 5: Document**
- "Select Document" button (with 📄 emoji)
- File name display
- File size display
- Caption input (optional)
- Delay settings frame

**Tab 6: Combined Media** ⭐ **MOST IMPORTANT**
- **Yellow warning box** at top with note:
  "Select at least one media type. Media will be sent one by one with humanized delays to avoid being blocked."
  
- **Card 1: Text Message Section**
  - White background card
  - Label: "Message Text (Optional)"
  - Text area (100-150px height)
  - Placeholder: "Enter your message here..."
  
- **Card 2: Image Section**
  - White background card
  - Label: "Image (Optional)"
  - "📷 Choose Image" button
  - Image preview (100x100px)
  - File name display
  
- **Card 3: Video Section**
  - White background card
  - Label: "Video (Optional)"
  - "🎥 Choose Video" button
  - File name display
  - File size display
  
- **Card 4: Document Section**
  - White background card
  - Label: "Document (Optional)"
  - "📄 Choose Document" button
  - File name display
  
- **Blue delay settings box:**
  - "Delay between media sends: __ seconds"
  - Input field (default: 3)
  
- **Purple delay settings box:**
  - "Delay between contacts: __ to __ seconds"
  - Min and Max inputs

#### **Bottom Panel: Control & Statistics**

**Left Section:**
- **START button** (large, green, prominent)
  - Size: Large with uppercase text
  - Gradient: Green (#4CAF50 → #45A049)
  - Hover: Lighter green with shadow
  - Font: 26-28pt, bold
  
- **STOP button** (orange, warning style)
  - Gradient: Orange → Red on hover
  - Font: 12pt, bold

**Center Section:**
- **Activity Log** (Terminal-style)
  - Dark background (#2A2F32)
  - Green text (#4CAF50)
  - Monospace font (Consolas)
  - Auto-scroll to bottom
  - Shows real-time progress

**Right Section:**
- **Statistics LCD Displays**
  - Dark background with Telegram blue border
  - 4 displays:
    1. Total Contacts (blue)
    2. Reviewed/Processed (black)
    3. Successful (green)
    4. Failed (red)
  - Labels panel next to displays

---

## 🛠️ TECHNICAL STACK

### **Required Technologies**
```
Primary Language: Python 3.8+
GUI Framework: PyQt5 5.15+
Telegram API: Telethon or Pyrogram
Database: SQLite3
File Handling: xlrd, openpyxl, csv
Other: pyperclip, python-json-logger, pytz, jdatetime
```

### **Libraries to Use**

```python
# requirements.txt
PyQt5==5.15.9
telethon==1.35.0          # For Telegram automation
pyrogram==2.0.106         # Alternative Telegram client
pytz==2024.1
jdatetime==5.0.0
xlrd==2.0.1
openpyxl==3.1.2
pyperclip==1.8.2
python-json-logger==2.0.7
cryptg==0.4.0             # Speed up Telethon
```

### **Architecture**

```
main.py                    # Main application & UI logic
telegramCtrl.py           # Telegram API automation (like browserCtrl.py)
ui_sender.py              # Auto-generated PyQt5 UI
appLog.py                 # Logging configuration
icons_rc.py               # Qt resources (icons)

src/
  lang/translations.json  # English & Persian translations
  logs/app.log           # Application logs
  logcolor.py            # Log colorization
  logging.ini            # Log configuration

ui/
  MainWindow.ui          # Qt Designer main window
  ImportDialog.ui        # Import numbers dialog
  AccountsList.ui        # Accounts management
  Generator.ui           # Username generator

temp/
  cache/                 # Telegram session files
  temporary.data         # SQLite database

fonts/
  MesloLGS NF.ttf       # Custom monospace font

docs/
  Screenshots and guides
```

---

## 🔐 TELEGRAM API IMPLEMENTATION

### **Authentication Method**
Use **Telethon** library (recommended for desktop apps):

```python
from telethon import TelegramClient, events
from telethon.errors import SessionPasswordNeededError, FloodWaitError

# Initialize client
api_id = 'YOUR_API_ID'      # User must get from my.telegram.org
api_hash = 'YOUR_API_HASH'  # User must get from my.telegram.org
session_name = 'telegram_session'

client = TelegramClient(session_name, api_id, api_hash)
```

### **Key Features to Implement**

#### **Login Flow:**
1. Request API ID and API Hash on first run (show instructions)
2. Request phone number
3. Request verification code sent to Telegram
4. Request 2FA password (if enabled)
5. Save session for future use
6. Show "Logged in as: @username" status

#### **Sending Methods:**

```python
# Send text
await client.send_message(username, text_message)

# Send image
await client.send_file(username, image_path, caption=caption)

# Send video
await client.send_file(username, video_path, caption=caption)

# Send document
await client.send_file(username, doc_path, caption=caption)

# Check if user exists
try:
    user = await client.get_entity(username)
    return True  # User exists
except:
    return False  # User not found
```

#### **Error Handling:**

```python
from telethon.errors import (
    FloodWaitError,      # Rate limit - must wait X seconds
    UserPrivacyRestrictedError,  # User blocked messages from non-contacts
    UsernameInvalidError,  # Invalid username
    PeerIdInvalidError,    # Invalid user ID
)

# Handle rate limiting
try:
    await client.send_message(user, text)
except FloodWaitError as e:
    log.warning(f"Rate limited. Must wait {e.seconds} seconds")
    time.sleep(e.seconds)
    # Retry or skip
```

---

## 🎨 DETAILED UI SPECIFICATIONS

### **Color Palette (Telegram Theme)**

```css
/* Primary Colors */
Primary Blue: #0088CC
Light Blue: #2AABEE
Dark Blue: #0077B8

/* Backgrounds */
Main Background: #ECE5DD → #D9D9D9 (gradient)
Card Background: #FFFFFF
Dark Background: #2A2F32

/* Accents */
Success: #4CAF50
Warning: #FF9500
Danger: #FF3B30
Info: #64B5F6

/* Text */
Primary Text: #2A2F32
Secondary Text: #6C757D
Light Text: #FFFFFF
```

### **Button Styling**

```css
/* Main Action Buttons */
Background: Linear gradient #0088CC → #0077B8
Text: White, 11pt, bold
Border-radius: 10px
Padding: 12px 25px
Min-height: 40px
Margin: 4px

Hover: Gradient #2AABEE → #64B5F6 + shadow
Pressed: Darker gradient
Disabled: Gray (#CCCCCC)
```

### **START Button (Hero Element)**

```css
Background: Gradient #4CAF50 → #45A049
Font-size: 28pt
Border-radius: 20px
Padding: 15px
Letter-spacing: 2px
Text: Uppercase

Hover: Lighter green + 8px shadow
```

### **STOP Button**

```css
Background: Gradient #FF9500 → #FF6B00
Hover: Gradient #FF3B30 → #FF1F10 + shadow
Font-size: 12pt
Border-radius: 15px
```

### **Tabs Styling**

```css
Tab Bar:
  - Unselected: Gray gradient
  - Selected: Telegram blue gradient
  - Hover: Light blue
  - Padding: 12px 25px
  - Border-radius: 10px top corners
  - Font: 10pt, bold

Tab Content:
  - Background: White
  - Border: 2px solid #DADADA
  - Border-radius: 10px
  - Padding: 15px
```

### **Cards & Frames**

```css
White Cards (for media sections):
  - Background: White
  - Border: 2px solid #E0E0E0
  - Border-radius: 12px
  - Padding: 15px
  - Spacing between cards: 20px

Delay Settings Boxes:
  - Blue box: #E3F2FD background, #2196F3 border
  - Purple box: #F3E5F5 background, #9C27B0 border
  - Border-radius: 12px
  - Padding: 15px

Warning Box (Combined Media):
  - Background: #FFF3CD
  - Border: 2px solid #FFC107
  - Text color: #856404
```

### **Input Fields**

```css
Text Areas & Line Edits:
  - Background: White
  - Border: 2px solid #DADADA
  - Border-radius: 10px
  - Padding: 12px
  - Font-size: 10pt

Focus State:
  - Border: 2px solid #0088CC (Telegram blue)
  - Background: #F0F8FF (light blue tint)

Hover State:
  - Border: 2px solid #A0A0A0
```

### **Table View**

```css
Background: White
Border: 2px solid #DADADA
Border-radius: 8px
Row padding: 8px
Selected row: Telegram blue (#0088CC) background

Headers:
  - Background: #0077B8 (Dark Telegram blue)
  - Text: White, bold
  - Padding: 12px 8px
```

### **LCD Displays**

```css
Background: Dark gradient (#2C3E50 → #34495E)
Border: 3px solid #0088CC (Telegram blue)
Border-radius: 12px
LCD color: #2AABEE (Telegram light blue)
Padding: 10px
Margin: 5px
```

---

## 📱 TELEGRAM-SPECIFIC FEATURES

### **Unique Telegram Features to Include:**

1. **API Credentials Setup Dialog**
   - First-run wizard
   - Instructions to get API ID/Hash from https://my.telegram.org
   - Input fields for API ID and API Hash
   - Save credentials securely
   - "Get API Credentials" button → Opens browser to my.telegram.org

2. **Phone Number Format**
   - Support international format: +1234567890
   - Auto-format with country code
   - Validate phone number format

3. **Username Support**
   - Support @username format
   - Auto-add @ if missing
   - Validate username format (alphanumeric + underscore)
   - Mix phone numbers and usernames in same list

4. **Flood Wait Handling**
   - Detect Telegram rate limiting (FloodWaitError)
   - Auto-pause and display countdown
   - Resume after wait period
   - Visual indicator in UI

5. **User Privacy Detection**
   - Detect when user has privacy settings (can't receive from strangers)
   - Mark in results
   - Skip gracefully

6. **Message Formatting**
   - Markdown toolbar buttons:
     - **Bold** (** text **)
     - *Italic* (__ text __)
     - `Code` (` text `)
     - [Link](url)
   - Preview formatted message

---

## 🔧 IMPLEMENTATION DETAILS

### **File Structure (Must Create)**

```
Telegram-Pro-Sender/
├── main.py                      # Main application entry
├── telegramCtrl.py              # Telegram API automation
├── ui_sender.py                 # Auto-generated UI
├── appLog.py                    # Logging
├── icons_rc.py                  # Qt resources
├── requirements.txt             # Dependencies
├── README.md                    # Professional docs
├── LICENSE                      # MIT License
├── CONTRIBUTING.md              # Contribution guide
├── .gitignore                   # Git ignore file
│
├── src/
│   ├── lang/
│   │   └── translations.json    # EN/FA translations
│   ├── logs/
│   │   └── app.log
│   ├── logcolor.py
│   └── logging.ini
│
├── ui/
│   ├── MainWindow.ui
│   ├── ImportDialog.ui
│   ├── AccountsList.ui
│   ├── ApiSetup.ui             # NEW: API credentials dialog
│   └── Generator.ui
│
├── fonts/
│   └── MesloLGS NF.ttf
│
├── docs/
│   ├── README_IMAGES.md
│   ├── PERSONALIZATION_GUIDE.md
│   ├── PLACEHOLDERS_TO_REPLACE.txt
│   └── screenshots/
│
├── temp/
│   ├── cache/                   # Telegram sessions
│   └── temporary.data           # SQLite DB
│
└── config/
    └── api_config.json          # API credentials (encrypted)
```

### **Key Classes to Implement**

#### **1. TelegramBot (in telegramCtrl.py)**

```python
class TelegramBot(QThread):
    """
    Main Telegram automation class using Telethon.
    Handles all Telegram operations in separate thread.
    """
    
    # Qt Signals
    lcdNumber_reviewed = pyqtSignal(int)
    lcdNumber_success = pyqtSignal(int)
    lcdNumber_failed = pyqtSignal(int)
    LogBox = pyqtSignal(str)
    success_signal = pyqtSignal(str)
    failed_signal = pyqtSignal(str)
    EndWork = pyqtSignal(str)
    flood_wait = pyqtSignal(int)  # NEW: For rate limit countdown
    
    def __init__(self, step='A', contactList=None, 
                 sleepMin=3, sleepMax=6, text='', 
                 image_path='', video_path='', doc_path='',
                 media_delay=3, api_id=None, api_hash=None):
        """
        Args:
            step: 'A' (Analyze), 'T' (Text), 'I' (Image), 
                  'V' (Video), 'D' (Document), 'C' (Combined)
            contactList: List of usernames or phone numbers
            sleepMin/Max: Random delay between contacts
            text: Message text
            image_path: Path to image
            video_path: Path to video
            doc_path: Path to document
            media_delay: Delay between different media types
            api_id: Telegram API ID
            api_hash: Telegram API Hash
        """
        
    async def AnalyzeContacts(self):
        """Check which contacts exist on Telegram"""
        
    async def SendText(self):
        """Send text messages"""
        
    async def SendImage(self):
        """Send images with captions"""
        
    async def SendVideo(self):
        """Send videos with captions"""
        
    async def SendDocument(self):
        """Send documents with captions"""
        
    async def SendCombined(self):
        """
        Send combined media (text + image + video + document)
        CRITICAL: Send each media type one by one with delays
        
        For each contact:
          1. If text: send text → wait media_delay + random(1,3)
          2. If image: send image → wait media_delay + random(1,3)
          3. If video: send video → wait media_delay + random(1,3)
          4. If document: send document → wait media_delay + random(1,3)
          5. Wait random(sleepMin, sleepMax) before next contact
        """
        
    async def connect_client(self):
        """Connect to Telegram, handle login"""
        
    def handle_flood_wait(self, seconds):
        """Handle Telegram rate limiting"""
```

#### **2. Main Application Class**

```python
class Main():
    """Main PyQt5 application class"""
    
    def __init__(self):
        """Initialize UI, load translations, setup signals"""
        
    def initCombinedTab(self):
        """Create Combined Media tab programmatically"""
        
    def applyModernStyling(self):
        """Apply Telegram-themed styling"""
        
    def languageSet(self):
        """Handle language switching (EN ↔ FA)"""
        
    def selectImage(self):
        """Open file dialog for image"""
        
    def selectVideo(self):
        """Open file dialog for video"""
        
    def selectDocument(self):
        """Open file dialog for document"""
        
    def sendCombined(self):
        """Launch combined media sending"""
        
    def showApiSetupDialog(self):
        """Show API credentials setup on first run"""
```

---

## 🌍 MULTI-LANGUAGE SUPPORT

### **translations.json Structure**

Must include translations for:
- All button labels
- All tooltips
- All error messages
- All status messages
- Tab names
- Instructions
- Placeholders

**Example:**
```json
{
  "languages": ["en", "fa"],
  "translatables": {
    "app_name": {
      "en": "Telegram Pro Sender",
      "fa": "ارسال‌کننده حرفه‌ای تلگرام"
    },
    "btn_send_text": {
      "en": "Send Messages",
      "fa": "ارسال پیام‌ها"
    },
    "combined_note": {
      "en": "Select at least one media type. Media will be sent sequentially with delays.",
      "fa": "حداقل یک نوع رسانه را انتخاب کنید. رسانه‌ها به ترتیب با تاخیر ارسال می‌شوند."
    },
    // ... (100+ translation keys)
  }
}
```

---

## 🛡️ SAFETY & ANTI-BAN FEATURES

### **Critical Safety Measures:**

1. **Humanized Delays**
   ```python
   import random
   
   # Between messages
   delay = random.randint(sleepMin, sleepMax)
   
   # Between media types
   media_delay = base_delay + random.uniform(1, 3)
   
   # Random typing simulation
   typing_delay = len(text) * random.uniform(0.05, 0.15)
   ```

2. **Flood Wait Handling**
   ```python
   try:
       await client.send_message(user, text)
   except FloodWaitError as e:
       # Show countdown in UI
       for i in range(e.seconds, 0, -1):
           emit_log(f"Rate limited. Waiting {i} seconds...")
           await asyncio.sleep(1)
       # Retry
   ```

3. **Batch Limitations**
   - Warn user if trying to send >200 messages
   - Recommended limits display in UI
   - Auto-suggest delays based on batch size

4. **Session Management**
   - Encrypt API credentials
   - Save sessions securely
   - Clear sessions option

---

## 📊 DATABASE SCHEMA

### **SQLite Tables:**

```sql
-- Contacts table
CREATE TABLE contacts_{timestamp} (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    identifier TEXT NOT NULL,  -- username or phone
    type TEXT,                 -- 'username' or 'phone'
    status TEXT,               -- '✓' '✓✓' '✓✓✓' '✓✓✓✓'
    result TEXT,               -- '☑' success, '☒' failed
    error_msg TEXT,            -- Error details if failed
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- Sessions table
CREATE TABLE sessions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    phone_number TEXT,
    username TEXT,
    session_file TEXT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- Settings table
CREATE TABLE settings (
    key TEXT PRIMARY KEY,
    value TEXT,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

---

## 🎯 FUNCTIONAL REQUIREMENTS

### **Must Have Features:**

1. ✅ **Contact validation** before sending
2. ✅ **Progress tracking** with LCD displays
3. ✅ **Real-time logs** with color coding
4. ✅ **Pause/Resume** functionality
5. ✅ **Stop button** to cancel operation
6. ✅ **Export results** to CSV
7. ✅ **Multiple import formats** (Excel, CSV, TXT)
8. ✅ **Session persistence** (stay logged in)
9. ✅ **Error recovery** with retry logic
10. ✅ **Bilingual** (English & Persian)

### **Combined Media Flow:**

```
For each contact in list:
  │
  ├─ Open chat with contact
  │
  ├─ IF text provided:
  │    ├─ Send text message
  │    ├─ Wait media_delay (3-5 sec) + random(1,3)
  │    └─ Log: "Text sent to @username"
  │
  ├─ IF image provided:
  │    ├─ Upload and send image
  │    ├─ Wait media_delay (3-5 sec) + random(1,3)
  │    └─ Log: "Image sent to @username"
  │
  ├─ IF video provided:
  │    ├─ Upload and send video
  │    ├─ Wait media_delay (3-5 sec) + random(1,3)
  │    └─ Log: "Video sent to @username"
  │
  ├─ IF document provided:
  │    ├─ Upload and send document
  │    ├─ Wait media_delay (3-5 sec) + random(1,3)
  │    └─ Log: "Document sent to @username"
  │
  ├─ Update statistics (success/fail counters)
  │
  ├─ Update database status
  │
  └─ Wait random(sleepMin, sleepMax) before next contact
```

---

## 🎨 UI LAYOUT REQUIREMENTS (Exact Match)

### **Window Properties:**
- Frameless window (custom title bar)
- Translucent background
- Draggable by title bar
- Minimum size: 950x700 pixels
- Resizable
- Center on screen at startup

### **Layout Grid:**

```
┌─────────────────────────────────────────────────────┐
│ 🟦 Title Bar (Telegram Blue Gradient)              │
│ [Telegram Pro Sender] [Area Code] [Lang] [- □ ✕]  │
├──────────────┬──────────────────────────────────────┤
│              │                                      │
│  📋 Contact  │  📑 Tabs Section                     │
│     List     │  ┌────────────────────────────────┐ │
│              │  │ [Check][Text][Img][Vid][Doc]   │ │
│  [Table]     │  │ [Combined Media]               │ │
│  Username    │  │                                │ │
│  Status      │  │  Tab Content Area              │ │
│  Result      │  │  (White background)            │ │
│              │  │                                │ │
│  [Load]      │  │                                │ │
│  [Generate]  │  └────────────────────────────────┘ │
│  [Export]    │                                      │
│  [Clear]     │                                      │
│  [Accounts]  │                                      │
│              │                                      │
├──────────────┴──────────────────────────────────────┤
│ 🎛️ Control Panel                                   │
│ [🟢 START]  [Activity Log]  [Statistics LCDs]      │
│ [🟠 STOP]   [Dark terminal]  [Total/Success/Fail]  │
└─────────────────────────────────────────────────────┘
```

### **Spacing Requirements:**
- Main grid padding: 8px
- Section margins: 3-5px
- Card padding: 15-20px
- Button spacing: 4px horizontal
- Text input padding: 12px
- Between cards: 20px vertical
- Tab content padding: 15px

---

## 🔐 SECURITY & BEST PRACTICES

### **API Credentials Security:**
```python
import json
from cryptography.fernet import Fernet

# Encrypt API credentials
def save_api_credentials(api_id, api_hash):
    key = Fernet.generate_key()
    cipher = Fernet(key)
    
    data = {
        'api_id': api_id,
        'api_hash': api_hash
    }
    
    encrypted = cipher.encrypt(json.dumps(data).encode())
    # Save encrypted data and key separately
```

### **Rate Limiting:**
```python
# Recommended limits
MAX_MESSAGES_PER_DAY = 200
MAX_MESSAGES_PER_HOUR = 50
RECOMMENDED_DELAY_MIN = 5
RECOMMENDED_DELAY_MAX = 15

# Warn user if exceeding limits
if len(contactList) > 200:
    show_warning("Sending to >200 contacts may risk account restrictions")
```

### **Error Handling:**
```python
# Comprehensive try-catch blocks
try:
    await send_operation()
except FloodWaitError as e:
    handle_rate_limit(e.seconds)
except UserPrivacyRestrictedError:
    mark_as_blocked()
except Exception as e:
    log.exception(f"Unexpected error: {e}")
    emit_error_signal()
```

---

## 📝 DOCUMENTATION REQUIREMENTS

### **README.md Must Include:**

1. **Hero Section**
   - App logo/screenshot
   - Tagline
   - Badges (License, Python, PyQt5, Telethon)

2. **Features List**
   - Core functionality
   - Safety features
   - UI/UX highlights

3. **Installation Guide**
   - Prerequisites
   - Step-by-step setup
   - Getting Telegram API credentials
   - Virtual environment setup

4. **Usage Guide**
   - Screenshots for each feature
   - API setup tutorial
   - First campaign walkthrough
   - Combined media tutorial

5. **Configuration**
   - Safe sending limits
   - Recommended settings
   - Best practices

6. **Safety Guidelines**
   - Daily message limits
   - Flood wait explanation
   - Account protection tips

7. **Technical Details**
   - Tech stack
   - Architecture overview
   - API documentation links

8. **Troubleshooting**
   - Common errors
   - Solutions
   - FAQ

9. **Contributing**
   - How to contribute
   - Code style guide
   - PR process

10. **License & Contact**
    - MIT License
    - Developer info placeholders
    - Social media badges

### **Additional Documentation:**
- `CONTRIBUTING.md` - Contribution guidelines
- `LICENSE` - MIT License
- `docs/PERSONALIZATION_GUIDE.md` - Customization guide
- `docs/API_SETUP_GUIDE.md` - How to get Telegram API credentials
- `docs/PLACEHOLDERS_TO_REPLACE.txt` - Quick replacement guide

---

## 🎨 COMBINED MEDIA TAB (DETAILED SPEC)

This is the **signature feature** - must be perfect!

### **Visual Design:**

```
┌─────────────────────────────────────────────┐
│ ⚠️ Important Note Box (Yellow)              │
│ "Select at least one media type..."         │
└─────────────────────────────────────────────┘

┌─────────────────────────────────────────────┐
│ 📝 TEXT MESSAGE (White Card)                │
│ ┌─────────────────────────────────────────┐ │
│ │ Message Text (Optional)                 │ │
│ │ [Large text area, 100-150px height]    │ │
│ └─────────────────────────────────────────┘ │
└─────────────────────────────────────────────┘

┌─────────────────────────────────────────────┐
│ 📷 IMAGE (White Card)                       │
│ [📷 Choose Image] [filename.jpg] [preview] │
└─────────────────────────────────────────────┘

┌─────────────────────────────────────────────┐
│ 🎥 VIDEO (White Card)                       │
│ [🎥 Choose Video] [filename.mp4] [2.3 MB]  │
└─────────────────────────────────────────────┘

┌─────────────────────────────────────────────┐
│ 📄 DOCUMENT (White Card)                    │
│ [📄 Choose Doc] [file.pdf] [1.5 MB]        │
└─────────────────────────────────────────────┘

┌─────────────────────────────────────────────┐
│ 🔵 MEDIA DELAY (Blue Box)                   │
│ Delay between media: [3] seconds            │
└─────────────────────────────────────────────┘

┌─────────────────────────────────────────────┐
│ 🟣 CONTACT DELAY (Purple Box)               │
│ Between contacts: [8] to [15] seconds       │
└─────────────────────────────────────────────┘
```

---

## 🚀 CRITICAL IMPLEMENTATION NOTES

### **1. Async Operations (IMPORTANT!)**
Since Telethon is async, you MUST use async/await properly:

```python
import asyncio
from PyQt5.QtCore import QThread

class TelegramBot(QThread):
    def run(self):
        # Create new event loop for this thread
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        
        # Run async operations
        loop.run_until_complete(self.main_operation())
        
    async def main_operation(self):
        async with TelegramClient(...) as client:
            if self.step == 'C':
                await self.SendCombined()
```

### **2. First Run Experience:**

```
On first launch:
  ├─ Show welcome dialog
  ├─ Explain Telegram API requirements
  ├─ Show instructions to get API ID/Hash
  ├─ Provide "Open my.telegram.org" button
  ├─ Input fields for API ID and API Hash
  ├─ "Save & Continue" button
  └─ Never show again once configured
```

### **3. Login Flow:**

```
After API setup:
  ├─ Request phone number (+1234567890 format)
  ├─ Send verification code via Telegram
  ├─ Dialog: "Enter code sent to your Telegram"
  ├─ If 2FA enabled:
  │   └─ Dialog: "Enter your 2FA password"
  ├─ Save session file
  └─ Show success: "Logged in as @username"
```

### **4. File Size Validation:**

```python
# Telegram limits
IMAGE_MAX_SIZE = 10 * 1024 * 1024      # 10 MB
VIDEO_MAX_SIZE = 2 * 1024 * 1024 * 1024  # 2 GB
DOCUMENT_MAX_SIZE = 2 * 1024 * 1024 * 1024  # 2 GB

# Validate before upload
if os.path.getsize(video_path) > VIDEO_MAX_SIZE:
    show_error("Video too large! Max 2GB for Telegram")
```

---

## 💎 CODE QUALITY REQUIREMENTS

### **Every function must have:**
1. **Docstring** explaining purpose, args, returns
2. **Type hints** where applicable
3. **Error handling** with try-except
4. **Logging** for debugging
5. **Comments** for complex logic

### **Example:**

```python
async def send_media_with_delay(
    self, 
    client: TelegramClient,
    contact: str,
    media_path: str,
    caption: str = '',
    delay: int = 3
) -> bool:
    """
    Send media file to a Telegram contact with humanized delay.
    
    Args:
        client: Telethon TelegramClient instance
        contact: Username (@user) or phone number (+123...)
        media_path: Full path to media file
        caption: Optional caption text (supports Markdown)
        delay: Base delay in seconds before sending
        
    Returns:
        bool: True if sent successfully, False otherwise
        
    Raises:
        FloodWaitError: If rate limited by Telegram
        FileNotFoundError: If media file doesn't exist
    """
    try:
        # Add random delay to simulate human behavior
        await asyncio.sleep(delay + random.uniform(1, 3))
        
        # Validate file exists
        if not os.path.exists(media_path):
            raise FileNotFoundError(f"Media file not found: {media_path}")
        
        # Send file
        await client.send_file(
            contact,
            media_path,
            caption=caption,
            parse_mode='md'  # Support Markdown
        )
        
        self.LogBox.emit(f"✅ Media sent to {contact}")
        return True
        
    except FloodWaitError as e:
        self.flood_wait.emit(e.seconds)
        self.LogBox.emit(f"⏸️ Rate limited. Waiting {e.seconds}s")
        await asyncio.sleep(e.seconds)
        return False
        
    except Exception as e:
        self.LogBox.emit(f"❌ Error sending to {contact}: {str(e)}")
        log.exception(f"Media send error: {e}")
        return False
```

---

## 📚 COMPLETE PROJECT CHECKLIST

### **Phase 1: Core Setup** ✅
- [ ] Create project structure
- [ ] Set up virtual environment
- [ ] Install all dependencies
- [ ] Create requirements.txt
- [ ] Set up logging system
- [ ] Create .gitignore
- [ ] Initialize Git repository

### **Phase 2: Telegram Integration** ✅
- [ ] Implement Telethon client wrapper
- [ ] Create API setup dialog (UI + logic)
- [ ] Implement phone number login
- [ ] Handle 2FA authentication
- [ ] Save/load session files
- [ ] Test basic message sending
- [ ] Implement flood wait handling

### **Phase 3: UI Development** ✅
- [ ] Design main window in Qt Designer (or programmatically)
- [ ] Create all tabs (Check, Text, Image, Video, Document, Combined)
- [ ] Add Combined Media tab with cards
- [ ] Implement file selection dialogs
- [ ] Add image preview functionality
- [ ] Create LCD displays
- [ ] Add activity log terminal
- [ ] Implement progress indicators

### **Phase 4: Core Features** ✅
- [ ] Contact analysis (check if exists)
- [ ] Text message sending
- [ ] Image sending with caption
- [ ] Video sending with caption
- [ ] Document sending with caption
- [ ] Combined media sequential sending ⭐
- [ ] Humanized delay system
- [ ] Random delay generation

### **Phase 5: Data Management** ✅
- [ ] SQLite database setup
- [ ] Contact import from Excel
- [ ] Contact import from CSV
- [ ] Manual contact entry
- [ ] Contact list display (table)
- [ ] Color-coded status indicators
- [ ] Export results to CSV
- [ ] Database cleanup functions

### **Phase 6: Multi-Language** ✅
- [ ] Create translations.json
- [ ] Implement language switching
- [ ] Translate all UI elements (100+ strings)
- [ ] Add Persian translations
- [ ] RTL support for Persian (if needed)
- [ ] Language selector in title bar

### **Phase 7: Styling & Polish** ✅
- [ ] Apply Telegram blue color scheme
- [ ] Implement gradients on all elements
- [ ] Add hover effects to buttons
- [ ] Add focus states to inputs
- [ ] Style table headers (Telegram blue)
- [ ] Style LCD displays (dark with blue border)
- [ ] Add padding/margins (20px spacing)
- [ ] Make cards stand out
- [ ] Add emoji icons to buttons
- [ ] Professional typography

### **Phase 8: Error Handling** ✅
- [ ] Try-catch on all operations
- [ ] Graceful error messages
- [ ] Retry logic for failed sends
- [ ] Network error handling
- [ ] File validation errors
- [ ] User-friendly error dialogs
- [ ] Detailed logging for debugging

### **Phase 9: Documentation** ✅
- [ ] Write comprehensive README.md
- [ ] Create CONTRIBUTING.md
- [ ] Create LICENSE file
- [ ] API setup guide
- [ ] Usage tutorials
- [ ] FAQ section
- [ ] Troubleshooting guide
- [ ] Code comments throughout
- [ ] Docstrings for all functions

### **Phase 10: Testing & Deployment** ✅
- [ ] Test all features
- [ ] Test with large contact lists (100+)
- [ ] Test flood wait handling
- [ ] Test error scenarios
- [ ] Test both languages
- [ ] Create PyInstaller spec
- [ ] Build standalone executable
- [ ] Create installer (Inno Setup)
- [ ] Test executable on clean machine

---

## 🎯 SAFE SENDING LIMITS (Include in App)

Display these recommendations in UI:

```
╔══════════════════════════════════════════╗
║  📊 RECOMMENDED SENDING LIMITS           ║
╠══════════════════════════════════════════╣
║  New Account (<30 days):                 ║
║    • 50-80 messages per day              ║
║    • 10-15 second delays                 ║
║                                          ║
║  Established (1-6 months):               ║
║    • 100-200 messages per day            ║
║    • 8-12 second delays                  ║
║                                          ║
║  Aged (6+ months):                       ║
║    • 200-400 messages per day            ║
║    • 5-10 second delays                  ║
║                                          ║
║  ⚠️ Exceeding limits may result in ban   ║
╚══════════════════════════════════════════╝
```

---

## 🔄 TELEGRAM-SPECIFIC CONSIDERATIONS

### **Differences from WhatsApp:**

1. **Authentication:**
   - Telegram requires API ID/Hash (from my.telegram.org)
   - Phone number + SMS code login
   - Optional 2FA password
   - Session saved as file

2. **Message Limits:**
   - Text: 4096 characters (WhatsApp: unlimited)
   - Image: 10 MB (WhatsApp: 16 MB)
   - Video: 2 GB (WhatsApp: 2 GB)
   - Document: 2 GB (WhatsApp: 100 MB)

3. **Rate Limiting:**
   - Telegram has **strict flood control**
   - Must handle `FloodWaitError` (wait X seconds)
   - Respect rate limits or get temp ban

4. **User Identification:**
   - Can use @username OR phone number
   - Username more reliable
   - Some users hide phone numbers

5. **Privacy Settings:**
   - Users can block messages from non-contacts
   - Handle `UserPrivacyRestrictedError`
   - Mark as "Privacy Restricted" in results

---

## 🎨 RESPONSIVE DESIGN

### **Window Sizes:**

```python
# Minimum size
setMinimumSize(950, 700)

# Recommended size
setGeometry(100, 100, 1100, 800)

# Maximum size
setMaximumSize(1600, 1200)

# Center on screen
qr = frameGeometry()
cp = QDesktopWidget().availableGeometry().center()
qr.moveCenter(cp)
move(qr.topLeft())
```

### **Responsive Elements:**
- Buttons stretch horizontally
- Table view expands with window
- Text areas have max heights
- Cards maintain aspect ratio
- Minimum element sizes enforced

---

## 💻 CODE STRUCTURE TEMPLATE

### **telegramCtrl.py Template:**

```python
from telethon import TelegramClient, events
from telethon.errors import *
from PyQt5.QtCore import QThread, pyqtSignal
import asyncio
import random
import time
from appLog import log

class TelegramBot(QThread):
    # Signals
    lcdNumber_reviewed = pyqtSignal(int)
    lcdNumber_success = pyqtSignal(int)
    lcdNumber_failed = pyqtSignal(int)
    LogBox = pyqtSignal(str)
    success_signal = pyqtSignal(str)
    failed_signal = pyqtSignal(str)
    EndWork = pyqtSignal(str)
    flood_wait_signal = pyqtSignal(int)
    
    def __init__(self, ...):
        """Initialize with all parameters"""
        
    def run(self):
        """QThread main method - runs async operations"""
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        
        if self.step == 'A':
            loop.run_until_complete(self.AnalyzeContacts())
        elif self.step == 'T':
            loop.run_until_complete(self.SendText())
        elif self.step == 'C':
            loop.run_until_complete(self.SendCombined())
            
    async def SendCombined(self):
        """
        Send combined media with humanized delays.
        This is the core feature - implement carefully!
        """
        async with TelegramClient(...) as client:
            for i, contact in enumerate(self.contactList):
                try:
                    # Send text if provided
                    if self.text:
                        await client.send_message(contact, self.text)
                        await self.humanized_delay(self.media_delay)
                    
                    # Send image if provided
                    if self.image_path:
                        await client.send_file(contact, self.image_path)
                        await self.humanized_delay(self.media_delay)
                    
                    # Send video if provided
                    if self.video_path:
                        await client.send_file(contact, self.video_path)
                        await self.humanized_delay(self.media_delay)
                    
                    # Send document if provided
                    if self.doc_path:
                        await client.send_file(contact, self.doc_path)
                        await self.humanized_delay(self.media_delay)
                    
                    # Update success counter
                    self.success_count += 1
                    self.lcdNumber_success.emit(self.success_count)
                    
                except FloodWaitError as e:
                    # Handle rate limit
                    self.flood_wait_signal.emit(e.seconds)
                    await asyncio.sleep(e.seconds)
                    
                except Exception as e:
                    log.exception(f"Error: {e}")
                    self.failed_count += 1
                    self.lcdNumber_failed.emit(self.failed_count)
                
                finally:
                    # Wait before next contact
                    await self.humanized_delay(
                        random.randint(self.sleepMin, self.sleepMax)
                    )
                    
    async def humanized_delay(self, base_seconds):
        """Add random delay to mimic human behavior"""
        delay = base_seconds + random.uniform(1, 3)
        await asyncio.sleep(delay)
```

---

## 📦 FINAL DELIVERABLES

At the end, the project must have:

1. ✅ **Working Application**
   - Runs without errors
   - All features functional
   - Professional UI
   - Smooth animations

2. ✅ **Complete Documentation**
   - Professional README.md
   - Installation guide
   - Usage tutorials
   - API setup guide
   - Best practices
   - Safety guidelines

3. ✅ **Code Quality**
   - Well-commented
   - Docstrings everywhere
   - Error handling
   - Logging throughout
   - Clean architecture

4. ✅ **Bilingual Support**
   - Full English translation
   - Full Persian translation
   - Easy language switching

5. ✅ **Production Ready**
   - PyInstaller spec file
   - Build instructions
   - Professional appearance
   - Ready for distribution

---

## 🎯 SUCCESS CRITERIA

The Telegram Pro Sender project is complete when:

✅ A user can download and run it immediately  
✅ UI looks as professional as WhatsApp Pro Sender  
✅ All 6 tabs work perfectly  
✅ Combined media sends sequentially with delays  
✅ Supports both English and Persian  
✅ Handles errors gracefully  
✅ Has comprehensive documentation  
✅ Can be built as standalone .exe  
✅ Follows best practices throughout  
✅ Has professional code comments  

---

## 🌟 ADDITIONAL FEATURES (Nice to Have)

If time permits, add these bonus features:

1. **Message Scheduling**
   - Schedule sends for specific time
   - Recurring campaigns

2. **Contact Groups**
   - Organize contacts into groups
   - Send to specific groups

3. **Message Templates**
   - Save frequently used messages
   - Template library
   - Variables ({{name}}, {{date}})

4. **Advanced Analytics**
   - Charts and graphs
   - Success rate over time
   - Best sending times

5. **Proxy Support**
   - Configure SOCKS5/HTTP proxy
   - Bypass restrictions

---

## 📞 IMPORTANT NOTES FOR AI

### **Development Approach:**
1. Start by creating the **exact project structure**
2. Implement **Telegram authentication first** (most critical)
3. Create **UI programmatically or with Qt Designer**
4. Implement **basic sending** before combined media
5. Add **Combined Media last** (most complex feature)
6. Apply **styling at the end** for efficiency
7. Write **documentation after code** is complete

### **Priority Order:**
1. ⭐⭐⭐⭐⭐ Combined Media Tab (signature feature)
2. ⭐⭐⭐⭐⭐ Telegram API integration
3. ⭐⭐⭐⭐⭐ Professional UI with Telegram theme
4. ⭐⭐⭐⭐ Multi-language support
5. ⭐⭐⭐⭐ Error handling & logging
6. ⭐⭐⭐ Documentation
7. ⭐⭐⭐ Export functionality
8. ⭐⭐ Session management

### **Code Style:**
- Follow **PEP 8** standards
- Use **type hints**
- Write **comprehensive docstrings**
- Add **inline comments** for complex logic
- Use **meaningful variable names**
- Keep functions **under 50 lines** when possible

### **Testing Requirements:**
- Test with **1 contact first**
- Then test with **10 contacts**
- Then test with **100+ contacts**
- Test **all error scenarios**
- Test **both languages**
- Test **flood wait handling**
- Test **combined media** thoroughly

---

## 🎨 UI MOCKUP REFERENCE

The final UI should look like this:

```
╔════════════════════════════════════════════════════════════╗
║  Telegram Pro Sender  [+98] [EN/FA]         [- □ ✕]       ║
╠═══════════════════╦════════════════════════════════════════╣
║                   ║  ┌──────────────────────────────────┐  ║
║  📋 Contacts      ║  │ [Check][Text][Img][Vid][Doc]    │  ║
║  ═════════════    ║  │ [⭐ Combined Media]              │  ║
║  Username  Status ║  ├──────────────────────────────────┤  ║
║  @user1    ✓✓ ☑  ║  │                                  │  ║
║  @user2    ✓✓ ☒  ║  │  📝 Text (Optional)              │  ║
║  @user3    ✓  ☑  ║  │  [Text area]                     │  ║
║                   ║  │                                  │  ║
║  [📥 Load]        ║  │  📷 Image (Optional)             │  ║
║  [⚙️ Generate]    ║  │  [Choose] filename.jpg [preview] │  ║
║  [📤 Export]      ║  │                                  │  ║
║  [🗑️ Clear]       ║  │  🎥 Video (Optional)             │  ║
║  [👤 Accounts]    ║  │  [Choose] video.mp4 2.3MB        │  ║
║                   ║  │                                  │  ║
║                   ║  │  🔵 Media Delay: [3] seconds     │  ║
║                   ║  │  🟣 Contact Delay: [8] to [15]   │  ║
║                   ║  └──────────────────────────────────┘  ║
╠═══════════════════╩════════════════════════════════════════╣
║  [🟢 START]  │  📟 Activity Log  │  📊 Statistics         ║
║  [🟠 STOP]   │  > Loading...     │  Total:    [150]       ║
║              │  > Sent to @user1 │  Reviewed: [045]       ║
║              │  > Sent to @user2 │  Success:  [042]       ║
║              │                   │  Failed:   [003]       ║
╚════════════════════════════════════════════════════════════╝
```

---

## ✨ FINAL PROMPT SUMMARY

**CREATE:** A complete, professional Telegram bulk messaging desktop application

**FEATURES:**
- 6 tabs (Check, Text, Image, Video, Document, **Combined Media**)
- Combined media sends text+image+video+doc sequentially with delays
- Telegram API integration using Telethon
- Bilingual (English & Persian)
- Professional Telegram-themed UI (blue colors)
- Anti-ban with humanized delays
- Import from Excel/CSV/manual
- Export results
- Multi-account support
- Real-time statistics
- Activity logging
- Session persistence

**UI/UX:**
- Exact same modern design as WhatsApp Pro Sender
- WhatsApp green → **Telegram blue** color scheme
- Card-based layout for Combined Media tab
- 20px spacing between elements
- Gradient buttons with hover effects
- Dark LCD displays with Telegram blue border
- Terminal-style activity log
- macOS-style window controls
- Responsive (min 950x700)

**QUALITY:**
- Production-ready code
- Comprehensive error handling
- Detailed logging
- Complete documentation (README, CONTRIBUTING, LICENSE)
- Professional appearance
- Ready to build as .exe
- Best practices throughout

**MUST WORK PERFECTLY:**
1. Combined Media sending (text→image→video→doc with delays)
2. Telegram API authentication (API ID/Hash + phone login)
3. Flood wait handling (Telegram rate limiting)
4. Bilingual support
5. Modern UI with Telegram theme

**REFERENCE:**
- Copy the exact structure and quality of WhatsApp Pro Sender
- Apply Telegram branding and API instead of WhatsApp/Selenium
- Maintain same professional standards
- Same documentation quality
- Same attention to detail

---

## 🚀 START COMMAND FOR AI

**Paste this in new chat:**

> I need you to create a complete professional desktop application for **Telegram bulk messaging** using Python and PyQt5. This should be identical in quality to a WhatsApp bulk sender I have, but for Telegram instead.
>
> **Requirements:**
> - Use Telethon API for Telegram automation
> - 6 tabs: Check, Text, Image, Video, Document, and **Combined Media**
> - Combined Media tab must send text+image+video+document **sequentially** with humanized delays (3-5s between media, 8-15s between contacts)
> - Professional UI with Telegram blue theme (#0088CC)
> - Bilingual: English and Persian (use translations.json)
> - Card-based design for Combined Media tab
> - Activity log (dark terminal style)
> - LCD statistics displays
> - Anti-ban features with random delays
> - Import from Excel/CSV
> - Export results
> - Session management
> - Error handling with FloodWaitError support
> - Complete documentation (README, LICENSE, etc.)
>
> **UI Style:**
> - Frameless window with custom title bar
> - Telegram blue gradients (#0088CC → #2AABEE)
> - Modern card design (20px spacing)
> - Emoji icons in buttons (📷 🎥 📄)
> - Hover effects and animations
> - Minimum size: 950x700
> - macOS-style window controls (red/yellow/green)
>
> **Critical Features:**
> 1. Combined Media sends each media type one-by-one with delays
> 2. Handles Telegram rate limiting (FloodWaitError)
> 3. Supports usernames (@user) and phone numbers
> 4. API ID/Hash setup dialog on first run
> 5. Persistent sessions
>
> Create a **world-class, production-ready** application with best practices, comprehensive error handling, detailed comments, and professional documentation. Make it look and work **exactly** like a premium desktop application you'd buy commercially.
>
> Include complete file structure, all necessary files, translations, and make the Combined Media feature work perfectly with sequential sending and humanized delays to avoid Telegram bans.

---

**END OF PROMPT**

═══════════════════════════════════════════════════════════════



