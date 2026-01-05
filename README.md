# 🤖 Intelligent Browser Testing Agent

A semi-autonomous AI-powered browser agent that explores websites, makes runtime decisions, and generates meaningful insights about UX issues, errors, and unexpected behaviors.

## 🎯 Project Overview

This project demonstrates **intelligent testing** rather than scripted automation. The agent can:

- **Observe** - Capture page state, detect broken images, forms, errors
- **Reason** - Use AI to decide what to do next based on observations  
- **Act** - Interact with websites adaptively based on what it sees
- **Learn** - Generate insights about UX, errors, performance, and inconsistencies

## 🏗️ Architecture

### Core Components

1. **IntelligentBrowserAgent** (`agent.py`)
   - Browser automation with Selenium
   - AI-powered decision making with Google Gemini
   - Observation logging and screenshot capture
   - Vision-based page analysis

2. **Test Scenarios** (`test_scenarios.py`)
   - **ScriptedTests**: Traditional hardcoded test flows (baseline)
   - **IntelligentTests**: AI-driven adaptive tests (intelligent)

3. **Streamlit UI** (`app.py`)
   - Interactive web interface
   - Real-time test execution
   - Results visualization
   - AI insights display

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- Google Gemini API key
- Chrome browser

### Installation

1. **Clone/Download the project**

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Set up environment**
   - The `.env` file is already created with your API key
   - Or update it manually:
```bash
GOOGLE_API_KEY=your_api_key_here
```

4. **Run the application**
```bash
streamlit run app.py
```

5. **Open your browser**
   - Streamlit will open automatically at `http://localhost:8501`

## 🌐 Pre-configured Test Websites

### 🥇 OpenCart Demo (Recommended)
- **URL**: https://demo.opencart.com/
- **Why**: Real e-commerce with search, cart, checkout
- **Tests**: Product search, add to cart, navigation issues

### 🥈 The Internet (Testing Site)  
- **URL**: https://the-internet.herokuapp.com/
- **Why**: Intentionally broken/tricky elements
- **Tests**: Login validation, dynamic content, error detection

### 🥉 Automation Exercise
- **URL**: https://automationexercise.com/
- **Why**: Realistic UI with signup/login flows
- **Tests**: Form validation, navigation, UX analysis

### 📚 Books to Scrape
- **URL**: https://books.toscrape.com/
- **Why**: Catalog navigation and pagination
- **Tests**: Data consistency, navigation flow

## 🧪 Test Types

### Scripted Tests (Hardcoded)
Traditional automation with predefined steps:
- ✅ OpenCart: Search & Add to Cart
- ✅ The Internet: Login Test (valid/invalid)
- ✅ Automation Exercise: Signup Flow

**Example**: Navigate → Search "MacBook" → Click product → Add to cart

### Intelligent Tests (AI-Driven)
Agent makes decisions at runtime:
- 🤖 **Explore Website**: AI decides what to click/test
- 🤖 **E-commerce Flow**: Adapts to site structure
- 🤖 **Form Validation**: Tests based on form fields found

**Example**: AI observes page → Decides to search → Analyzes results → Decides next action

## 📊 What the Agent Detects

### Automatic Observations
- Broken images
- Error messages/alerts
- Form validation issues
- Slow page loads
- Unexpected redirects
- Missing elements

### AI-Powered Insights
- **UX Issues**: Confusing navigation, poor contrast, unclear CTAs
- **Errors**: Broken functionality, validation problems
- **Performance**: Slow responses, timeouts
- **Inconsistencies**: Unexpected behavior, missing feedback

## 🎨 UI Features

### Main Interface
1. **Website Selection** - Choose from pre-configured sites or custom URL
2. **Test Type** - Scripted, Intelligent, or Both
3. **Browser Settings** - Headless mode option
4. **Run Test** - Execute with real-time progress

### Results Tabs
1. **📋 Observations** - Chronological log with screenshots
2. **💡 Insights** - AI-generated findings with severity
3. **📸 Screenshots** - Visual gallery of test execution

## 🔧 How It Works

### Scripted Test Flow
```
1. Navigate to URL
2. Execute predefined steps (search, click, fill form)
3. Verify expected outcomes
4. Log observations
5. Generate insights
```

### Intelligent Test Flow  
```
1. Navigate to URL
2. Observe page state (AI analyzes)
3. AI decides next action
4. Execute action
5. Observe results
6. Repeat 2-5 (adaptive loop)
7. Generate insights
```

