# 🚀 How to Create Telegram Pro Sender Using These Prompts

This guide explains how to use the prompts I've created to build an identical Telegram bulk messaging application.

---

## 📄 **Two Prompts Available:**

### **1. TELEGRAM_PROMPT_SIMPLE.txt** ⭐ **RECOMMENDED**
- **✅ Ready to copy-paste** directly into Cursor
- **✅ Concise but complete** (~200 lines)
- **✅ All essential requirements** included
- **✅ Easier for AI** to process
- **Best for:** Quick start, clean implementation

### **2. TELEGRAM_PROJECT_PROMPT.md**
- **📚 Comprehensive specification** (~800 lines)
- **📚 Detailed technical requirements**
- **📚 Code examples and templates**
- **📚 Complete architecture breakdown**
- **Best for:** Reference, understanding full scope

---

## 🎯 **RECOMMENDED APPROACH:**

### **Option A: Simple & Fast** ⚡ (Recommended)

1. Open `TELEGRAM_PROMPT_SIMPLE.txt`
2. **Copy everything** from top to bottom
3. Open a **new Cursor chat**
4. **Paste the entire prompt**
5. Press Enter
6. Let AI create the complete project!

**Estimated time:** 30-45 minutes (AI will create everything)

---

### **Option B: Detailed & Thorough** 📚

1. Read `TELEGRAM_PROJECT_PROMPT.md` first (understand the full scope)
2. Use it as **reference** while AI builds
3. Copy the "START COMMAND FOR AI" section from the markdown
4. Paste into new Cursor chat
5. As AI builds, refer to detailed specs in the markdown

**Estimated time:** 1-2 hours (more guidance, more control)

---

## 📋 **STEP-BY-STEP PROCESS:**

### **Step 1: Prepare**
```bash
# Create new folder for Telegram project
cd E:\
mkdir telegram-sender
cd telegram-sender
```

### **Step 2: Start New Cursor Chat**
- Open Cursor
- Click **"New Chat"** or press Ctrl+L
- Make sure you're in the `E:\telegram-sender` directory

### **Step 3: Copy & Paste Prompt**
```
1. Open: TELEGRAM_PROMPT_SIMPLE.txt
2. Select All: Ctrl+A
3. Copy: Ctrl+C
4. Paste in Cursor: Ctrl+V
5. Press Enter
```

### **Step 4: Let AI Work**
AI will:
- ✅ Create complete file structure
- ✅ Generate all Python files
- ✅ Implement Telegram API integration
- ✅ Build professional UI
- ✅ Add bilingual support
- ✅ Create documentation
- ✅ Apply Telegram blue styling

**Just let it run!** It may take 100-200 tool calls.

### **Step 5: Test & Customize**
After AI completes:
```bash
# Create virtual environment
python -m venv venv
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the app
python main.py
```

Then:
- Get your Telegram API credentials from https://my.telegram.org
- Enter API ID and API Hash
- Test with 1-2 contacts first
- Customize with your info (README placeholders)

---

## 🎨 **WHAT YOU'LL GET:**

A complete Telegram bulk sender with:

✅ **6 Functional Tabs:**
   1. Check (verify contacts)
   2. Text Message
   3. Image sending
   4. Video sending
   5. Document sending
   6. **Combined Media** (text+image+video+doc together!)

