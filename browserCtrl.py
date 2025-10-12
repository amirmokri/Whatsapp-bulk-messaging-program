from PyQt5.QtCore import pyqtSignal, QThread
from selenium import webdriver
import json
import os
import platform
import time
import random
import pyperclip
import subprocess
from selenium.common.exceptions import WebDriverException, TimeoutException
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from subprocess import CREATE_NO_WINDOW
import chromedriver_autoinstaller
from appLog import log


try:
    log.info("browserCTRL start to dl")
    chromedriver_autoinstaller.install()
except:
    log.exception("")
CHROME = 1
FIREFOX = 2


class Web(QThread):
    __URL = 'https://web.whatsapp.com/'
    driverNum = 0
    lcdNumber_reviewed = pyqtSignal(int)
    lcdNumber_nwa = pyqtSignal(int)
    lcdNumber_wa = pyqtSignal(int)
    LogBox = pyqtSignal(str)
    wa = pyqtSignal(str)
    nwa = pyqtSignal(str)
    EndWork = pyqtSignal(str)

    def __init__(self, parent=None, counter_start=0, step='A', numList=None, sleepMin=3, sleepMax=6, text='', path='',
                 Remember=False, browser=1, video_path='', media_delay=3):
        """
        Initialize Web automation thread for WhatsApp bulk messaging
        
        Args:
            parent: Parent Qt object
            counter_start: Starting counter for batch operations
            step: Operation type - 'A' (Analyze), 'M' (Message), 'I' (Image), 'C' (Combined), 'Add' (Add Account)
            numList: List of phone numbers to process
            sleepMin: Minimum delay between messages (seconds)
            sleepMax: Maximum delay between messages (seconds)
            text: Text message content
            path: Path to image file
            Remember: Whether to remember WhatsApp session
            browser: Browser choice (1=Chrome, 2=Firefox)
            video_path: Path to video file for combined media
            media_delay: Delay between sending different media types (seconds)
        """
        super(Web, self).__init__(parent)
        self.counter_start = counter_start
        self.Numbers = numList
        self.step = step
        self.sleepMin = sleepMin
        self.sleepMax = sleepMax
        self.text = text
        self.path = path  # Image path
        self.video_path = video_path  # Video path for combined media
        self.media_delay = media_delay  # Delay between sending different media
        self.remember = Remember
        self.isRunning = True
        try:
            if not os.path.exists('./temp/cache'):
                os.makedirs('temp/cache/')
        except:
            os.makedirs('./temp/cache/')
        # Save Session Section
        self.__platform = platform.system().lower()
        if self.__platform != 'windows' and self.__platform != 'linux':
            raise OSError('Only Windows and Linux are supported for now.')

        self.__browser_choice = 0
        self.__browser_options = None
        self.__browser_user_dir = None
        self.__driver = None
        self.service = Service()
        self.service.creation_flags = CREATE_NO_WINDOW
        if browser == 1:
            self.set_browser(CHROME)
        elif browser == 2:
            self.set_browser(FIREFOX)

        self.__init_browser()

    def driverBk(self):
        option = webdriver.ChromeOptions()
        option.add_argument("--disable-notifications")
        # option.add_argument(fr"--user-data-dir={userDataPath}")
        try:
            try:
                self.__driver = webdriver.Chrome(options=option, service=self.service)
                log.debug("webDriver")
            except:
                log.exception("error remeber")
                self.__driver = webdriver.Chrome(service=self.service)
        except:
            log.exception("Chrome ->:")
            # if not os.path.exists('temp/F.Options'):
            #     os.mkdir('temp/F.Options')
            # optionsF = webdriver.FirefoxOptions()
            # optionsF.add_argument('-headless')  ## hidden Browser
            try:
                self.__driver = webdriver.Firefox()
            except:
                pass
        try:
            self.__driver.set_window_position(0, 0)
            self.__driver.set_window_size(1080, 840)
        except:
            pass

    def is_logged_in(self):
        status = self.__driver.execute_script(
            "if (document.querySelector('*[data-icon=new-chat-outline]') !== null) { return true } else { return false }"
        )
        return status

    def copyToClipboard(self, text):
        try:  # Copy Text To clipboard
            try:
                subprocess.run("pbcopy", universal_newlines=True, input=text)
            except Exception:
                pyperclip.copy(text)
        except Exception:
            subprocess.run("pbcopy", universal_newlines=True, input=text)
        finally:
            pyperclip.copy(text)

    def ANALYZ(self):
        try:
            log.debug("analyz")
            if self.remember:
                log.debug("remember")
                cacheList = os.listdir('temp/cache/')
                if len(cacheList) != 0:
                    self.access_by_file(f"./temp/cache/{cacheList[0]}")
                    log.debug('recover')
                else:
                    self.driverBk()
                    self.__driver.get(self.__URL)
            else:
                log.debug("! remember !")
                self.driverBk()
                self.__driver.get(self.__URL)

            while True:
                log.debug("Login Check")
                time.sleep(1)
                if self.is_logged_in():
                    log.debug("login")
                    logtxt = "Login Success"
                    self.LogBox.emit(logtxt)
                    break
            log.debug("thread:", self.counter_start)
            i = 0
            f = 0
            nf = 0
            for num in self.Numbers:
                logtxt = ""
                try:
                    time.sleep(3)
                    if i == 0:
                        execu = f"""
                                var a = document.createElement('a');
                                var link = document.createTextNode("hiding");
                                a.appendChild(link);
                                a.href = "https://wa.me/{num}";
                                document.head.appendChild(a);
                                """
                        try:
                            self.__driver.execute_script(execu)
                        except:
                            log.exception("error")
                    else:
                        element = self.__driver.find_element(By.XPATH, '/html/head/a')
                        self.__driver.execute_script(f"arguments[0].setAttribute('href','https://wa.me/{num}');",
                                                     element)
                    user = self.__driver.find_element(By.XPATH, '/html/head/a')
                    self.__driver.execute_script("arguments[0].click();", user)
                    time.sleep(2)
                    sourceWeb = self.__driver.page_source
                    if "Phone number shared via url is invalid" in sourceWeb:
                        log.debug("Not Found %s", num)
                        nf += 1
                        self.lcdNumber_nwa.emit(nf)
                        logtxt = f"Number::{num} => Not Find!"
                        self.nwa.emit(f"{num}")
                    else:
                        log.debug("find %s", num)
                        f += 1
                        self.lcdNumber_wa.emit(f)
                        logtxt = f"Number::{num} => Find."
                        self.wa.emit(f"{num}")
                except:
                    logtxt = f"Number::{num} Error !"
                    continue
                finally:
                    i += 1
                    log.debug(i)
                    self.lcdNumber_reviewed.emit(i)
                    self.LogBox.emit(logtxt)
            time.sleep(2)
            log.debug("end")
            self.EndWork.emit("-- analysis completed --")
            self.isRunning = False
            self.__driver.quit()
        except:
            log.exception("Analyz ->:")

    def SendTEXT(self):
        log.debug("sent text")
        if self.remember:
            cacheList = os.listdir('temp/cache/')
            if len(cacheList) != 0:
                self.access_by_file(f"./temp/cache/{cacheList[0]}")
                log.debug('recover')
            else:
                self.driverBk()
                self.__driver.get(self.__URL)
        else:
            self.driverBk()
            self.__driver.get(self.__URL)
        time.sleep(2)
        while True:
            time.sleep(1)
            if self.is_logged_in():
                log.debug("login")
                logtxt = "Login Success"
                self.LogBox.emit(logtxt)
                break
        i = 0
        f = 0
        nf = 0
        from random import randint
        log.debug(self.Numbers)
        for num in self.Numbers:
            logtxt = ""
            try:
                time.sleep(3)
                if i == 0:
                    execu = f"""
                            var a = document.createElement('a');
                            var link = document.createTextNode("hiding");
                            a.appendChild(link);
                            a.href = "https://wa.me/{num}";
                            document.head.appendChild(a);
                            """
                    try:
                        self.__driver.execute_script(execu)
                    except:
                        log.exception("error")
                        logtxt = "ERROR !"
                        break
                else:
                    element = self.__driver.find_element(By.XPATH, '/html/head/a')
                    self.__driver.execute_script(
                        f"arguments[0].setAttribute('href','https://wa.me/{num}');", element)
                user = self.__driver.find_element(By.XPATH, '/html/head/a')
                self.__driver.execute_script("arguments[0].click();", user)
                time.sleep(2)
                sourceWeb = self.__driver.page_source
                if "Phone number shared via url is invalid" in sourceWeb:
                    log.debug("Not Found %s", num)
                    nf += 1
                    self.lcdNumber_nwa.emit(nf)
                    logtxt = f"Number::{num} => No Send!"
                    self.nwa.emit(f"{num}")
                else:
                    log.debug("find %s", num)
                    # Add random delay to avoid detection
                    time.sleep(random.uniform(2, 4))
                    # Try multiple selectors for text input
                    try:
                        textBox = WebDriverWait(self.__driver, 10).until(
                            EC.element_to_be_clickable((By.XPATH, '//div[@title="Type a message"]'))
                        )
                    except:
                        try:
                            textBox = WebDriverWait(self.__driver, 5).until(
                                EC.element_to_be_clickable((By.XPATH, '//div[@data-tab="10"]'))
                            )
                        except:
                            try:
                                textBox = WebDriverWait(self.__driver, 5).until(
                                    EC.element_to_be_clickable((By.XPATH, '//div[@role="textbox"]'))
                                )
                            except:
                                textBox = WebDriverWait(self.__driver, 5).until(
                                    EC.element_to_be_clickable((By.XPATH, '//div[@contenteditable="true"]'))
                                )
                    time.sleep(1)
                    # Click on text box first to ensure focus
                    textBox.click()
                    time.sleep(0.5)
                    self.copyToClipboard(self.text)
                    textBox.send_keys(Keys.CONTROL, 'v')
                    time.sleep(1)
                    try:
                        textBox.send_keys(Keys.RETURN)
                    except Exception:
                        textBox.send_keys(Keys.ENTER)
                    time.sleep(1)
                    f += 1
                    self.lcdNumber_wa.emit(f)
                    logtxt = f"Number::{num} => Sent."
                    self.wa.emit(f"{num}")
                time.sleep(randint(self.sleepMin, self.sleepMax))
            except Exception as e:
                logtxt = f"Error To Number = {num}: {str(e)}"
                log.exception("Error sendTEXT")
                continue
            finally:
                i += 1
                self.lcdNumber_reviewed.emit(i)
                self.LogBox.emit(logtxt)
        log.debug("end msg")
        self.EndWork.emit("-- Send Message completed --")
        self.stop()
        self.isRunning = False

    def SendIMG(self):
        log.debug("sent img")
        if self.remember:
            cacheList = os.listdir('temp/cache/')
            if len(cacheList) != 0:
                self.access_by_file(f"./temp/cache/{cacheList[0]}")
                log.debug('recover')
            else:
                self.driverBk()
                self.__driver.get(self.__URL)
        else:
            self.driverBk()
            self.__driver.get(self.__URL)
        time.sleep(2)
        while True:
            time.sleep(1)
            if self.is_logged_in():
                log.debug("login")
                logtxt = "Login Success"
                self.LogBox.emit(logtxt)
                break
        i = 0
        f = 0
        nf = 0
        from random import randint
        log.debug(self.Numbers)
        for num in self.Numbers:
            logtxt = ""
            try:
                time.sleep(3)
                if i == 0:
                    execu = f"""
                            var a = document.createElement('a');
                            var link = document.createTextNode("hiding");
                            a.appendChild(link);
                            a.href = "https://wa.me/{num}";
                            document.head.appendChild(a);
                            """
                    try:
                        self.__driver.execute_script(execu)
                    except:
                        log.exception("error img")
                        logtxt = "ERROR !"
                        break
                else:
                    element = self.__driver.find_element(By.XPATH, '/html/head/a')
                    self.__driver.execute_script(f"arguments[0].setAttribute('href','https://wa.me/{num}');", element)
                user = self.__driver.find_element(By.XPATH, '/html/head/a')
                self.__driver.execute_script("arguments[0].click();", user)
                time.sleep(2)
                sourceWeb = self.__driver.page_source
                if "Phone number shared via url is invalid" in sourceWeb:
                    log.debug("Not Found %s", num)
                    nf += 1
                    self.lcdNumber_nwa.emit(nf)
                    logtxt = f"Number::{num} => No Send"
                    self.nwa.emit(f"{num}")
                else:
                    log.debug("find %s", num)
                    # Add random delay to avoid detection
                    time.sleep(random.uniform(2, 4))
                    
                    # First, ensure we're in the message input area
                    try:
                        message_input = WebDriverWait(self.__driver, 5).until(
                            EC.presence_of_element_located((By.XPATH, '//div[@contenteditable="true" and @data-tab="10"]'))
                        )
                        message_input.click()
                        time.sleep(1)
                    except:
                        pass
                    
                    # Try multiple selectors for attachment button (updated for current WhatsApp Web)
                    try:
                        # Current WhatsApp Web attachment button selectors - try the most common ones first
                        attach_button = WebDriverWait(self.__driver, 10).until(
                            EC.element_to_be_clickable((By.XPATH, '//div[@data-testid="attach-button"]'))
                        )
                        attach_button.click()
                        log.debug("Found attachment button with data-testid")
                    except:
                        try:
                            # Try newer WhatsApp Web selectors
                            attach_button = WebDriverWait(self.__driver, 5).until(
                                EC.element_to_be_clickable((By.XPATH, '//div[@role="button" and @data-testid="attach-button"]'))
                            )
                            attach_button.click()
                            log.debug("Found attachment button with role button")
                        except:
                            try:
                                attach_button = WebDriverWait(self.__driver, 5).until(
                                    EC.element_to_be_clickable((By.XPATH, '//span[@data-icon="attach-menu-plus"]'))
                                )
                                attach_button.click()
                                log.debug("Found attachment button with data-icon")
                            except:
                                try:
                                    attach_button = WebDriverWait(self.__driver, 5).until(
                                        EC.element_to_be_clickable((By.XPATH, '//div[@title="Attach"]'))
                                    )
                                    attach_button.click()
                                    log.debug("Found attachment button with title")
                                except:
                                    try:
                                        attach_button = WebDriverWait(self.__driver, 5).until(
                                            EC.element_to_be_clickable((By.XPATH, '//span[@data-icon="plus"]'))
                                        )
                                        attach_button.click()
                                        log.debug("Found attachment button with plus icon")
                                    except:
                                        try:
                                            # Try clicking the attachment icon directly
                                            attach_button = WebDriverWait(self.__driver, 5).until(
                                                EC.element_to_be_clickable((By.XPATH, '//div[@role="button" and @title="Attach"]'))
                                            )
                                            attach_button.click()
                                            log.debug("Found attachment button with role button")
                                        except:
                                            # Last resort - try to find any clickable element with attachment-related text
                                            try:
                                                attach_button = WebDriverWait(self.__driver, 5).until(
                                                    EC.element_to_be_clickable((By.XPATH, '//*[contains(@title, "Attach") or contains(@aria-label, "Attach") or contains(@data-testid, "attach")]'))
                                                )
                                                attach_button.click()
                                                log.debug("Found attachment button with generic selector")
                                            except:
                                                # Debug: Print available elements to help identify the correct selector
                                                log.debug("Could not find attachment button. Available elements:")
                                                try:
                                                    elements = self.__driver.find_elements(By.XPATH, '//*[contains(@title, "Attach") or contains(@aria-label, "Attach") or contains(@data-testid, "attach") or contains(@class, "attach")]')
                                                    for elem in elements[:5]:  # Show first 5 elements
                                                        log.debug("Element: %s - %s", elem.tag_name, elem.get_attribute("outerHTML")[:100])
                                                except:
                                                    pass
                                                raise Exception("Could not find attachment button with any selector")
                    time.sleep(2)
                    # Try multiple selectors for file input
                    try:
                        attch = WebDriverWait(self.__driver, 10).until(
                            EC.presence_of_element_located((By.XPATH, '//input[@accept="image/*,video/mp4,video/3gpp,video/quicktime"]'))
                        )
                    except:
                        try:
                            attch = WebDriverWait(self.__driver, 5).until(
                                EC.presence_of_element_located((By.XPATH, '//input[@type="file"]'))
                            )
                        except:
                            attch = WebDriverWait(self.__driver, 5).until(
                                EC.presence_of_element_located((By.XPATH, '//input[@accept="*"]'))
                            )
                    attch.send_keys(self.path)
                    time.sleep(2)
                    # Try multiple selectors for caption input
                    try:
                        caption = WebDriverWait(self.__driver, 10).until(
                            EC.element_to_be_clickable((By.XPATH, '//div[@role="textbox"]'))
                        )
                    except:
                        try:
                            caption = WebDriverWait(self.__driver, 5).until(
                                EC.element_to_be_clickable((By.XPATH, '//div[@contenteditable="true"]'))
                            )
                        except:
                            try:
                                caption = WebDriverWait(self.__driver, 5).until(
                                    EC.element_to_be_clickable((By.XPATH, '//div[@data-tab="10"]'))
                                )
                            except:
                                caption = WebDriverWait(self.__driver, 5).until(
                                    EC.element_to_be_clickable((By.XPATH, '//div[@title="Type a message"]'))
                                )
                    if self.text != '' and self.text != ' ':
                        # Click on caption box first to ensure focus
                        caption.click()
                        time.sleep(0.5)
                        self.copyToClipboard(self.text)
                        caption.send_keys(Keys.CONTROL, 'v')
                        time.sleep(1)
                    try:
                        caption.send_keys(Keys.RETURN)
                    except Exception:
                        caption.send_keys(Keys.ENTER)
                    f += 1
                    self.lcdNumber_wa.emit(f)
                    logtxt = f"Number::{num} => Sent"
                    self.wa.emit(f"{num}")
                time.sleep(randint(self.sleepMin, self.sleepMax))
            except Exception as e:
                logtxt = f"Error To Number = {num}: {str(e)}"
                log.exception("Error sendIMG")
                continue
            finally:
                i += 1
                self.lcdNumber_reviewed.emit(i)
                self.LogBox.emit(logtxt)
        self.EndWork.emit("-- Send Image completed --")
        self.stop()
        self.isRunning = False

    def SendCombined(self):
        """
        Send combined media (text, image, and video) to WhatsApp contacts.
        Sends each media type one by one with humanized delays to avoid detection.
        
        This method:
        1. Opens WhatsApp Web and verifies login
        2. For each number in the list:
           - Opens the chat
           - Sends text message (if provided)
           - Waits with humanized delay
           - Sends image (if provided)
           - Waits with humanized delay
           - Sends video (if provided)
           - Waits before moving to next contact
        """
        log.debug("Starting combined media send")
        
        # Initialize browser session
        if self.remember:
            cacheList = os.listdir('temp/cache/')
            if len(cacheList) != 0:
                self.access_by_file(f"./temp/cache/{cacheList[0]}")
                log.debug('Recovered session from cache')
            else:
                self.driverBk()
                self.__driver.get(self.__URL)
        else:
            self.driverBk()
            self.__driver.get(self.__URL)
        
        time.sleep(2)
        
        # Wait for WhatsApp login
        while True:
            time.sleep(1)
            if self.is_logged_in():
                log.debug("Login successful")
                logtxt = "Login Success"
                self.LogBox.emit(logtxt)
                break
        
        i = 0  # Counter for processed numbers
        f = 0  # Counter for successful sends
        nf = 0  # Counter for failed sends
        from random import randint
        
        log.debug(f"Processing {len(self.Numbers)} numbers")
        
        for num in self.Numbers:
            logtxt = ""
            try:
                time.sleep(3)  # Initial delay before opening chat
                
                # Create or update the WhatsApp link
                if i == 0:
                    execu = f"""
                            var a = document.createElement('a');
                            var link = document.createTextNode("hiding");
                            a.appendChild(link);
                            a.href = "https://wa.me/{num}";
                            document.head.appendChild(a);
                            """
                    try:
                        self.__driver.execute_script(execu)
                    except:
                        log.exception("Error creating WhatsApp link")
                        logtxt = "ERROR creating link!"
                        break
                else:
                    element = self.__driver.find_element(By.XPATH, '/html/head/a')
                    self.__driver.execute_script(
                        f"arguments[0].setAttribute('href','https://wa.me/{num}');", element)
                
                # Click the link to open chat
                user = self.__driver.find_element(By.XPATH, '/html/head/a')
                self.__driver.execute_script("arguments[0].click();", user)
                time.sleep(2)
                
                # Check if number is valid
                sourceWeb = self.__driver.page_source
                if "Phone number shared via url is invalid" in sourceWeb:
                    log.debug(f"Invalid number: {num}")
                    nf += 1
                    self.lcdNumber_nwa.emit(nf)
                    logtxt = f"Number::{num} => Invalid number"
                    self.nwa.emit(f"{num}")
                else:
                    log.debug(f"Valid number found: {num}")
                    
                    # Add random delay to mimic human behavior
                    time.sleep(random.uniform(2, 4))
                    
                    media_sent_count = 0
                    
                    # Send text message if provided
                    if self.text and self.text.strip():
                        try:
                            log.debug(f"Sending text to {num}")
                            # Find text input box with multiple selector attempts
                            try:
                                textBox = WebDriverWait(self.__driver, 10).until(
                                    EC.element_to_be_clickable((By.XPATH, '//div[@title="Type a message"]'))
                                )
                            except:
                                try:
                                    textBox = WebDriverWait(self.__driver, 5).until(
                                        EC.element_to_be_clickable((By.XPATH, '//div[@data-tab="10"]'))
                                    )
                                except:
                                    try:
                                        textBox = WebDriverWait(self.__driver, 5).until(
                                            EC.element_to_be_clickable((By.XPATH, '//div[@role="textbox"]'))
                                        )
                                    except:
                                        textBox = WebDriverWait(self.__driver, 5).until(
                                            EC.element_to_be_clickable((By.XPATH, '//div[@contenteditable="true"]'))
                                        )
                            
                            time.sleep(1)
                            textBox.click()
                            time.sleep(0.5)
                            self.copyToClipboard(self.text)
                            textBox.send_keys(Keys.CONTROL, 'v')
                            time.sleep(1)
                            
                            try:
                                textBox.send_keys(Keys.RETURN)
                            except Exception:
                                textBox.send_keys(Keys.ENTER)
                            
                            media_sent_count += 1
                            log.debug(f"Text sent successfully to {num}")
                            logtxt = f"Number::{num} => Text sent"
                            self.LogBox.emit(logtxt)
                            
                            # Humanized delay between media types
                            time.sleep(self.media_delay + random.uniform(1, 3))
                            
                        except Exception as e:
                            log.exception(f"Error sending text to {num}")
                            logtxt = f"Number::{num} => Text send failed: {str(e)}"
                            self.LogBox.emit(logtxt)
                    
                    # Send image if provided
                    if self.path and self.path.strip():
                        try:
                            log.debug(f"Sending image to {num}")
                            time.sleep(random.uniform(2, 3))
                            
                            # Multiple strategies to find and click attachment button
                            attach_clicked = False
                            
                            # Strategy 1: Try multiple XPATH selectors
                            attachment_xpaths = [
                                '//div[@title="Attach"]',
                                '//button[@aria-label="Attach"]',
                                '//div[@aria-label="Attach"]',
                                '//span[@data-icon="plus"]',
                                '//span[@data-icon="clip"]',
                                '//span[@data-testid="clip"]',
                                '//div[contains(@aria-label, "Attach")]',
                                '//div[@role="button"]//span[@data-icon="plus"]',
                                '//*[@data-icon="plus"]',
                                '//*[@data-icon="clip"]'
                            ]
                            
                            for xpath in attachment_xpaths:
                                try:
                                    attach_button = WebDriverWait(self.__driver, 3).until(
                                        EC.element_to_be_clickable((By.XPATH, xpath))
                                    )
                                    attach_button.click()
                                    attach_clicked = True
                                    log.debug(f"Attachment button found with xpath: {xpath}")
                                    break
                                except:
                                    continue
                            
                            # Strategy 2: Try using CSS selectors
                            if not attach_clicked:
                                css_selectors = [
                                    'span[data-icon="plus"]',
                                    'span[data-icon="clip"]',
                                    'button[aria-label*="Attach"]',
                                    'div[title*="Attach"]'
                                ]
                                
                                for css in css_selectors:
                                    try:
                                        attach_button = WebDriverWait(self.__driver, 3).until(
                                            EC.element_to_be_clickable((By.CSS_SELECTOR, css))
                                        )
                                        attach_button.click()
                                        attach_clicked = True
                                        log.debug(f"Attachment button found with CSS: {css}")
                                        break
                                    except:
                                        continue
                            
                            # Strategy 3: Try JavaScript click
                            if not attach_clicked:
                                try:
                                    # Find any element with clip or plus icon
                                    attach_button = self.__driver.find_element(By.XPATH, '//*[contains(@data-icon, "plus") or contains(@data-icon, "clip")]')
                                    self.__driver.execute_script("arguments[0].click();", attach_button)
                                    attach_clicked = True
                                    log.debug("Attachment button clicked via JavaScript")
                                except:
                                    pass
                            
                            # Strategy 4: Try finding by looking for SVG icons
                            if not attach_clicked:
                                try:
                                    # Sometimes the button is nested inside SVG paths
                                    buttons = self.__driver.find_elements(By.XPATH, '//button[@aria-label]')
                                    for btn in buttons:
                                        try:
                                            label = btn.get_attribute('aria-label').lower()
                                            if 'attach' in label or 'clip' in label:
                                                btn.click()
                                                attach_clicked = True
                                                log.debug(f"Attachment button found by aria-label: {label}")
                                                break
                                        except:
                                            continue
                                except:
                                    pass
                            
                            if not attach_clicked:
                                raise Exception("Could not find attachment button with any method")
                            
                            time.sleep(2)
                            
                            # Find file input and upload image
                            try:
                                attch = WebDriverWait(self.__driver, 10).until(
                                    EC.presence_of_element_located((By.XPATH, '//input[@accept="image/*,video/mp4,video/3gpp,video/quicktime"]'))
                                )
                            except:
                                try:
                                    attch = WebDriverWait(self.__driver, 5).until(
                                        EC.presence_of_element_located((By.XPATH, '//input[@type="file"]'))
                                    )
                                except:
                                    attch = WebDriverWait(self.__driver, 5).until(
                                        EC.presence_of_element_located((By.XPATH, '//input[@accept="*"]'))
                                    )
                            
                            attch.send_keys(self.path)
                            time.sleep(2)
                            
                            # Find send button and click
                            try:
                                send_button = WebDriverWait(self.__driver, 10).until(
                                    EC.element_to_be_clickable((By.XPATH, '//div[@role="button" and @aria-label="Send"]'))
                                )
                            except:
                                try:
                                    send_button = WebDriverWait(self.__driver, 5).until(
                                        EC.element_to_be_clickable((By.XPATH, '//span[@data-icon="send"]'))
                                    )
                                except:
                                    # Try pressing Enter on caption box
                                    caption_box = WebDriverWait(self.__driver, 5).until(
                                        EC.element_to_be_clickable((By.XPATH, '//div[@role="textbox"]'))
                                    )
                                    caption_box.send_keys(Keys.RETURN)
                                    send_button = None
                            
                            if send_button:
                                send_button.click()
                            
                            media_sent_count += 1
                            log.debug(f"Image sent successfully to {num}")
                            logtxt = f"Number::{num} => Image sent"
                            self.LogBox.emit(logtxt)
                            
                            # Humanized delay between media types
                            time.sleep(self.media_delay + random.uniform(1, 3))
                            
                        except Exception as e:
                            log.exception(f"Error sending image to {num}")
                            logtxt = f"Number::{num} => Image send failed: {str(e)}"
                            self.LogBox.emit(logtxt)
                    
                    # Send video if provided
                    if self.video_path and self.video_path.strip():
                        try:
                            log.debug(f"Sending video to {num}")
                            time.sleep(random.uniform(2, 3))
                            
                            # Multiple strategies to find and click attachment button (same as image)
                            attach_clicked = False
                            
                            # Try multiple XPATH selectors
                            attachment_xpaths = [
                                '//div[@title="Attach"]',
                                '//button[@aria-label="Attach"]',
                                '//div[@aria-label="Attach"]',
                                '//span[@data-icon="plus"]',
                                '//span[@data-icon="clip"]',
                                '//span[@data-testid="clip"]',
                                '//div[contains(@aria-label, "Attach")]',
                                '//div[@role="button"]//span[@data-icon="plus"]',
                                '//*[@data-icon="plus"]',
                                '//*[@data-icon="clip"]'
                            ]
                            
                            for xpath in attachment_xpaths:
                                try:
                                    attach_button = WebDriverWait(self.__driver, 3).until(
                                        EC.element_to_be_clickable((By.XPATH, xpath))
                                    )
                                    attach_button.click()
                                    attach_clicked = True
                                    log.debug(f"Attachment button found with xpath: {xpath}")
                                    break
                                except:
                                    continue
                            
                            # Try using CSS selectors
                            if not attach_clicked:
                                css_selectors = [
                                    'span[data-icon="plus"]',
                                    'span[data-icon="clip"]',
                                    'button[aria-label*="Attach"]',
                                    'div[title*="Attach"]'
                                ]
                                
                                for css in css_selectors:
                                    try:
                                        attach_button = WebDriverWait(self.__driver, 3).until(
                                            EC.element_to_be_clickable((By.CSS_SELECTOR, css))
                                        )
                                        attach_button.click()
                                        attach_clicked = True
                                        log.debug(f"Attachment button found with CSS: {css}")
                                        break
                                    except:
                                        continue
                            
                            # Try JavaScript click
                            if not attach_clicked:
                                try:
                                    attach_button = self.__driver.find_element(By.XPATH, '//*[contains(@data-icon, "plus") or contains(@data-icon, "clip")]')
                                    self.__driver.execute_script("arguments[0].click();", attach_button)
                                    attach_clicked = True
                                    log.debug("Attachment button clicked via JavaScript")
                                except:
                                    pass
                            
                            # Try finding by aria-label
                            if not attach_clicked:
                                try:
                                    buttons = self.__driver.find_elements(By.XPATH, '//button[@aria-label]')
                                    for btn in buttons:
                                        try:
                                            label = btn.get_attribute('aria-label').lower()
                                            if 'attach' in label or 'clip' in label:
                                                btn.click()
                                                attach_clicked = True
                                                log.debug(f"Attachment button found by aria-label: {label}")
                                                break
                                        except:
                                            continue
                                except:
                                    pass
                            
                            if not attach_clicked:
                                raise Exception("Could not find attachment button with any method")
                            
                            time.sleep(2)
                            
                            # Find file input and upload video
                            try:
                                attch = WebDriverWait(self.__driver, 10).until(
                                    EC.presence_of_element_located((By.XPATH, '//input[@accept="image/*,video/mp4,video/3gpp,video/quicktime"]'))
                                )
                            except:
                                try:
                                    attch = WebDriverWait(self.__driver, 5).until(
                                        EC.presence_of_element_located((By.XPATH, '//input[@type="file"]'))
                                    )
                                except:
                                    attch = WebDriverWait(self.__driver, 5).until(
                                        EC.presence_of_element_located((By.XPATH, '//input[@accept="*"]'))
                                    )
                            
                            attch.send_keys(self.video_path)
                            time.sleep(3)  # Video upload may take longer
                            
                            # Find send button and click
                            try:
                                send_button = WebDriverWait(self.__driver, 15).until(
                                    EC.element_to_be_clickable((By.XPATH, '//div[@role="button" and @aria-label="Send"]'))
                                )
                            except:
                                try:
                                    send_button = WebDriverWait(self.__driver, 5).until(
                                        EC.element_to_be_clickable((By.XPATH, '//span[@data-icon="send"]'))
                                    )
                                except:
                                    # Try pressing Enter on caption box
                                    caption_box = WebDriverWait(self.__driver, 5).until(
                                        EC.element_to_be_clickable((By.XPATH, '//div[@role="textbox"]'))
                                    )
                                    caption_box.send_keys(Keys.RETURN)
                                    send_button = None
                            
                            if send_button:
                                send_button.click()
                            
                            media_sent_count += 1
                            log.debug(f"Video sent successfully to {num}")
                            logtxt = f"Number::{num} => Video sent"
                            self.LogBox.emit(logtxt)
                            
                        except Exception as e:
                            log.exception(f"Error sending video to {num}")
                            logtxt = f"Number::{num} => Video send failed: {str(e)}"
                            self.LogBox.emit(logtxt)
                    
                    # Mark as successful if at least one media was sent
                    if media_sent_count > 0:
                        f += 1
                        self.lcdNumber_wa.emit(f)
                        logtxt = f"Number::{num} => Combined media sent ({media_sent_count} items)"
                        self.wa.emit(f"{num}")
                    else:
                        nf += 1
                        self.lcdNumber_nwa.emit(nf)
                        logtxt = f"Number::{num} => No media sent"
                        self.nwa.emit(f"{num}")
                
                # Delay before processing next number
                time.sleep(randint(self.sleepMin, self.sleepMax))
                
            except Exception as e:
                logtxt = f"Error processing number {num}: {str(e)}"
                log.exception(f"Error in SendCombined for {num}")
                nf += 1
                self.lcdNumber_nwa.emit(nf)
                self.nwa.emit(f"{num}")
                continue
            finally:
                i += 1
                self.lcdNumber_reviewed.emit(i)
                self.LogBox.emit(logtxt)
        
        log.debug("Combined media send completed")
        self.EndWork.emit("-- Send Combined Media completed --")
        self.stop()
        self.isRunning = False

    def addAcc(self):
        """
        Add a new WhatsApp account to the saved accounts list.
        Saves the browser session data for future use.
        """
        try:
            log.debug("Add Account")
            if self.remember:
                if self.path == '':
                    cacheName = str(random.randint(1, 9999999))
                    self.path = cacheName
                self.save_profile(self.get_active_session(),
                                  f"./temp/cache/{self.path}")
                log.debug('File saved.')
            log.debug("thread:", self.counter_start)
            self.EndWork.emit("-- Add Account completed --")
            self.isRunning = False
        except:
            log.exception("Add Account ->:")

    def run(self):
        """
        Main thread execution method that routes to the appropriate operation based on step parameter.
        
        Steps:
        - 'A': Analyze numbers (check if they have WhatsApp)
        - 'M': Send text messages
        - 'I': Send images
        - 'C': Send combined media (text + image + video)
        - 'Add': Add new account
        """
        while self.isRunning == True:
            if self.step == 'A':
                self.ANALYZ()
            elif self.step == 'M':
                self.SendTEXT()
            elif self.step == 'I':
                self.SendIMG()
            elif self.step == 'C':
                self.SendCombined()
            elif self.step == 'Add':
                self.addAcc()

    def stop(self):
        self.isRunning = False
        log.debug('stopping thread...')
        try:
            self.__driver.quit()
        except:
            pass
        # self.terminate()

    def __init_browser(self):
        if self.__browser_choice == CHROME:
            self.__browser_options = webdriver.ChromeOptions()

            if self.__platform == 'windows':
                self.__browser_user_dir = os.path.join(os.environ['USERPROFILE'],
                                                       'Appdata', 'Local', 'Google', 'Chrome', 'User Data')
            elif self.__platform == 'linux':
                self.__browser_user_dir = os.path.join(
                    os.environ['HOME'], '.config', 'google-chrome')

        elif self.__browser_choice == FIREFOX:
            self.__browser_options = webdriver.FirefoxOptions()

            if self.__platform == 'windows':
                self.__browser_user_dir = os.path.join(
                    os.environ['APPDATA'], 'Mozilla', 'Firefox', 'Profiles')
                self.__browser_profile_list = os.listdir(
                    self.__browser_user_dir)
            elif self.__platform == 'linux':
                self.__browser_user_dir = os.path.join(
                    os.environ['HOME'], '.mozilla', 'firefox')

        self.__browser_options.headless = True
        self.__refresh_profile_list()

    def __refresh_profile_list(self):
        if self.__browser_choice == CHROME:
            self.__browser_profile_list = ['']
            for profile_dir in os.listdir(self.__browser_user_dir):
                if 'profile' in profile_dir.lower():
                    if profile_dir != 'System Profile':
                        self.__browser_profile_list.append(profile_dir)
        elif self.__browser_choice == FIREFOX:
            # TODO: consider reading out the profiles.ini
            self.__browser_profile_list = []
            for profile_dir in os.listdir(self.__browser_user_dir):
                if not profile_dir.endswith('.default'):
                    if os.path.isdir(os.path.join(self.__browser_user_dir, profile_dir)):
                        self.__browser_profile_list.append(profile_dir)

    def __get_indexed_db(self):
        self.__driver.execute_script('window.waScript = {};'
                                     'window.waScript.waSession = undefined;'
                                     'function getAllObjects() {'
                                     'window.waScript.dbName = "wawc";'
                                     'window.waScript.osName = "user";'
                                     'window.waScript.db = undefined;'
                                     'window.waScript.transaction = undefined;'
                                     'window.waScript.objectStore = undefined;'
                                     'window.waScript.getAllRequest = undefined;'
                                     'window.waScript.request = indexedDB.open(window.waScript.dbName);'
                                     'window.waScript.request.onsuccess = function(event) {'
                                     'window.waScript.db = event.target.result;'
                                     'window.waScript.transaction = window.waScript.db.transaction('
                                     'window.waScript.osName);'
                                     'window.waScript.objectStore = window.waScript.transaction.objectStore('
                                     'window.waScript.osName);'
                                     'window.waScript.getAllRequest = window.waScript.objectStore.getAll();'
                                     'window.waScript.getAllRequest.onsuccess = function(getAllEvent) {'
                                     'window.waScript.waSession = getAllEvent.target.result;'
                                     '};'
                                     '};'
                                     '}'
                                     'getAllObjects();')
        while not self.__driver.execute_script('return window.waScript.waSession != undefined;'):
            time.sleep(1)
        wa_session_list = self.__driver.execute_script(
            'return window.waScript.waSession;')
        return wa_session_list

    def __get_profile_storage(self, profile_name=None):
        self.__refresh_profile_list()

        if profile_name is not None and profile_name not in self.__browser_profile_list:
            raise ValueError(
                'The specified profile_name was not found. Make sure the name is correct.')

        if profile_name is None:
            self.__start_visible_session()
        else:
            self.__start_invisible_session(profile_name)

        indexed_db = self.__get_indexed_db()

        self.__driver.quit()

        return indexed_db

    def __start_session(self, options, profile_name=None, wait_for_login=True):
        if profile_name is None:
            if self.__browser_choice == CHROME:
                self.__driver = webdriver.Chrome(options=options, service_args=["hide_console", ], service=self.service)
                self.__driver.set_window_position(0, 0)
                self.__driver.set_window_size(670, 800)
            elif self.__browser_choice == FIREFOX:
                self.__driver = webdriver.Firefox(options=options)

            self.__driver.get(self.__URL)

            if wait_for_login:
                verified_wa_profile_list = False
                while not verified_wa_profile_list:
                    time.sleep(1)
                    verified_wa_profile_list = False
                    for object_store_obj in self.__get_indexed_db():
                        if 'WASecretBundle' in object_store_obj['key']:
                            verified_wa_profile_list = True
                            break
        else:
            if self.__browser_choice == CHROME:
                options.add_argument(
                    'user-data-dir=%s' % os.path.join(self.__browser_user_dir, profile_name))
                self.__driver = webdriver.Chrome(options=options, service_args=["hide_console", ], service=self.service)
            elif self.__browser_choice == FIREFOX:
                fire_profile = webdriver.FirefoxProfile(
                    os.path.join(self.__browser_user_dir, profile_name))
                self.__driver = webdriver.Firefox(
                    fire_profile, options=options)

            self.__driver.get(self.__URL)

    def __start_visible_session(self, profile_name=None, wait_for_login=True):
        options = self.__browser_options
        options.headless = False
        self.__refresh_profile_list()

        if profile_name is not None and profile_name not in self.__browser_profile_list:
            raise ValueError(
                'The specified profile_name was not found. Make sure the name is correct.')

        self.__start_session(options, profile_name, wait_for_login)

    def __start_invisible_session(self, profile_name=None):
        self.__refresh_profile_list()
        if profile_name is not None and profile_name not in self.__browser_profile_list:
            raise ValueError(
                'The specified profile_name was not found. Make sure the name is correct.')

        self.__start_session(self.__browser_options, profile_name)

    def set_browser(self, browser):
        if type(browser) == str:
            if browser.lower() == 'chrome':
                self.__browser_choice = CHROME
            elif browser.lower() == 'firefox':
                self.__browser_choice = FIREFOX
            else:
                raise ValueError(
                    'The specified browser is invalid. Try to use "chrome" or "firefox" instead.')
        else:
            if browser == CHROME:
                pass
            elif browser == FIREFOX:
                pass
            else:
                raise ValueError(
                    'Browser type invalid. Try to use WaWebSession.CHROME or WaWebSession.FIREFOX instead.')

            self.__browser_choice = browser

    def get_active_session(self, use_profile=None):
        profile_storage_dict = {}
        use_profile_list = []
        self.__refresh_profile_list()

        if use_profile and use_profile not in self.__browser_profile_list:
            raise ValueError('Profile does not exist: %s', use_profile)
        elif use_profile is None:
            return self.__get_profile_storage()
        elif use_profile and use_profile in self.__browser_profile_list:
            use_profile_list.append(use_profile)
        elif type(use_profile) == list:
            use_profile_list.extend(self.__browser_profile_list)
        else:
            raise ValueError(
                "Invalid profile provided. Make sure you provided a list of profiles or a profile name.")

        for profile in use_profile_list:
            profile_storage_dict[profile] = self.__get_profile_storage(profile)

        return profile_storage_dict

    def create_new_session(self):
        return self.__get_profile_storage()

    def access_by_obj(self, wa_profile_list):
        verified_wa_profile_list = False
        for object_store_obj in wa_profile_list:
            if 'WASecretBundle' in object_store_obj['key']:
                verified_wa_profile_list = True
                break

        if not verified_wa_profile_list:
            raise ValueError(
                'This is not a valid profile list. Make sure you only pass one session to this method.')

        self.__start_visible_session(wait_for_login=False)
        self.__driver.execute_script('window.waScript = {};'
                                     'window.waScript.insertDone = 0;'
                                     'window.waScript.jsonObj = undefined;'
                                     'window.waScript.setAllObjects = function (_jsonObj) {'
                                     'window.waScript.jsonObj = _jsonObj;'
                                     'window.waScript.dbName = "wawc";'
                                     'window.waScript.osName = "user";'
                                     'window.waScript.db;'
                                     'window.waScript.transaction;'
                                     'window.waScript.objectStore;'
                                     'window.waScript.clearRequest;'
                                     'window.waScript.addRequest;'
                                     'window.waScript.request = indexedDB.open(window.waScript.dbName);'
                                     'window.waScript.request.onsuccess = function(event) {'
                                     'window.waScript.db = event.target.result;'
                                     'window.waScript.transaction = window.waScript.db.transaction('
                                     'window.waScript.osName, "readwrite");'
                                     'window.waScript.objectStore = window.waScript.transaction.objectStore('
                                     'window.waScript.osName);'
                                     'window.waScript.clearRequest = window.waScript.objectStore.clear();'
                                     'window.waScript.clearRequest.onsuccess = function(clearEvent) {'
                                     'for (var i=0; i<window.waScript.jsonObj.length; i++) {'
                                     'window.waScript.addRequest = window.waScript.objectStore.add('
                                     'window.waScript.jsonObj[i]);'
                                     'window.waScript.addRequest.onsuccess = function(addEvent) {'
                                     'window.waScript.insertDone++;'
                                     '};'
                                     '}'
                                     '};'
                                     '};'
                                     '}')
        self.__driver.execute_script(
            'window.waScript.setAllObjects(arguments[0]);', wa_profile_list)

        while not self.__driver.execute_script(
                'return (window.waScript.insertDone == window.waScript.jsonObj.length);'):
            time.sleep(1)

        self.__driver.refresh()

        # while True:
        #     try:
        #         _ = self.__driver.window_handles
        #         time.sleep(1)
        #     except WebDriverException:
        #         break

    def access_by_file(self, profile_file):
        profile_file = os.path.normpath(profile_file)

        if os.path.isfile(profile_file):
            with open(profile_file, 'r') as file:
                wa_profile_list = json.load(file)

            verified_wa_profile_list = False
            for object_store_obj in wa_profile_list:
                if 'WASecretBundle' in object_store_obj['key']:
                    verified_wa_profile_list = True
                    break
            if verified_wa_profile_list:
                self.access_by_obj(wa_profile_list)
            else:
                raise ValueError('There might be multiple profiles stored in this file.'
                                 ' Make sure you only pass one WaSession file to this method.')
        else:
            raise FileNotFoundError(
                'Make sure you pass a valid WaSession file to this method.')

    def save_profile(self, wa_profile_list, file_path):
        file_path = os.path.normpath(file_path)

        verified_wa_profile_list = False
        for object_store_obj in wa_profile_list:
            if 'key' in object_store_obj:
                if 'WASecretBundle' in object_store_obj['key']:
                    verified_wa_profile_list = True
                    break
        if verified_wa_profile_list:
            with open(file_path, 'w') as file:
                json.dump(wa_profile_list, file, indent=4)
        else:
            saved_profiles = 0
            for profile_name in wa_profile_list.keys():
                profile_storage = wa_profile_list[profile_name]
                verified_wa_profile_list = False
                for object_store_obj in profile_storage:
                    if 'key' in object_store_obj:
                        if 'WASecretBundle' in object_store_obj['key']:
                            verified_wa_profile_list = True
                            break
                if verified_wa_profile_list:
                    single_profile_name = os.path.basename(
                        file_path) + '-' + profile_name
                    self.save_profile(profile_storage, os.path.join(
                        os.path.dirname(file_path), single_profile_name))
                    saved_profiles += 1
            if saved_profiles > 0:
                pass
            else:
                raise ValueError(
                    'Could not find any profiles in the list. Make sure to specified file path is correct.')
