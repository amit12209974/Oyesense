"""
Intelligent Browser Testing Agent
Designed for semi-autonomous website testing with AI-powered decision making
"""

import os
import time
import base64
from typing import Dict, List, Optional, Tuple
from dataclasses import dataclass
from datetime import datetime

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import TimeoutException, NoSuchElementException, WebDriverException
from webdriver_manager.chrome import ChromeDriverManager

import google.generativeai as genai
from dotenv import load_dotenv


@dataclass
class Observation:
    """Represents a single observation made by the agent"""
    timestamp: str
    action: str
    observation: str
    screenshot_path: Optional[str] = None
    severity: str = "info"  # info, warning, error
    

@dataclass
class Insight:
    """Represents an insight or finding from the agent"""
    category: str  # UX, Error, Performance, Validation, etc.
    description: str
    severity: str  # low, medium, high
    evidence: List[str]


class IntelligentBrowserAgent:
    """
    Semi-autonomous browser agent that can:
    - Observe browser state
    - Make decisions at runtime
    - Detect issues and generate insights
    """
    
    def __init__(self, api_key: str, headless: bool = False):
        """Initialize the agent with AI capabilities"""
        self.api_key = api_key
        genai.configure(api_key=api_key)
        # Use the latest model names
        self.model = genai.GenerativeModel('gemini-1.5-flash')
        self.vision_model = genai.GenerativeModel('gemini-1.5-flash')
        
        self.driver = None
        self.headless = headless
        self.observations: List[Observation] = []
        self.insights: List[Insight] = []
        
        # Create screenshots directory
        os.makedirs("screenshots", exist_ok=True)
    
    def start_browser(self):
        """Initialize the browser"""
        options = Options()
        if self.headless:
            options.add_argument('--headless')
        options.add_argument('--no-sandbox')
        options.add_argument('--disable-dev-shm-usage')
        options.add_argument('--window-size=1920,1080')
        
        # Install ChromeDriver with proper path handling
        try:
            driver_path = ChromeDriverManager().install()
            # Fix for arm64 Mac - ensure we're using the actual chromedriver binary
            if 'chromedriver-mac-arm64' in driver_path and not driver_path.endswith('chromedriver'):
                import glob
                # Find the actual chromedriver executable
                base_path = driver_path.rsplit('/', 1)[0]
                chromedriver_files = glob.glob(f"{base_path}/**/chromedriver", recursive=True)
                if chromedriver_files:
                    driver_path = chromedriver_files[0]
            
            service = Service(driver_path)
            self.driver = webdriver.Chrome(service=service, options=options)
            self.driver.implicitly_wait(3)
        except Exception as e:
            # Fallback: try without service (uses system chromedriver)
            try:
                self.driver = webdriver.Chrome(options=options)
                self.driver.implicitly_wait(3)
            except Exception as fallback_error:
                raise Exception(f"Failed to start Chrome: {str(e)}. Fallback also failed: {str(fallback_error)}")
    
    def stop_browser(self):
        """Close the browser"""
        if self.driver:
            self.driver.quit()
            self.driver = None
    
    def take_screenshot(self, name: str = "screenshot") -> str:
        """Take a screenshot and return the path"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"screenshots/{name}_{timestamp}.png"
        self.driver.save_screenshot(filename)
        return filename
    
    def observe_page(self) -> Dict[str, any]:
        """
        Observe the current page state
        Returns comprehensive information about the page
        """
        observations = {
            "url": self.driver.current_url,
            "title": self.driver.title,
            "page_source_length": len(self.driver.page_source),
            "visible_text": self.driver.find_element(By.TAG_NAME, "body").text[:500],
        }
        
        # Check for common issues
        try:
            # Broken images
            images = self.driver.find_elements(By.TAG_NAME, "img")
            broken_images = []
            for img in images[:10]:  # Check first 10 images
                if img.get_attribute("naturalWidth") == "0":
                    broken_images.append(img.get_attribute("src"))
            observations["broken_images"] = broken_images
        except:
            observations["broken_images"] = []
        
        # Check for error messages
        try:
            error_indicators = self.driver.find_elements(By.XPATH, 
                "//*[contains(@class, 'error') or contains(@class, 'alert') or contains(@class, 'danger')]")
            observations["error_elements"] = len(error_indicators)
        except:
            observations["error_elements"] = 0
        
        # Check for forms
        try:
            forms = self.driver.find_elements(By.TAG_NAME, "form")
            observations["form_count"] = len(forms)
        except:
            observations["form_count"] = 0
        
        # Check for buttons/links
        try:
            buttons = self.driver.find_elements(By.TAG_NAME, "button")
            links = self.driver.find_elements(By.TAG_NAME, "a")
            observations["interactive_elements"] = len(buttons) + len(links)
        except:
            observations["interactive_elements"] = 0
        
        return observations
    
    def log_observation(self, action: str, observation: str, severity: str = "info", take_screenshot: bool = True):
        """Log an observation with optional screenshot"""
        screenshot_path = None
        if take_screenshot and self.driver:
            screenshot_path = self.take_screenshot(action.replace(" ", "_"))
        
        obs = Observation(
            timestamp=datetime.now().isoformat(),
            action=action,
            observation=observation,
            screenshot_path=screenshot_path,
            severity=severity
        )
        self.observations.append(obs)
    
    def ask_ai_decision(self, context: str, question: str) -> str:
        """
        Ask the AI to make a decision based on current context
        This is where the intelligence happens
        """
        prompt = f"""
You are an intelligent browser testing agent. Based on the following context, make a decision.

Context:
{context}

Question:
{question}

