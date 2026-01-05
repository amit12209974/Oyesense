"""
Streamlit UI for Intelligent Browser Testing Agent
Semi-autonomous website testing with AI-powered insights
"""

import streamlit as st
import os
from dotenv import load_dotenv
from agent import IntelligentBrowserAgent
from test_scenarios import ScriptedTests, IntelligentTests
import time
from PIL import Image

# Load environment variables
load_dotenv()

# Page config
st.set_page_config(
    page_title="Intelligent Browser Testing Agent",
    page_icon="🤖",
    layout="wide"
)

# Initialize session state
if 'observations' not in st.session_state:
    st.session_state.observations = []
if 'insights' not in st.session_state:
    st.session_state.insights = []
if 'test_running' not in st.session_state:
    st.session_state.test_running = False

# Title and description
st.title("🤖 Intelligent Browser Testing Agent")
st.markdown("""
This agent can explore websites, make decisions at runtime, and generate insights about:
- **UX Issues** - confusing interfaces, poor user experience
- **Errors** - broken functionality, validation issues  
- **Performance** - slow loads, timeouts
- **Inconsistencies** - unexpected behavior
""")

# Sidebar configuration
st.sidebar.header("⚙️ Configuration")

# API Key
api_key = os.getenv("GOOGLE_API_KEY", "")
if not api_key:
    api_key = st.sidebar.text_input("Google API Key", type="password", 
        help="Enter your Google Gemini API key")

# Website selection
st.sidebar.subheader("🌐 Select Website")

WEBSITES = {
    "OpenCart Demo (E-commerce)": {
        "url": "https://demo.opencart.com/",
        "description": "Real e-commerce site with search, cart, checkout",
        "recommended_tests": ["scripted_search_cart", "intelligent_ecommerce"]
    },
    "The Internet (Test Site)": {
        "url": "https://the-internet.herokuapp.com/",
        "description": "Site with intentionally broken/tricky elements",
        "recommended_tests": ["scripted_login", "intelligent_form"]
    },
    "Automation Exercise": {
        "url": "https://automationexercise.com/",
        "description": "Realistic UI with signup/login flows",
        "recommended_tests": ["scripted_signup", "intelligent_ecommerce"]
    },
    "Books to Scrape": {
        "url": "https://books.toscrape.com/",
        "description": "Book catalog with pagination and categories",
        "recommended_tests": ["intelligent_explore"]
    },
    "Custom URL": {
        "url": "",
        "description": "Enter your own URL",
        "recommended_tests": ["intelligent_explore", "intelligent_ecommerce"]
    }
}

selected_site = st.sidebar.selectbox(
    "Choose a website",
    options=list(WEBSITES.keys()),
    help="Select from pre-configured test sites"
)

site_info = WEBSITES[selected_site]

if selected_site == "Custom URL":
    custom_url = st.sidebar.text_input("Enter URL", placeholder="https://example.com")
    site_info["url"] = custom_url
else:
    st.sidebar.info(f"ℹ️ {site_info['description']}")

# Test type selection
st.sidebar.subheader("🧪 Select Test Type")

test_type = st.sidebar.radio(
    "Test Approach",
    options=[
        "Scripted Test (Hardcoded)",
        "Intelligent Test (AI-Driven)",
        "Both (Compare)"
    ],
    help="Scripted = traditional automation | Intelligent = AI makes decisions"
)

# Specific test selection
if test_type == "Scripted Test (Hardcoded)":
    st.sidebar.subheader("Select Scripted Test")
    
    scripted_tests = {
        "OpenCart: Search & Add to Cart": "opencart_search_cart",
        "The Internet: Login Test": "internet_login",
        "Automation Exercise: Signup": "automation_signup"
    }
    
    selected_scripted = st.sidebar.selectbox(
        "Choose test",
        options=list(scripted_tests.keys())
    )
    scripted_test_key = scripted_tests[selected_scripted]