### AI Decision Making
The agent uses Google Gemini to:
- Analyze page screenshots with vision API
- Decide next actions based on context
- Identify issues and anomalies
- Generate human-readable insights

## 📁 Project Structure

```
Amit/
├── .env                    # API key configuration
├── .gitignore             # Git ignore rules
├── requirements.txt       # Python dependencies
├── README.md             # This file
├── agent.py              # Core agent with AI
├── test_scenarios.py     # Scripted & intelligent tests
├── app.py                # Streamlit UI
└── screenshots/          # Auto-generated screenshots
```

## 🎓 Key Concepts Demonstrated

### 1. Runtime Decision Making
Unlike scripted tests, the agent decides actions based on what it observes:
```python
decision = agent.decide_next_action(state, goal)
# AI might decide to: search, click, analyze, or navigate
```

### 2. Intelligent Observation
Beyond pass/fail, the agent notices:
- UX problems (confusing layout)
- Missing feedback (no success message)
- Accessibility issues (poor contrast)

### 3. Adaptive Behavior
The agent adjusts strategy:
- If search found → Try to add to cart
- If no search → Look for navigation
- If form found → Test validation

### 4. Vision-Based Analysis
Uses Gemini Vision to analyze screenshots:
```python
analysis = agent.analyze_page_with_vision(screenshot, 
    "What UX issues do you see?")
```

## 🚧 Limitations & Future Enhancements

### Current Limitations
- Limited to 5 steps per intelligent test (demo)
- Simplified action parsing (could be more sophisticated)
- No parallel test execution
- Chrome only (no Firefox/Safari)

### Possible Enhancements
- Multi-browser support
- Parallel test execution
- More sophisticated action parsing with structured output
- Integration with test reporting tools
- Accessibility testing (WCAG compliance)
- Performance metrics (load times, resource usage)

## 🤔 Design Decisions

### Why Gemini?
- Vision API for screenshot analysis
- Strong reasoning for decision making
- Free tier available for testing

### Why Streamlit?
- Rapid UI development
- Real-time updates
- Easy deployment

### Why Both Scripted and Intelligent?
- Scripted shows baseline (what we'd normally do)
- Intelligent shows innovation (AI-driven testing)
- Comparison highlights the difference

## 📝 Usage Examples

### Example 1: Test E-commerce Site
```
1. Select "OpenCart Demo"
2. Choose "Intelligent Test (AI-Driven)"
3. Select "E-commerce Flow Test"
4. Click "Run Test"
5. Watch agent: search → analyze → add to cart → check cart
6. Review insights about UX and errors
```

### Example 2: Compare Approaches
```
1. Select "The Internet"
2. Choose "Both (Compare)"
3. Click "Run Test"
4. See scripted login test (hardcoded)
5. See intelligent form test (adaptive)
6. Compare observations and insights
```

### Example 3: Custom Website
```
1. Select "Custom URL"
2. Enter your website URL
3. Choose "Intelligent Test - Explore Website"
4. Set goal: "Find and test the contact form"
5. Click "Run Test"
6. Agent explores and finds form autonomously
```

## 🎯 Evaluation Criteria Addressed

### ✅ Browser Interaction
- Opens real websites
- Performs multi-step interactions
- Reacts to page state

### ✅ Runtime Decision Making
- AI decides next action based on observations
- Not fully hardcoded (intelligent tests)
- Adapts to what it finds

### ✅ Reasoning & Intelligence
- Uses AI for decisions
- Vision analysis of screenshots
- Identifies important/broken elements
- Generates meaningful insights

### ✅ Output Quality
- Detailed observation logs
- Screenshot evidence
- AI-generated insights with severity
- Clear categorization (UX, Error, Performance)

## 🛠️ Troubleshooting

### ChromeDriver Issues
```bash
# The agent auto-downloads ChromeDriver via webdriver-manager
# If issues occur, try updating Chrome browser
```

### API Key Errors
```bash
# Check .env file has correct key
# Verify key has Gemini API access
```

### Streamlit Not Opening
```bash
# Manually open: http://localhost:8501
# Or specify port: streamlit run app.py --server.port 8502
```

## 📄 License

This is a hackathon/evaluation project. Feel free to use and modify.

## 🙏 Acknowledgments

- Google Gemini API for AI capabilities
- Selenium WebDriver for browser automation
- Streamlit for rapid UI development
- Test sites for providing demo environments

---

**Built with** ❤️ **for intelligent, semi-autonomous testing**
