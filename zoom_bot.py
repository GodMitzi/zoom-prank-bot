"""
Zoom Prank Bot - Browser automation to join Zoom meetings with stealth
Uses undetected-chromedriver to avoid bot detection
"""
import re
import time
import random
import os
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
import undetected_chromedriver as uc


def extract_meeting_id(zoom_link: str) -> str | None:
    """Extract Zoom meeting ID from various link formats."""
    if not zoom_link or not zoom_link.strip():
        return None
    # Match: zoom.us/j/1234567890, zoom.us/wc/1234567890/join, zoom.xxx.us/j/1234567890
    patterns = [
        r'zoom\.(?:us|com)/j/(\d{9,11})',
        r'zoom\.(?:us|com)/wc/(\d{9,11})/join',
        r'[\w.-]*zoom\.(?:us|com)/j/(\d{9,11})',
        r'/(\d{9,11})\?',
        r'(\d{9,11})',
    ]
    for pattern in patterns:
        match = re.search(pattern, zoom_link, re.IGNORECASE)
        if match:
            return match.group(1)
    return None


def get_zoom_web_url(meeting_id: str) -> str:
    """Get the Zoom web client URL for joining."""
    return f"https://zoom.us/wc/{meeting_id}/join"


class ZoomBot:
    def __init__(self):
        self.driver = None
        self.connected = False
        self.profile_image_path = None

    def _create_stealth_driver(self, profile_image_path: str | None = None) -> webdriver.Chrome:
        """Create Chrome driver with stealth and anti-detection options."""
        options = uc.ChromeOptions()
        
        # Anti-detection: disable automation flags
        options.add_argument("--disable-blink-features=AutomationControlled")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-gpu")
        options.add_argument("--window-size=1280,900")
        options.add_argument("--disable-infobars")
        options.add_argument("--disable-extensions")
        options.add_argument("--lang=en-US,en")
        
        # Random viewport for fingerprint variation
        widths = [1366, 1440, 1536, 1920]
        heights = [768, 900, 864, 1080]
        w, h = random.choice(widths), random.choice(heights)
        options.add_argument(f"--window-size={w},{h}")
        
        # Create undetected Chrome - use version_main to match your Chrome version
        driver = uc.Chrome(options=options, use_subprocess=True, version_main=145)
        
        # Additional stealth: override navigator.webdriver
        driver.execute_cdp_cmd("Page.addScriptToEvaluateOnNewDocument", {
            "source": """
                Object.defineProperty(navigator, 'webdriver', {
                    get: () => undefined
                });
            """
        })
        
        self.profile_image_path = profile_image_path
        return driver

    def join_meeting(
        self,
        zoom_link: str,
        display_name: str,
        profile_image_path: str | None = None,
    ) -> tuple[bool, str]:
        """
        Join a Zoom meeting. Returns (success, message).
        """
        meeting_id = extract_meeting_id(zoom_link)
        if not meeting_id:
            return False, "Invalid Zoom link. Please paste a valid Zoom meeting URL."

        display_name = (display_name or "Guest").strip() or "Guest"

        try:
            # Human-like delay before starting
            time.sleep(random.uniform(1.0, 2.5))
            
            self.driver = self._create_stealth_driver(profile_image_path)
            self.driver.maximize_window()
            
            # Human-like behavior: slight delay
            time.sleep(random.uniform(0.5, 1.2))
            
            zoom_url = get_zoom_web_url(meeting_id)
            self.driver.get(zoom_url)
            
            # Wait for page to load - Zoom has various possible layouts
            time.sleep(random.uniform(3, 5))
            
            # Try to find and fill the name input
            name_selectors = [
                "input[name='inputname']",
                "input#inputname",
                "#inputname",
                "input.join-form__input",
                "input[data-testid='input-name']",
                "input[type='text']",
            ]
            
            name_input = None
            for selector in name_selectors:
                try:
                    name_input = WebDriverWait(self.driver, 8).until(
                        EC.presence_of_element_located((By.CSS_SELECTOR, selector))
                    )
                    if name_input and name_input.is_displayed():
                        break
                except Exception:
                    continue
            
            if not name_input:
                return False, "Could not find name input. Zoom may have changed their page layout."
            
            # Human-like typing: type character by character with small delays
            name_input.click()
            time.sleep(random.uniform(0.2, 0.5))
            name_input.clear()
            for char in display_name:
                name_input.send_keys(char)
                time.sleep(random.uniform(0.05, 0.15))
            
            time.sleep(random.uniform(0.3, 0.8))
            
            # Find and click Join button
            join_selectors = [
                ("css", "button[type='submit']"),
                ("css", "button.join-form__submit"),
                ("css", "button[data-testid='join-button']"),
                ("css", "a[class*='join']"),
                ("xpath", "//button[contains(translate(., 'JOIN', 'join'), 'join')]"),
                ("xpath", "//a[contains(translate(., 'JOIN', 'join'), 'join')]"),
                ("xpath", "//span[contains(translate(., 'JOIN', 'join'), 'join')]/ancestor::button"),
            ]
            
            join_clicked = False
            for sel_type, selector in join_selectors:
                try:
                    if sel_type == "xpath":
                        elem = self.driver.find_element(By.XPATH, selector)
                    else:
                        elem = self.driver.find_element(By.CSS_SELECTOR, selector)
                    if elem and elem.is_displayed():
                        time.sleep(random.uniform(0.5, 1.0))
                        elem.click()
                        join_clicked = True
                        break
                except Exception:
                    continue
            
            if not join_clicked:
                return False, "Could not find Join button. You may need to enter a passcode manually."
            
            # Wait for meeting to load
            time.sleep(random.uniform(5, 8))
            
            # If there's a "Join with Computer Audio" or similar
            audio_selectors = [
                ("xpath", "//button[contains(translate(., 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'join with')]"),
                ("xpath", "//span[contains(translate(., 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'join with')]/ancestor::button"),
                ("css", "button[data-testid='join-audio-button']"),
                ("css", "a[class*='join-audio']"),
            ]
            
            for sel_type, selector in audio_selectors:
                try:
                    if sel_type == "xpath":
                        elem = self.driver.find_element(By.XPATH, selector)
                    else:
                        elem = self.driver.find_element(By.CSS_SELECTOR, selector)
                    if elem and elem.is_displayed():
                        time.sleep(random.uniform(1, 2))
                        elem.click()
                        time.sleep(2)
                        break
                except Exception:
                    continue
            
            self.connected = True
            return True, "Successfully joined the meeting!"
            
        except Exception as e:
            if self.driver:
                try:
                    self.driver.quit()
                except Exception:
                    pass
                self.driver = None
            return False, str(e)

    def leave_meeting(self) -> tuple[bool, str]:
        """Leave the Zoom meeting and close the browser."""
        try:
            if self.driver:
                self.driver.quit()
                self.driver = None
            self.connected = False
            return True, "Left the meeting successfully."
        except Exception as e:
            self.connected = False
            self.driver = None
            return True, f"Closed (with warning: {e})"

    def is_connected(self) -> bool:
        return self.connected and self.driver is not None


# Global bot instance
bot_instance = ZoomBot()