elif test_type == "Intelligent Test (AI-Driven)":
    st.sidebar.subheader("Select Intelligent Test")
    
    intelligent_tests = {
        "Explore Website (General)": "explore",
        "E-commerce Flow Test": "ecommerce",
        "Form Validation Test": "form"
    }
    
    selected_intelligent = st.sidebar.selectbox(
        "Choose test",
        options=list(intelligent_tests.keys())
    )
    intelligent_test_key = intelligent_tests[selected_intelligent]
    
    # Goal for exploration
    if intelligent_test_key == "explore":
        exploration_goal = st.sidebar.text_area(
            "Exploration Goal",
            value="Explore the website and identify any UX issues, errors, or interesting behaviors",
            help="Tell the AI what to focus on"
        )

# Browser settings
st.sidebar.subheader("🖥️ Browser Settings")
headless = st.sidebar.checkbox("Headless mode", value=False, 
    help="Run browser in background (faster but you won't see it)")

# Main content area
col1, col2 = st.columns([2, 1])

with col1:
    st.header("🎯 Test Execution")
    
    if not api_key:
        st.warning("⚠️ Please enter your Google API Key in the sidebar to continue")
    elif not site_info["url"]:
        st.warning("⚠️ Please enter a URL")
    else:
        if st.button("▶️ Run Test", type="primary", disabled=st.session_state.test_running):
            st.session_state.test_running = True
            st.session_state.observations = []
            st.session_state.insights = []
            
            with st.spinner("🤖 Agent is working..."):
                try:
                    # Create agent
                    agent = IntelligentBrowserAgent(api_key=api_key, headless=headless)
                    
                    # Run appropriate test
                    if test_type == "Scripted Test (Hardcoded)":
                        st.info(f"Running scripted test: {selected_scripted}")
                        
                        if scripted_test_key == "opencart_search_cart":
                            ScriptedTests.test_opencart_search_and_cart(agent)
                        elif scripted_test_key == "internet_login":
                            ScriptedTests.test_the_internet_login(agent)
                        elif scripted_test_key == "automation_signup":
                            ScriptedTests.test_automation_exercise_signup(agent)
                    
                    elif test_type == "Intelligent Test (AI-Driven)":
                        st.info(f"Running intelligent test: {selected_intelligent}")
                        
                        if intelligent_test_key == "explore":
                            IntelligentTests.explore_website_intelligently(
                                agent, site_info["url"], exploration_goal
                            )
                        elif intelligent_test_key == "ecommerce":
                            IntelligentTests.test_ecommerce_flow_adaptive(
                                agent, site_info["url"]
                            )
                        elif intelligent_test_key == "form":
                            IntelligentTests.test_form_validation_adaptive(
                                agent, site_info["url"]
                            )
                    
                    elif test_type == "Both (Compare)":
                        st.info("Running both scripted and intelligent tests...")
                        # Run a scripted test first
                        if "opencart" in site_info["url"].lower():
                            ScriptedTests.test_opencart_search_and_cart(agent)
                        
                        # Then run intelligent test
                        IntelligentTests.test_ecommerce_flow_adaptive(agent, site_info["url"])
                    
                    # Generate insights
                    st.info("🧠 Generating AI insights...")
                    insights = agent.generate_insights()
                    
                    # Store in session state
                    st.session_state.observations = agent.observations
                    st.session_state.insights = insights
                    
                    st.success("✅ Test completed!")
                    
                    # Show quick summary
                    screenshot_count = len([obs for obs in agent.observations if obs.screenshot_path])
                    if screenshot_count > 0:
                        st.success(f"📸 Captured {screenshot_count} screenshots - Check the Screenshots tab!")
                    
                except Exception as e:
                    st.error(f"❌ Error during test: {str(e)}")
                    import traceback
                    st.error(f"Details: {traceback.format_exc()}")
                finally:
                    st.session_state.test_running = False

with col2:
    st.header("📊 Quick Stats")
    
    if st.session_state.observations:
        st.metric("Observations", len(st.session_state.observations))
        
        # Count by severity
        severity_counts = {}
        for obs in st.session_state.observations:
            severity_counts[obs.severity] = severity_counts.get(obs.severity, 0) + 1
        
        if severity_counts.get("error", 0) > 0:
            st.metric("Errors", severity_counts["error"])
        if severity_counts.get("warning", 0) > 0:
            st.metric("Warnings", severity_counts["warning"])
        
        if st.session_state.insights:
            st.metric("Insights Generated", len(st.session_state.insights))