Provide a clear, concise decision with reasoning. Format your response as:
DECISION: [your decision]
REASONING: [why you made this decision]
"""
        
        try:
            response = self.model.generate_content(prompt)
            return response.text
        except Exception as e:
            return f"Error getting AI decision: {str(e)}"
    
    def analyze_page_with_vision(self, screenshot_path: str, question: str) -> str:
        """Use vision model to analyze screenshot"""
        try:
            with open(screenshot_path, 'rb') as f:
                image_data = f.read()
            
            image_parts = [
                {
                    "mime_type": "image/png",
                    "data": base64.b64encode(image_data).decode()
                }
            ]
            
            prompt = f"""
Analyze this webpage screenshot as a testing agent. 

Question: {question}

Look for:
- UX issues (confusing layout, poor contrast, unclear buttons)
- Errors or warnings
- Broken elements
- Accessibility concerns
- Navigation problems

Provide specific, actionable observations.
"""
            
            response = self.vision_model.generate_content([prompt, {"mime_type": "image/png", "data": image_data}])
            return response.text
        except Exception as e:
            return f"Error analyzing image: {str(e)}"
    
    def find_elements_intelligently(self, description: str) -> List:
        """
        Use AI to help find elements based on natural language description
        """
        page_obs = self.observe_page()
        
        # Get visible text and structure
        body_text = page_obs.get("visible_text", "")
        
        prompt = f"""
Based on this page content, suggest XPath or CSS selectors to find: "{description}"

Page text (first 500 chars):
{body_text}

Provide 3 different selector strategies in order of likelihood to work:
1. 
2. 
3. 
"""
        
        try:
            response = self.model.generate_content(prompt)
            # This is a simplified version - in production, you'd parse the response
            # and try each selector
            return []
        except:
            return []
    
    def decide_next_action(self, current_state: Dict, goal: str) -> str:
        """
        AI decides what to do next based on current state and goal
        This is the core of autonomous behavior
        """
        context = f"""
Current Page State:
- URL: {current_state.get('url')}
- Title: {current_state.get('title')}
- Visible text preview: {current_state.get('visible_text', '')[:300]}
- Forms: {current_state.get('form_count', 0)}
- Interactive elements: {current_state.get('interactive_elements', 0)}
- Broken images: {len(current_state.get('broken_images', []))}
- Error indicators: {current_state.get('error_elements', 0)}

Goal: {goal}
"""
        
        question = """
What should the agent do next? Choose from:
1. Search for a product
2. Click a link or button
3. Fill a form
4. Navigate to a different section
5. Analyze current page for issues
6. Complete the task

Provide the action number and specific details (like what to search for, which button to click, etc.)
"""
        
        return self.ask_ai_decision(context, question)
    
    def generate_insights(self) -> List[Insight]:
        """
        Analyze all observations and generate insights using AI
        """
        if not self.observations:
            return []
        
        # Compile observations
        obs_summary = "\n".join([
            f"[{obs.timestamp}] {obs.action}: {obs.observation} (severity: {obs.severity})"
            for obs in self.observations
        ])
        
        prompt = f"""
Analyze these observations from a browser testing session and generate insights.

Observations:
{obs_summary}

Identify:
1. UX Issues - confusing interfaces, poor user experience
2. Errors - broken functionality, validation issues
3. Performance - slow loads, timeouts
4. Inconsistencies - unexpected behavior
5. Accessibility - potential accessibility problems

For each issue found, provide:
- Category
- Description
- Severity (low/medium/high)
- Evidence from observations

Format as:
CATEGORY: [category]
DESCRIPTION: [description]
SEVERITY: [severity]
EVIDENCE: [list of relevant observation timestamps]
---
"""
        
        try:
            response = self.model.generate_content(prompt)
            insights_text = response.text
            
            # Parse the response (simplified - in production use better parsing)
            insights = []
            sections = insights_text.split('---')
            
            for section in sections:
                if 'CATEGORY:' in section:
                    lines = section.strip().split('\n')
                    category = ""
                    description = ""
                    severity = "medium"
                    evidence = []
                    
                    for line in lines:
                        if line.startswith('CATEGORY:'):
                            category = line.replace('CATEGORY:', '').strip()
                        elif line.startswith('DESCRIPTION:'):
                            description = line.replace('DESCRIPTION:', '').strip()
                        elif line.startswith('SEVERITY:'):
                            severity = line.replace('SEVERITY:', '').strip().lower()
                        elif line.startswith('EVIDENCE:'):
                            evidence.append(line.replace('EVIDENCE:', '').strip())
                    
                    if category and description:
                        insights.append(Insight(
                            category=category,
                            description=description,
                            severity=severity,
                            evidence=evidence
                        ))
            
            self.insights = insights
            return insights
            
        except Exception as e:
            print(f"Error generating insights: {e}")
            return []
    
    def safe_click(self, element) -> bool:
        """Safely click an element with error handling"""
        try:
            element.click()
            return True
        except Exception as e:
            self.log_observation("click_failed", f"Failed to click element: {str(e)}", "error")
            return False
    
    def safe_send_keys(self, element, text: str) -> bool:
        """Safely send keys to an element"""
        try:
            element.clear()
            element.send_keys(text)
            return True
        except Exception as e:
            self.log_observation("input_failed", f"Failed to input text: {str(e)}", "error")
            return False
    
    def wait_for_element(self, by: By, value: str, timeout: int = 10):
        """Wait for element with timeout"""
        try:
            element = WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located((by, value))
            )
            return element
        except TimeoutException:
            self.log_observation("element_timeout", 
                f"Timeout waiting for element: {value}", "warning")
            return None
