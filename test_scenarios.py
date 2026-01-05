"""
Test scenarios for different websites
Includes both scripted (hardcoded) and intelligent (AI-driven) tests
"""

import time
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from agent import IntelligentBrowserAgent


class ScriptedTests:
    """Traditional scripted tests - hardcoded flows"""
    
    @staticmethod
    def test_opencart_search_and_cart(agent: IntelligentBrowserAgent):
        """
        Scripted test: Search for product and add to cart on OpenCart
        """
        agent.start_browser()
        
        try:
            # Step 1: Navigate to site
            agent.driver.get("https://demo.opencart.com/")
            time.sleep(4)
            agent.log_observation("navigate", "Opened OpenCart demo site - Homepage loaded", take_screenshot=True)
            time.sleep(1)
            
            # Step 2: Search for a product
            search_box = agent.wait_for_element(By.NAME, "search")
            if search_box:
                agent.safe_send_keys(search_box, "MacBook")
                search_box.send_keys(Keys.RETURN)
                agent.log_observation("search", "Searched for 'MacBook'")
                time.sleep(4)
            
            # Step 3: Check search results
            page_obs = agent.observe_page()
            if "MacBook" in page_obs["visible_text"]:
                agent.log_observation("search_result", "MacBook found in search results", "info")
            else:
                agent.log_observation("search_result", "MacBook NOT found in results", "warning")
            
            # Step 4: Click first product
            try:
                product_link = agent.driver.find_element(By.XPATH, 
                    "//h4/a[contains(text(), 'MacBook')]")
                agent.safe_click(product_link)
                agent.log_observation("product_click", "Clicked on MacBook product")
                time.sleep(4)
            except:
                agent.log_observation("product_click", "Could not find MacBook product link", "error")
            
            # Step 5: Add to cart
            try:
                add_to_cart = agent.driver.find_element(By.ID, "button-cart")
                agent.safe_click(add_to_cart)
                agent.log_observation("add_to_cart", "Clicked Add to Cart button")
                time.sleep(2)
                
                # Check for success message
                page_text = agent.driver.find_element(By.TAG_NAME, "body").text
                if "Success" in page_text or "added to" in page_text.lower():
                    agent.log_observation("cart_success", "Product added to cart successfully", "info")
                else:
                    agent.log_observation("cart_success", "No clear success message shown", "warning")
                    
            except Exception as e:
                agent.log_observation("add_to_cart", f"Failed to add to cart: {str(e)}", "error")
            
            # Step 6: View cart
            try:
                cart_button = agent.driver.find_element(By.XPATH, 
                    "//button[@data-bs-toggle='dropdown']//i[@class='fa-solid fa-cart-shopping']/..")
                agent.safe_click(cart_button)
                time.sleep(1)
                agent.log_observation("view_cart", "Opened cart dropdown")
            except Exception as e:
                agent.log_observation("view_cart", f"Could not open cart: {str(e)}", "warning")
            
        finally:
            agent.stop_browser()
    
    @staticmethod
    def test_the_internet_login(agent: IntelligentBrowserAgent):
        """
        Scripted test: Test login functionality with valid and invalid credentials
        """
        agent.start_browser()
        
        try:
            # Navigate to login page
            agent.driver.get("https://the-internet.herokuapp.com/login")
            time.sleep(4)
            agent.log_observation("navigate", "Opened login page - The Internet test site", take_screenshot=True)
            time.sleep(1)
            
            # Test 1: Invalid credentials
            username = agent.wait_for_element(By.ID, "username")
            password = agent.driver.find_element(By.ID, "password")
            
            agent.safe_send_keys(username, "wronguser")
            agent.safe_send_keys(password, "wrongpass")
            
            login_button = agent.driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
            agent.safe_click(login_button)
            
            time.sleep(1)
            page_text = agent.driver.find_element(By.TAG_NAME, "body").text
            
            if "invalid" in page_text.lower() or "incorrect" in page_text.lower():
                agent.log_observation("invalid_login", "Error message shown for invalid credentials", "info")
            else:
                agent.log_observation("invalid_login", "No error message for invalid login", "warning")
            
            # Test 2: Valid credentials
            username = agent.driver.find_element(By.ID, "username")
            password = agent.driver.find_element(By.ID, "password")
            
            agent.safe_send_keys(username, "tomsmith")
            agent.safe_send_keys(password, "SuperSecretPassword!")
            
            login_button = agent.driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
            agent.safe_click(login_button)
            
            time.sleep(1)
            
            if "secure" in agent.driver.current_url:
                agent.log_observation("valid_login", "Successfully logged in - redirected to secure area", "info")
            else:
                agent.log_observation("valid_login", "Login may have failed - not on secure page", "error")
            
            # Check for success message
            try:
                flash = agent.driver.find_element(By.ID, "flash")
                if "success" in flash.text.lower():
                    agent.log_observation("login_feedback", "Success message displayed", "info")
            except:
                pass
                
        finally:
            agent.stop_browser()
    
    @staticmethod
    def test_automation_exercise_signup(agent: IntelligentBrowserAgent):
        """
        Scripted test: Test signup flow
        """
        agent.start_browser()
        
        try:
            agent.driver.get("https://automationexercise.com/")
            time.sleep(4)
            agent.log_observation("navigate", "Opened Automation Exercise site - Homepage loaded", take_screenshot=True)
            time.sleep(1)
            
            # Navigate to signup
            try:
                signup_link = agent.driver.find_element(By.XPATH, "//a[@href='/login']")
                agent.safe_click(signup_link)
                agent.log_observation("signup_nav", "Clicked signup/login link")
                time.sleep(2)
            except Exception as e:
                agent.log_observation("signup_nav", f"Could not find signup link: {e}", "error")
                return
            
            # Check if signup form is visible
            page_obs = agent.observe_page()
            if page_obs["form_count"] > 0:
                agent.log_observation("signup_form", f"Found {page_obs['form_count']} form(s) on page", "info")
            else:
                agent.log_observation("signup_form", "No forms found on signup page", "warning")
            
            # Try to fill signup form
            try:
                name_field = agent.driver.find_element(By.CSS_SELECTOR, "[data-qa='signup-name']")
                email_field = agent.driver.find_element(By.CSS_SELECTOR, "[data-qa='signup-email']")
                
                timestamp = int(time.time())
                agent.safe_send_keys(name_field, "Test User")
                agent.safe_send_keys(email_field, f"testuser{timestamp}@example.com")
                
                signup_button = agent.driver.find_element(By.CSS_SELECTOR, "[data-qa='signup-button']")
                agent.safe_click(signup_button)
                
                time.sleep(2)
                agent.log_observation("signup_attempt", "Submitted signup form")
                
                # Check what happened
                current_url = agent.driver.current_url
                if "signup" in current_url:
                    agent.log_observation("signup_result", "Redirected to full signup page", "info")
                else:
                    agent.log_observation("signup_result", f"Unexpected URL after signup: {current_url}", "warning")
                    
            except Exception as e:
                agent.log_observation("signup_fill", f"Error filling signup form: {e}", "error")
                
        finally:
            agent.stop_browser()


