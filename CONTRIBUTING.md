# 🤝 Contributing to WhatsApp Pro Sender

First off, thank you for considering contributing to WhatsApp Pro Sender! It's people like you that make this tool better for everyone.

## 📋 Table of Contents

- [Code of Conduct](#code-of-conduct)
- [How Can I Contribute?](#how-can-i-contribute)
- [Development Setup](#development-setup)
- [Pull Request Process](#pull-request-process)
- [Style Guidelines](#style-guidelines)
- [Community](#community)

---

## 📜 Code of Conduct

### Our Pledge

We are committed to providing a welcoming and inspiring community for all.

### Our Standards

**Positive behavior includes:**
- Using welcoming and inclusive language
- Being respectful of differing viewpoints
- Gracefully accepting constructive criticism
- Focusing on what is best for the community

**Unacceptable behavior includes:**
- Trolling, insulting/derogatory comments
- Public or private harassment
- Publishing others' private information
- Other unethical or unprofessional conduct

---

## 🛠️ How Can I Contribute?

### 🐛 Reporting Bugs

Before creating bug reports, please check existing issues. When creating a bug report, include:

- **Clear title** and description
- **Steps to reproduce** the issue
- **Expected vs actual behavior**
- **Screenshots** if applicable
- **System information** (OS, Python version, etc.)
- **Error logs** from `src/logs/app.log`

**Bug Report Template:**
```markdown
**Describe the bug**
A clear description of what the bug is.

**To Reproduce**
Steps to reproduce:
1. Go to '...'
2. Click on '....'
3. See error

**Expected behavior**
What you expected to happen.

**Screenshots**
If applicable, add screenshots.

**Environment:**
 - OS: [e.g. Windows 10]
 - Python Version: [e.g. 3.10]
 - App Version: [e.g. 1.0]

**Additional context**
Add any other context about the problem.
```

### 💡 Suggesting Enhancements

Enhancement suggestions are tracked as GitHub issues. Include:

- **Clear title** and detailed description
- **Use case**: Why is this enhancement useful?
- **Proposed solution**: How should it work?
- **Alternatives considered**: Other approaches you thought about

### 🔧 Code Contributions

1. **Fork** the repository
2. **Create a branch** for your feature
3. **Make your changes** with clear commits
4. **Test thoroughly** 
5. **Submit a pull request**

---

## 💻 Development Setup

### Prerequisites
- Python 3.8 or higher
- Git
- Chrome browser

### Setup Instructions

```bash
# 1. Fork and clone your fork
git clone https://github.com/amirmokri/Whatsapp-bulk-messaging-program.git
cd Whatsapp-bulk-messaging-program

# 2. Create virtual environment
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the application
python main.py
```

### Running Tests
```bash
# Run all tests
python -m pytest

# Run specific test
python -m pytest tests/test_browserCtrl.py
```

---

## 📤 Pull Request Process

### Before Submitting

1. **Test your changes** thoroughly
2. **Update documentation** if needed
3. **Follow code style** guidelines
4. **Add comments** for complex logic
5. **Update requirements.txt** if you added dependencies

### PR Checklist

- [ ] Code follows the project's style guidelines
- [ ] Self-review of code performed
- [ ] Comments added for complex code
- [ ] Documentation updated (if applicable)
- [ ] No new warnings generated
- [ ] Tests pass locally
- [ ] PR description clearly explains changes

### PR Template

```markdown
## Description
Brief description of changes

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Breaking change
- [ ] Documentation update

## Testing
Describe how you tested your changes

## Screenshots (if applicable)
Add screenshots of UI changes

## Checklist
- [ ] Code follows style guidelines
- [ ] Self-reviewed code
- [ ] Commented complex code
- [ ] Updated documentation
- [ ] Tests pass
```

---

## 🎨 Style Guidelines

### Python Code Style

Follow **PEP 8** guidelines:

```python
# Good ✅
def send_message(number, text, delay=5):
    """
    Send a text message to a WhatsApp number.
    
    Args:
        number (str): Phone number with country code
        text (str): Message content
        delay (int): Delay in seconds before sending
        
    Returns:
        bool: True if sent successfully, False otherwise
    """
    try:
        # Implementation
        pass
    except Exception as e:
        log.exception(f"Error sending to {number}: {e}")
        return False
    return True

# Bad ❌
def sendmsg(n,t,d=5):
    # no documentation
    pass
```

### Commit Messages

Use clear, descriptive commit messages:

```bash
# Good ✅
git commit -m "Add video support to combined media feature"
git commit -m "Fix attachment button selector for new WhatsApp UI"
git commit -m "Update Persian translations for error messages"

# Bad ❌
git commit -m "fixed stuff"
git commit -m "updates"
git commit -m "..."
```

### UI Design Principles

- **Consistency**: Use existing color palette
- **Spacing**: Maintain 15-20px between major sections
- **Accessibility**: Ensure good contrast ratios
- **Responsiveness**: Test at different window sizes

---

## 🏗️ Project Structure

```
Whatsapp-bulk-messaging-program/
├── main.py                 # Main application entry point
├── wasender.py             # Auto-generated UI file
├── browserCtrl.py          # Browser automation logic
├── appLog.py               # Logging configuration
├── requirements.txt        # Python dependencies
├── README.md               # This file
├── LICENSE                 # MIT License
├── CONTRIBUTING.md         # Contribution guidelines
│
├── src/
│   ├── lang/
│   │   └── translations.json   # Multi-language support
│   ├── logs/
│   │   └── app.log            # Application logs
│   ├── dpi.py                 # DPI scaling
│   ├── logcolor.py            # Log colorization
│   └── logging.ini            # Logging config
│
├── ui/
│   ├── MainWindow.ui          # Main window UI file
│   ├── importNum.ui           # Import dialog UI
│   ├── accountsList.ui        # Accounts dialog UI
│   └── NumberGenerate.ui      # Generator dialog UI
│
├── docs/
│   ├── README_IMAGES.md       # Screenshot guide
│   ├── PERSONALIZATION_GUIDE.md  # Customization guide
│   └── *.png                  # Screenshots
│
├── fonts/
│   └── MesloLGS NF.ttf       # Custom font
│
└── temp/
    ├── cache/                 # WhatsApp session cache
    └── temporary.data         # SQLite database
```

---

## 🧪 Testing Guidelines

### Manual Testing Checklist

Before submitting PR, test:

- [ ] Application starts without errors
- [ ] All tabs load properly
- [ ] Language switching works (EN ↔ FA)
- [ ] Number import works (CSV, Excel, manual)
- [ ] Text sending works
- [ ] Image sending works
- [ ] Video sending works
- [ ] Combined media works
- [ ] Delays are properly applied
- [ ] Statistics update correctly
- [ ] Export function works
- [ ] Stop button works
- [ ] Session persistence works

### Test Cases

```python
# Example test case
def test_humanized_delay():
    """Test that delays are randomized"""
    delays = []
    for i in range(10):
        delay = calculate_delay(min=3, max=6)
        delays.append(delay)
    
    # All delays should be different (humanized)
    assert len(set(delays)) > 1
    # All delays should be in range
    assert all(3 <= d <= 6 for d in delays)
```

---

## 🌟 Good First Issues

New to the project? Look for issues labeled:
- `good first issue` - Easy fixes for beginners
- `help wanted` - We need your expertise
- `documentation` - Improve docs

---

## 🎓 Resources for Contributors

### Learning Resources
- [PyQt5 Documentation](https://www.riverbankcomputing.com/static/Docs/PyQt5/)
- [Selenium Python Docs](https://selenium-python.readthedocs.io/)
- [PEP 8 Style Guide](https://pep8.org/)
- [Git Best Practices](https://git-scm.com/book/en/v2)

### Tools We Use
- **IDE**: VSCode, PyCharm
- **Version Control**: Git
- **Testing**: pytest
- **Code Formatting**: autopep8, black
- **Linting**: pylint, flake8

---

## 📬 Questions?

Don't hesitate to ask questions:
- Open an issue with `question` label
- Email: YOUR_EMAIL@gmail.com
- Join our community: [Discord](https://discord.gg/YOUR_SERVER)

---

## 🙏 Thank You!

Your contributions make this project better for everyone. We appreciate your time and effort!

<div align="center">

**Happy Coding!** 🎉

Made with ❤️ by me

</div>