✅ **Professional UI:**
   - Telegram blue theme (#0088CC)
   - Modern gradients and animations
   - Card-based design
   - Emoji icons (📷 🎥 📄)
   - Hover effects
   - Professional spacing

✅ **Anti-Ban Features:**
   - Humanized delays (random variations)
   - Sequential media sending
   - FloodWait handling
   - Rate limit warnings
   - Safe sending limits

✅ **Bilingual:**
   - English and Persian
   - Easy language switching
   - 100+ translated strings

✅ **Complete Documentation:**
   - Professional README
   - API setup guide
   - Usage tutorials
   - Best practices
   - LICENSE
   - Contributing guidelines

---

## ⚡ **QUICK START (1-2-3 Method):**

```
1️⃣ Copy TELEGRAM_PROMPT_SIMPLE.txt

2️⃣ Paste in new Cursor chat

3️⃣ Wait for AI to build everything
```

**That's it!** 🎉

---

## 🔧 **AFTER AI BUILDS THE PROJECT:**

### **Immediate Next Steps:**

1. **Get Telegram API Credentials:**
   ```
   Visit: https://my.telegram.org/apps
   Login with your phone number
   Create new application
   Copy: API ID and API Hash
   ```

2. **First Run:**
   ```bash
   python main.py
   ```
   - Enter API ID and API Hash in dialog
   - Enter your phone number
   - Enter verification code from Telegram
   - Enter 2FA password (if enabled)

3. **Test Combined Media:**
   - Import 2-3 test contacts
   - Go to "Combined Media" tab
   - Add text, image, and video
   - Set delays: 3 seconds (media), 10 seconds (contacts)
   - Click START
   - Watch it send sequentially!

4. **Personalize:**
   - Follow `docs/PERSONALIZATION_GUIDE.md`
   - Replace placeholders in README
   - Add your screenshots
   - Update LICENSE with your name

---

## ⚠️ **IMPORTANT NOTES:**

### **Telegram vs WhatsApp Differences:**

| Feature | WhatsApp | Telegram |
|---------|----------|----------|
| Authentication | QR Code scan | API ID + Phone + SMS code |
| Automation | Selenium (browser) | Telethon (API) |
| Message Limit | Unlimited chars | 4096 chars |
| Image Limit | 16 MB | 10 MB |
| Video Limit | 2 GB | 2 GB |
| Rate Limiting | Moderate | Strict (FloodWaitError) |
| User Identifier | Phone only | @username or phone |

### **Critical Features:**

🔥 **FloodWait Handling is MANDATORY!**
Telegram will rate limit you. Must handle:
```python
from telethon.errors import FloodWaitError

try:
    await send_message()
except FloodWaitError as e:
    # MUST wait e.seconds before retry
    await asyncio.sleep(e.seconds)
```

🔥 **Sequential Media Sending:**
Don't send all media at once! Must send:
```
Text → wait → Image → wait → Video → wait → Document
```

🔥 **Async/Await Properly:**
Telethon is async. Must use:
```python
import asyncio

# In QThread.run()
loop = asyncio.new_event_loop()
asyncio.set_event_loop(loop)
loop.run_until_complete(async_function())
```

---

## 🎯 **EXPECTED RESULT:**

After AI completes, you'll have a **production-ready** application that:

- Looks **identical in quality** to WhatsApp Pro Sender
- Uses **Telegram blue** instead of WhatsApp green
- Sends **text+image+video+document** sequentially
- Handles **Telegram rate limiting** gracefully
- Has **beautiful, modern UI** with perfect spacing
- Works in **English and Persian**
- Has **complete documentation**
- Ready to **distribute as desktop app**

---

## 📞 **NEED HELP?**

If AI doesn't build something correctly:

### **For UI Issues:**
> "The UI doesn't look professional enough. Apply the exact Telegram blue theme (#0088CC) with gradients like the WhatsApp Pro Sender project. Make sure there's 20px spacing between cards, hover effects on all buttons, and emoji icons (📷 🎥 📄)."

### **For Combined Media Issues:**
> "The Combined Media tab must send each media type ONE BY ONE with delays between them, not all at once. First send text, wait 3-5 seconds, then send image, wait 3-5 seconds, then send video, etc. Fix the sequential sending logic."

### **For Telegram API Issues:**
> "Implement proper Telethon authentication with API ID/Hash dialog, phone number login, SMS code verification, and 2FA support. Save sessions in temp/cache/ folder."

### **For FloodWait Issues:**
> "Add proper FloodWaitError handling. When Telegram rate limits, show countdown in UI, wait the required seconds, then continue. Don't crash or skip messages."

---

## ✅ **SUCCESS CHECKLIST:**

After AI builds, verify:

- [ ] Application starts without errors
- [ ] API setup dialog appears on first run
- [ ] Can login with Telegram account
- [ ] All 6 tabs are visible
- [ ] Combined Media tab has card design
- [ ] Can import contacts from Excel
- [ ] Text sending works
- [ ] Image sending works
- [ ] Video sending works
- [ ] Document sending works
- [ ] **Combined media sends sequentially** ⭐
- [ ] Delays work correctly
- [ ] FloodWait is handled
- [ ] Statistics update in real-time
- [ ] Activity log shows messages
- [ ] Export works
- [ ] Language switching works (EN ↔ FA)
- [ ] UI looks professional (Telegram blue theme)
- [ ] Spacing is perfect (20px between elements)
- [ ] README is comprehensive

---

## 🚀 **READY TO START?**

### **Your Command:**

```bash
# 1. Create project folder
mkdir E:\telegram-sender
cd E:\telegram-sender

# 2. Open Cursor in this folder

# 3. Start new chat

# 4. Copy and paste TELEGRAM_PROMPT_SIMPLE.txt

# 5. Press Enter and watch the magic! ✨
```

---

## 💡 **PRO TIPS:**

1. **Let AI finish completely** - Don't interrupt until done
2. **Test incrementally** - Test each tab as it's built
3. **Start with small lists** - Test with 2-3 contacts first
4. **Monitor for errors** - Check logs in src/logs/app.log
5. **Customize after** - Let AI build first, customize later

---

## 📊 **COMPARISON:**

| Feature | WhatsApp Pro Sender | Telegram Pro Sender |
|---------|--------------------|--------------------|
| Browser | Chrome (Selenium) | Native API (Telethon) |
| Login | QR Code | Phone + SMS + 2FA |
| Theme | Green (#25D366) | Blue (#0088CC) |
| Combined Media | ✅ Yes | ✅ Yes (same quality) |
| Rate Limiting | Moderate | Strict (must handle) |
| Speed | Moderate | Faster (direct API) |
| File Limits | WhatsApp limits | Telegram limits |

---

<div align="center">

## 🎉 **YOU'RE READY!**

**Copy `TELEGRAM_PROMPT_SIMPLE.txt` into a new Cursor chat and create your Telegram automation tool!**

Good luck! 🚀

---

**Questions?** Check `TELEGRAM_PROJECT_PROMPT.md` for detailed specs.

</div>