class IntelligentTests:
    """AI-driven tests that make decisions at runtime"""
    
    @staticmethod
    def explore_website_intelligently(agent: IntelligentBrowserAgent, url: str, goal: str):
        """
        Intelligent exploration: Agent decides what to do based on observations
        """
        agent.start_browser()
        
        try:
            agent.driver.get(url)
            time.sleep(4)
            agent.log_observation("navigate", f"Opened {url} - Starting intelligent exploration", take_screenshot=True)
            time.sleep(1)
            
            # Initial observation
            state = agent.observe_page()
            
            # Ask AI what it sees and what to do
            decision = agent.decide_next_action(state, goal)
            agent.log_observation("ai_decision", f"AI Decision: {decision}")
            
            # Perform 3-5 intelligent actions
            for step in range(5):
                time.sleep(2)
                state = agent.observe_page()
                
                # AI decides next action
                decision = agent.decide_next_action(state, goal)
                agent.log_observation(f"step_{step+1}_decision", decision)
                
                # Try to execute the decision (simplified - would need better parsing)
                if "search" in decision.lower():
                    # Try to find and use search
                    try:
                        search_inputs = agent.driver.find_elements(By.CSS_SELECTOR, 
                            "input[type='search'], input[name*='search'], input[placeholder*='search' i]")
                        if search_inputs:
                            agent.safe_send_keys(search_inputs[0], "laptop")
                            search_inputs[0].send_keys(Keys.RETURN)
                            agent.log_observation(f"step_{step+1}_action", "Performed search")
                    except Exception as e:
                        agent.log_observation(f"step_{step+1}_action", f"Search failed: {e}", "error")
                
                elif "click" in decision.lower() or "button" in decision.lower():
                    # Try to click something interesting
                    try:
                        buttons = agent.driver.find_elements(By.TAG_NAME, "button")
                        links = agent.driver.find_elements(By.CSS_SELECTOR, "a[href]:not([href='#'])")
                        
                        if buttons:
                            agent.safe_click(buttons[0])
                            agent.log_observation(f"step_{step+1}_action", "Clicked first button")
                        elif links:
                            agent.safe_click(links[0])
                            agent.log_observation(f"step_{step+1}_action", "Clicked first link")
                    except Exception as e:
                        agent.log_observation(f"step_{step+1}_action", f"Click failed: {e}", "error")
                
                elif "analyze" in decision.lower() or "complete" in decision.lower():
                    # Analyze current page with vision
                    screenshot = agent.take_screenshot(f"analysis_step_{step+1}")
                    analysis = agent.analyze_page_with_vision(screenshot, 
                        "What issues or interesting observations can you make about this page?")
                    agent.log_observation(f"step_{step+1}_analysis", analysis)
                    break
            
        finally:
            agent.stop_browser()
    
    @staticmethod
    def test_ecommerce_flow_adaptive(agent: IntelligentBrowserAgent, url: str):
        """
        Adaptive e-commerce testing: Adjusts based on what it finds
        """
        agent.start_browser()
        
        try:
            agent.driver.get(url)
            time.sleep(4)
            agent.log_observation("navigate", f"Testing e-commerce site: {url} - Homepage loaded", take_screenshot=True)
            time.sleep(1)
            
            state = agent.observe_page()
            
            # Ask AI to analyze the homepage
            screenshot = agent.take_screenshot("homepage")
            homepage_analysis = agent.analyze_page_with_vision(screenshot,
                "Analyze this e-commerce homepage. What are the main features? Any issues?")
            agent.log_observation("homepage_analysis", homepage_analysis)
            
            # Look for search functionality
            search_elements = agent.driver.find_elements(By.CSS_SELECTOR,
                "input[type='search'], input[name*='search'], input[placeholder*='Search' i]")
            
            if search_elements:
                agent.log_observation("feature_detection", "Search functionality found", "info")
                
                # Use AI to decide what to search for
                context = f"E-commerce site with search. Page title: {state['title']}"
                search_decision = agent.ask_ai_decision(context, 
                    "What product should we search for to test this e-commerce site? Pick something likely to exist.")
                agent.log_observation("search_decision", search_decision)
                
                # Perform search
                try:
                    agent.safe_send_keys(search_elements[0], "laptop")
                    search_elements[0].send_keys(Keys.RETURN)
                    time.sleep(2)
                    
                    # Analyze results
                    results_screenshot = agent.take_screenshot("search_results")
                    results_analysis = agent.analyze_page_with_vision(results_screenshot,
                        "Analyze these search results. Are they relevant? Any UX issues?")
                    agent.log_observation("search_results_analysis", results_analysis)
                except Exception as e:
                    agent.log_observation("search_execution", f"Search failed: {e}", "error")
            else:
                agent.log_observation("feature_detection", "No search functionality found", "warning")
            
            # Look for navigation issues
            nav_elements = agent.driver.find_elements(By.CSS_SELECTOR, "nav, .navigation, .menu")
            agent.log_observation("navigation", f"Found {len(nav_elements)} navigation element(s)")
            
            # Check cart functionality
            cart_indicators = agent.driver.find_elements(By.XPATH,
                "//*[contains(@class, 'cart') or contains(@id, 'cart') or contains(text(), 'Cart')]")
            
            if cart_indicators:
                agent.log_observation("cart_detection", f"Found {len(cart_indicators)} cart-related elements")
                
                # Ask AI if we should try to interact with cart
                decision = agent.ask_ai_decision(
                    f"Found cart elements. Current URL: {agent.driver.current_url}",
                    "Should we try to click on the cart to see what happens?"
                )
                agent.log_observation("cart_decision", decision)
                
                if "yes" in decision.lower() and cart_indicators:
                    try:
                        agent.safe_click(cart_indicators[0])
                        time.sleep(2)
                        
                        cart_screenshot = agent.take_screenshot("cart_view")
                        cart_analysis = agent.analyze_page_with_vision(cart_screenshot,
                            "Analyze this cart page. Is it clear? Any issues?")
                        agent.log_observation("cart_analysis", cart_analysis)
                    except Exception as e:
                        agent.log_observation("cart_interaction", f"Cart interaction failed: {e}", "error")
            
        finally:
            agent.stop_browser()
    
    @staticmethod
    def test_form_validation_adaptive(agent: IntelligentBrowserAgent, url: str):
        """
        Intelligent form testing: Adapts to form structure
        """
        agent.start_browser()
        
        try:
            agent.driver.get(url)
            time.sleep(4)
            agent.log_observation("navigate", f"Testing forms on: {url} - Page loaded", take_screenshot=True)
            time.sleep(1)
            
            # Find all forms
            forms = agent.driver.find_elements(By.TAG_NAME, "form")
            agent.log_observation("form_detection", f"Found {len(forms)} form(s)")
            
            for idx, form in enumerate(forms[:2]):  # Test first 2 forms
                # Find inputs in this form
                inputs = form.find_elements(By.CSS_SELECTOR, "input, textarea, select")
                agent.log_observation(f"form_{idx+1}", f"Form has {len(inputs)} input fields")
                
                # Ask AI what to test
                input_types = [inp.get_attribute("type") or "text" for inp in inputs[:5]]
                decision = agent.ask_ai_decision(
                    f"Form with {len(inputs)} fields. Types: {input_types}",
                    "What validation scenarios should we test? (empty submission, invalid data, etc.)"
                )
                agent.log_observation(f"form_{idx+1}_test_plan", decision)
                
                # Test empty submission
                submit_buttons = form.find_elements(By.CSS_SELECTOR, "button[type='submit'], input[type='submit']")
                if submit_buttons:
                    agent.safe_click(submit_buttons[0])
                    time.sleep(1)
                    
                    # Check for validation messages
                    page_text = agent.driver.find_element(By.TAG_NAME, "body").text
                    if "required" in page_text.lower() or "invalid" in page_text.lower():
                        agent.log_observation(f"form_{idx+1}_validation", 
                            "Validation messages appear for empty form", "info")
                    else:
                        agent.log_observation(f"form_{idx+1}_validation",
                            "No clear validation for empty form", "warning")
                
                # Reload to reset form
                agent.driver.refresh()
                time.sleep(1)
                
        finally:
            agent.stop_browser()
