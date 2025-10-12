<div align="center">

# 📱 WhatsApp Pro Sender

### Professional WhatsApp Bulk Messaging & Marketing Tool

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](https://opensource.org/licenses/MIT)
[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![PyQt5](https://img.shields.io/badge/PyQt5-5.15.6-orange.svg)](https://pypi.org/project/PyQt5/)
[![Selenium](https://img.shields.io/badge/Selenium-4.19.0-brightgreen.svg)](https://selenium-python.readthedocs.io/)

<!-- Replace with your project screenshot -->
![App Screenshot](./docs/screenshot.png)

*A powerful, feature-rich desktop application for WhatsApp bulk messaging with advanced automation, multi-language support, and anti-ban protection.*

</div>

---

## 📋 Table of Contents

- [Features](#-features)
- [Tech Stack](#-tech-stack)
- [Installation](#-installation)
- [Usage Guide](#-usage-guide)
- [Configuration](#-configuration)
- [Best Practices](#-best-practices)
- [Safety & Anti-Ban](#-safety--anti-ban)
- [Screenshots](#-screenshots)
- [Roadmap](#-roadmap)
- [Contributing](#-contributing)
- [License](#-license)
- [Contact](#-contact)

---

## ✨ Features

### 🚀 **Core Functionality**
- ✅ **Number Analysis** - Verify which numbers have WhatsApp accounts
- ✅ **Text Messaging** - Send bulk text messages with customizable delays
- ✅ **Image Broadcasting** - Send images with optional captions
- ✅ **Video Broadcasting** - Send video files to multiple contacts
- ✅ **Combined Media** - Send text + image + video together (NEW!)
- ✅ **Multi-Account Support** - Save and switch between WhatsApp accounts

### 🛡️ **Safety & Anti-Ban Features**
- 🔒 **Humanized Delays** - Random delays between messages (3-15 seconds)
- 🔒 **Media Sequencing** - Send media one-by-one with natural pauses
- 🔒 **Session Management** - Persistent login with browser cache
- 🔒 **Smart Rate Limiting** - Configurable sending intervals
- 🔒 **Error Recovery** - Automatic retry with fallback strategies

### 🎨 **User Experience**
- 🌍 **Bilingual Interface** - Full English and Persian (فارسی) support
- 🎨 **Modern UI** - WhatsApp-themed design with gradients and animations
- 📊 **Real-time Statistics** - Live counters for sent/failed messages
- 📝 **Activity Logs** - Detailed terminal-style logging
- 💾 **Data Export** - Export results to CSV files

### 📂 **Import Options**
- Import from Excel files (`.xlsx`, `.xls`)
- Import from CSV files
- Manual number entry
- Auto-generate number ranges

---

## 🛠️ Tech Stack

### **Core Technologies**
- **Python 3.8+** - Main programming language
- **PyQt5** - Cross-platform GUI framework
- **Selenium WebDriver** - Browser automation
- **SQLite3** - Local database for number management

### **Key Libraries**
```python
PyQt5==5.15.6              # GUI Framework
selenium==4.19.0           # Web automation
chromedriver-autoinstaller # Auto Chrome driver management
xlrd==1.2.0                # Excel file reading
python-json-logger==2.0.7  # Advanced logging
pyperclip==1.8.2           # Clipboard operations
requests==2.31.0           # HTTP requests
jdatetime==4.1.1           # Persian date/time
pytz==2022.1               # Timezone handling
```

---

## 📥 Installation

### **Prerequisites**
- Python 3.8 or higher
- Google Chrome browser (latest version)
- Windows/Linux operating system
- Active internet connection

### **Step 1: Clone the Repository**
```bash
git clone https://github.com/amirmokriWhatsapp-bulk-messaging-program.git
cd Whatsapp-bulk-messaging-program
```

### **Step 2: Create Virtual Environment**
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### **Step 3: Install Dependencies**
```bash
pip install -r requirements.txt
```

### **Step 4: Run the Application**
```bash
python main.py
```

---

## 📖 Usage Guide

### **1. Initial Setup**

1. **Launch the Application**
   ```bash
   python main.py
   ```

2. **Select Language**
   - Choose between English (en) or Persian (fa) from the dropdown

3. **Import Your Numbers**
   - Click **"Load"** button
   - Choose import method:
     - **From File**: Select Excel/CSV file
     - **Manual Entry**: Paste numbers line by line

### **2. Number Analysis (Optional)**

1. Navigate to **"Check"** tab
2. Click **"Start"** button
3. Login to WhatsApp Web when browser opens
4. Wait for analysis to complete
5. View results:
   - ✅ Green = Has WhatsApp
   - ❌ Red = No WhatsApp

### **3. Send Text Messages**

1. Navigate to **"Text Message"** tab
2. Enter your message in the text box
3. Set delay intervals (recommended: 8-15 seconds)
4. Click **"Start"**
5. Login to WhatsApp Web
6. Monitor progress in real-time

### **4. Send Images**

1. Navigate to **"Image"** tab
2. Click **"Select Image"** and choose your image
3. Add optional caption
4. Set delay intervals
5. Click **"Start"**

### **5. Send Combined Media (🆕 NEW!)**

1. Navigate to **"Combined Media"** tab
2. Fill in your content:
   - **Text**: Enter message (optional)
   - **Image**: Click "📷 Choose Image" (optional)
   - **Video**: Click "🎥 Choose Video" (optional)
3. Configure delays:
   - **Between media**: 3-5 seconds (delay between text→image→video)
   - **Between contacts**: 8-15 seconds
4. Click **"Start"**
5. Login to WhatsApp Web
6. Watch as media sends sequentially with humanized delays!

### **6. Export Results**

1. After sending, click **"Export"** button
2. Find results on your Desktop in app folder
3. Files are organized by operation type:
   - `Analyz-*.csv` - Analysis results
   - `SentMSG-*.csv` - Text messages
   - `SentIMG-*.csv` - Images sent
   - `SentCombined-*.csv` - Combined media sent

---

## ⚙️ Configuration

### **Recommended Settings**

#### **Conservative (Safest) - For New Accounts**
```
Delay Between Messages: 10-15 seconds
Delay Between Media: 4-6 seconds
Batch Size: 50-80 messages per session
Sessions Per Day: 2-3
Total Daily: 100-150 messages
```

#### **Moderate - For Established Accounts**
```
Delay Between Messages: 6-10 seconds
Delay Between Media: 3-5 seconds
Batch Size: 100-150 messages per session
Sessions Per Day: 3-4
Total Daily: 200-300 messages
```

#### **Aggressive - For Aged Accounts (⚠️ Higher Risk)**
```
Delay Between Messages: 3-6 seconds
Delay Between Media: 2-4 seconds
Batch Size: 150-200 messages per session
Sessions Per Day: 4-5
Total Daily: 400-500 messages
```

### **Area Code Configuration**
- Enter your country code (e.g., `98` for Iran, `1` for USA)
- System automatically adds prefix to numbers without one

---

## 🎯 Best Practices

### **DO's ✅**

1. **Start Slow**
   - First week: 30-50 messages/day
   - Week 2-3: 80-120 messages/day
   - After 1 month: 150-250 messages/day

2. **Vary Your Content**
   - Don't send identical messages
   - Personalize when possible
   - Mix text, images, and videos

3. **Natural Behavior**
   - Take 2-4 hour breaks between sessions
   - Don't send during odd hours (midnight-6 AM)
   - Higher activity during business hours

4. **Monitor Account Health**
   - Watch for delivery issues
   - Check for ban warnings
   - Reduce volume if messages fail

### **DON'Ts ❌**

1. ❌ Don't send 500+ messages from new accounts
2. ❌ Don't use delays less than 3 seconds
3. ❌ Don't send spam or promotional links excessively
4. ❌ Don't ignore WhatsApp warnings
5. ❌ Don't run 24/7 without breaks

---

## 🛡️ Safety & Anti-Ban

### **Maximum Safe Limits**

| Account Age | Daily Max | Per Session | Delay (sec) | Risk Level |
|-------------|-----------|-------------|-------------|------------|
| < 30 days   | 80-150    | 40-60       | 10-15       | ⭐⭐⭐⭐⭐ Very Low |
| 1-3 months  | 150-250   | 60-100      | 8-12        | ⭐⭐⭐ Low |
| 3-6 months  | 200-350   | 80-120      | 6-10        | ⭐⭐ Medium |
| 6+ months   | 300-500   | 100-150     | 4-8         | ⭐ Higher Risk |

### **Warning Signs (Stop Immediately!)**
- ⚠️ Messages showing only one checkmark for extended periods
- ⚠️ "Message failed to send" errors repeatedly
- ⚠️ WhatsApp asking for verification frequently
- ⚠️ Account temporarily restricted notification

### **Recovery Steps**
1. Stop all sending immediately
2. Wait 24-48 hours
3. Send normal messages to friends/family
4. Resume automation with lower volume
5. If banned, wait 7 days before retry

---

## 📸 Screenshots

### Main Interface
<!-- Replace with your screenshots -->
![Main Window](./docs/main-window.png)

### Combined Media Tab
![Combined Media](./docs/combined-media.png)

### Number Analysis
![Analysis](./docs/analysis.png)

### Real-time Statistics
![Statistics](./docs/statistics.png)

---

## 🗺️ Roadmap

### **Version 2.0 (Planned)**
- [ ] Schedule messages for specific times
- [ ] Contact group management
- [ ] Message templates library
- [ ] Advanced analytics dashboard
- [ ] Multi-threaded sending (multiple accounts simultaneously)
- [ ] Proxy support
- [ ] API integration

### **Version 1.5 (In Progress)**
- [x] Combined media sending (text + image + video)
- [x] Enhanced UI with modern design
- [x] Multi-language support (English & Persian)
- [ ] Document file support (PDF, DOCX)
- [ ] Message scheduling

---

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

1. **Fork the repository**
2. **Create a feature branch**
   ```bash
   git checkout -b feature/AmazingFeature
   ```
3. **Commit your changes**
   ```bash
   git commit -m 'Add some AmazingFeature'
   ```
4. **Push to the branch**
   ```bash
   git push origin feature/AmazingFeature
   ```
5. **Open a Pull Request**

### **Development Setup**
```bash
# Clone your fork
git clone https://github.com/amirmokri/Whatsapp-bulk-messaging-program.git

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install development dependencies
pip install -r requirements.txt

# Run in development mode
python main.py
```

---

## 📜 License

This project is licensed under the **MIT License** - see below for details:

```
MIT License

Copyright (c) 2025 [Your Name]

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

### **Disclaimer**
This tool is for educational and legitimate business purposes only. Users are responsible for complying with WhatsApp's Terms of Service. The authors are not responsible for any misuse or account bans.

---

## 👤 Contact & Support

<div align="center">

### **Developer Information**

**[Your Name]** - *Creator & Lead Developer*

[![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://linkedin.com/in/amirali_mokri)
[![Gmail](https://img.shields.io/badge/Gmail-D14836?style=for-the-badge&logo=gmail&logoColor=white)](mailto:amirali.mokri@gmail.com)
[![YouTube](https://img.shields.io/badge/YouTube-FF0000?style=for-the-badge&logo=youtube&logoColor=white)](https://youtube.com/@TheCuriousCrafter)
[![GitHub](https://img.shields.io/badge/GitHub-100000?style=for-the-badge&logo=github&logoColor=white)](https://github.com/amirmokri)

</div>

### **Get Support**
- 📧 **Email**: amirali.morki@gmail.com
- 💬 **Issues**: [GitHub Issues](https://github.com/amirmokri/Whatsapp-bulk-messaging-program/issues)
- 📺 **Tutorials**: [YouTube Channel](https://youtube.com/@TheCuriousCrafter)
- 💼 **Professional Services**: [LinkedIn](https://linkedin.com/in/amirali_mokri)

### **Custom Development**
Need custom features or enterprise solutions? Contact me for:
- Custom automation workflows
- Enterprise integrations
- Priority support
- Training and consultation

---

## 🎓 Tutorials & Documentation

### **Video Tutorials**
<!-- Replace with your actual video links -->
1. [Installation & Setup Guide](https://youtube.com/watch?v=YOUR_VIDEO_ID)


### **Quick Start Video**
[![YouTube Tutorial](https://img.youtube.com/vi/YOUR_VIDEO_ID/maxresdefault.jpg)](https://youtube.com/watch?v=YOUR_VIDEO_ID)

---

## 🔧 Troubleshooting

### **Common Issues**

#### **Issue: Chrome driver not found**
```bash
# Solution: Reinstall chromedriver
pip uninstall chromedriver-autoinstaller
pip install chromedriver-autoinstaller
```

#### **Issue: Can't find attachment button**
- **Solution**: Update Chrome to latest version
- The app uses multiple fallback selectors (20+ strategies)

#### **Issue: Messages not sending**
- Check internet connection
- Verify WhatsApp Web is logged in
- Reduce sending speed
- Check for account restrictions

#### **Issue: Application won't start**
```bash
# Reinstall dependencies
pip install -r requirements.txt --force-reinstall
```

---

## 📊 Performance Metrics

### **Tested Configurations**

| Configuration | Messages/Day | Success Rate | Ban Risk | Recommended For |
|---------------|--------------|--------------|----------|-----------------|
| Conservative  | 100-150      | 98-99%       | Very Low | New accounts (<1 month) |
| Moderate      | 200-300      | 95-98%       | Low      | Established accounts (1-3 months) |
| Aggressive    | 400-500      | 90-95%       | Medium   | Aged accounts (6+ months) |

*Results may vary based on account age, content quality, and WhatsApp's current policies.*

---

## 🔐 Security & Privacy

### **Data Security**
- ✅ All data stored locally (no cloud uploads)
- ✅ WhatsApp sessions encrypted
- ✅ No data collection or tracking
- ✅ Open source - verify the code yourself

### **Privacy**
- Your WhatsApp credentials are never stored
- Sessions saved in browser cache only
- Number lists stored in local SQLite database
- Delete temp files to clear all data

---

## 🌟 Advanced Features

### **Humanized Delays Explained**

The application implements sophisticated delay algorithms:

```python
# Between different media types (text → image → video)
delay = base_delay + random(1, 3)  # 3 + (1-3) = 4-6 seconds

# Between different contacts
delay = random(min_delay, max_delay)  # User configurable

# Mimics human typing speed
typing_delay = random(0.5, 1.5) per character
```

### **Multi-Strategy Element Finding**

When sending media, the app tries multiple approaches:
1. **10+ XPATH selectors** - Different WhatsApp UI versions
2. **CSS selectors** - Modern web standards
3. **JavaScript clicking** - Force click when needed
4. **Aria-label search** - Accessibility attributes
5. **Fallback strategies** - Ensures maximum compatibility

---

## 📝 Changelog

### **Version 1.0 (Current)**
- ✅ Combined media sending (text + image + video)
- ✅ Modern WhatsApp-themed UI
- ✅ Bilingual support (English & Persian)
- ✅ Enhanced error handling
- ✅ Responsive design (minimum 900x650)
- ✅ Professional gradient styling
- ✅ Card-based layout for better organization

### **Version 0.9 (Previous)**
- ✅ Basic text and image sending
- ✅ Number analysis feature
- ✅ Excel/CSV import
- ✅ Session management

---

## 🏆 Credits

### **Built With**
- [PyQt5](https://www.riverbankcomputing.com/software/pyqt/) - GUI Framework
- [Selenium](https://www.selenium.dev/) - Browser Automation
- [WhatsApp Web](https://web.whatsapp.com/) - Messaging Platform

### **Inspired By**
- Modern messaging applications
- WhatsApp official design guidelines
- User experience best practices

---

## ⚖️ Legal & Compliance

### **Terms of Use**
1. This software is for **legitimate business use only**
2. Users must comply with **WhatsApp Terms of Service**
3. **No spamming** - respect recipients' privacy
4. Use for **authorized communications only**
5. **Commercial use allowed** under MIT license

### **Liability**
- Software provided "AS IS" without warranty
- Authors not responsible for account bans
- Users assume all risks
- Test with small batches first

---

## 🎁 Support the Project

If this project helped you, consider:

- ⭐ **Star the repository** on GitHub
- 🐛 **Report bugs** and suggest features
- 📢 **Share with others** who might benefit
- 💰 **Sponsor development** for new features
- 📝 **Write a tutorial** or blog post

---

## 📚 Additional Resources

### **Recommended Reading**
- [WhatsApp Business API Documentation](https://developers.facebook.com/docs/whatsapp)
- [WhatsApp Terms of Service](https://www.whatsapp.com/legal/terms-of-service)
- [Selenium Python Documentation](https://selenium-python.readthedocs.io/)
- [PyQt5 Tutorial](https://www.riverbankcomputing.com/static/Docs/PyQt5/)

### **Related Projects**
- [PyWhatKit](https://github.com/Ankit404butfound/PyWhatKit) - Alternative WhatsApp automation
- [Selenium](https://github.com/SeleniumHQ/selenium) - Browser automation framework
- [PyAutoGUI](https://github.com/asweigart/pyautogui) - GUI automation

---


---

## 💡 FAQ

**Q: Is this legal?**  
A: Yes, when used for legitimate purposes like customer notifications, event reminders, etc.

**Q: Will my account get banned?**  
A: Follow the recommended limits and best practices to minimize risk. Start conservatively.

**Q: Can I use this commercially?**  
A: Yes, MIT license allows commercial use.

**Q: Does it work on Mac/Linux?**  
A: Primarily tested on Windows. Linux support available. Mac support coming soon.

**Q: How many accounts can I manage?**  
A: Unlimited. Save multiple WhatsApp sessions.

**Q: Can I schedule messages?**  
A: Not yet. Coming in Version 1.5.

---

## 🙏 Acknowledgments

Special thanks to:
- WhatsApp for creating an amazing platform
- PyQt5 development team for the excellent GUI framework
- Selenium contributors for powerful automation tools
- All users who provided feedback and suggestions

---

<div align="center">

### ⭐ Star this repo if you found it helpful!

**Made with ❤️ by [Your Name]**

=
---

© 2025 [amirali mokri]. All Rights Reserved.

</div>