# Results section
if st.session_state.observations:
    st.header("📝 Test Results")
    
    # Show screenshot count prominently
    screenshot_count = len([obs for obs in st.session_state.observations if obs.screenshot_path])
    if screenshot_count > 0:
        st.info(f"📸 {screenshot_count} screenshots captured during this test")
    
    tab1, tab2, tab3 = st.tabs(["📋 Observations", "💡 Insights", "📸 Screenshots"])
    
    with tab1:
        st.subheader("Detailed Observations")
        
        # Filter by severity
        severity_filter = st.multiselect(
            "Filter by severity",
            options=["info", "warning", "error"],
            default=["info", "warning", "error"]
        )
        
        for obs in st.session_state.observations:
            if obs.severity in severity_filter:
                # Severity badge
                if obs.severity == "error":
                    badge = "🔴"
                elif obs.severity == "warning":
                    badge = "🟡"
                else:
                    badge = "🟢"
                
                with st.expander(f"{badge} {obs.action} - {obs.timestamp[:19]}"):
                    st.write(f"**Action:** {obs.action}")
                    st.write(f"**Observation:** {obs.observation}")
                    st.write(f"**Severity:** {obs.severity}")
                    
                    if obs.screenshot_path and os.path.exists(obs.screenshot_path):
                        try:
                            image = Image.open(obs.screenshot_path)
                            st.image(image, caption=f"Screenshot: {obs.action}", use_column_width=True)
                        except Exception as e:
                            st.error(f"Error loading screenshot: {str(e)}")
    
    with tab2:
        st.subheader("AI-Generated Insights")
        
        if st.session_state.insights:
            for idx, insight in enumerate(st.session_state.insights):
                # Severity color
                if insight.severity == "high":
                    color = "red"
                    icon = "🔴"
                elif insight.severity == "medium":
                    color = "orange"
                    icon = "🟡"
                else:
                    color = "green"
                    icon = "🟢"
                
                with st.expander(f"{icon} {insight.category} - {insight.description[:50]}..."):
                    st.markdown(f"**Category:** {insight.category}")
                    st.markdown(f"**Severity:** :{color}[{insight.severity.upper()}]")
                    st.markdown(f"**Description:** {insight.description}")
                    
                    if insight.evidence:
                        st.markdown("**Evidence:**")
                        for evidence in insight.evidence:
                            st.markdown(f"- {evidence}")
        else:
            st.info("No insights generated yet. Run a test to see AI analysis.")
    
    with tab3:
        st.subheader("Screenshots Gallery")
        
        screenshots = [obs for obs in st.session_state.observations if obs.screenshot_path]
        
        if screenshots:
            st.write(f"**Total screenshots: {len(screenshots)}**")
            st.write("---")
            
            # Display in 2-column grid
            cols = st.columns(2)
            for idx, obs in enumerate(screenshots):
                if os.path.exists(obs.screenshot_path):
                    try:
                        image = Image.open(obs.screenshot_path)
                        with cols[idx % 2]:
                            st.image(image, caption=f"{obs.action} ({obs.timestamp[:19]})", use_column_width=True)
                            st.caption(f"**Action:** {obs.action}")
                            st.caption(f"**Time:** {obs.timestamp[:19]}")
                            st.write("---")
                    except Exception as e:
                        st.error(f"Error loading screenshot: {str(e)}")
        else:
            st.info("No screenshots available. Screenshots are captured when tests run with take_screenshot=True")

# Footer
st.markdown("---")
st.markdown("""
### 🎓 About This Agent

This is a **semi-autonomous testing agent** that demonstrates:
- **Runtime Decision Making** - AI chooses actions based on observations
- **Intelligent Observation** - Detects issues beyond simple pass/fail
- **Adaptive Testing** - Adjusts strategy based on what it finds
- **Insight Generation** - Summarizes findings in human-readable form

**Scripted Tests** show traditional automation (hardcoded steps).  
**Intelligent Tests** show AI-driven exploration (adaptive behavior).
""")
