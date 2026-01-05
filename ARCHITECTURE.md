# 🏗️ Architecture Overview

## System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                      Streamlit UI (app.py)                   │
│  ┌────────────┬─────────────┬──────────────┬──────────────┐ │
│  │  Website   │  Test Type  │   Browser    │  Run Test    │ │
│  │  Selector  │   Picker    │   Settings   │    Button    │ │
│  └────────────┴─────────────┴──────────────┴──────────────┘ │
│                                                               │
│  ┌───────────────────────────────────────────────────────┐  │
│  │              Results Display                           │  │
│  │  📋 Observations | 💡 Insights | 📸 Screenshots       │  │
│  └───────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│              Test Scenarios (test_scenarios.py)              │
│                                                               │
│  ┌──────────────────────┐    ┌──────────────────────┐       │
│  │   ScriptedTests      │    │  IntelligentTests    │       │
│  │  ───────────────     │    │  ────────────────    │       │
│  │  • Hardcoded flows   │    │  • AI-driven logic   │       │
│  │  • Predefined steps  │    │  • Runtime decisions │       │
│  │  • Pass/fail checks  │    │  • Adaptive behavior │       │
│  └──────────────────────┘    └──────────────────────┘       │
│              │                           │                    │
└──────────────┼───────────────────────────┼────────────────────┘
               │                           │
               └───────────┬───────────────┘
                           ▼
┌─────────────────────────────────────────────────────────────┐
│         IntelligentBrowserAgent (agent.py)                   │
│                                                               │
│  ┌─────────────────────────────────────────────────────┐    │
│  │              Core Capabilities                       │    │
│  │  ┌──────────┐  ┌──────────┐  ┌──────────┐          │    │
│  │  │ Observe  │  │ Reason   │  │   Act    │          │    │
│  │  │  Page    │  │ with AI  │  │ Interact │          │    │
│  │  └──────────┘  └──────────┘  └──────────┘          │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                               │
│  ┌───────────────┐  ┌────────────────┐  ┌────────────────┐ │
│  │  Screenshot   │  │   Observation  │  │    Insight     │ │
│  │   Capture     │  │    Logging     │  │   Generation   │ │
│  └───────────────┘  └────────────────┘  └────────────────┘ │
└─────────────────────────────────────────────────────────────┘
                           │
           ┌───────────────┼───────────────┐
           ▼               ▼               ▼
┌──────────────┐  ┌──────────────┐  ┌──────────────┐
│   Selenium   │  │Google Gemini │  │  Chrome      │
│   WebDriver  │  │  (AI Model)  │  │  Browser     │
│              │  │              │  │              │
│ • Navigate   │  │ • Decision   │  │ • Render     │
│ • Click      │  │   Making     │  │   Pages      │
│ • Type       │  │ • Vision     │  │ • Execute    │
│ • Observe    │  │   Analysis   │  │   JavaScript │
└──────────────┘  └──────────────┘  └──────────────┘
```

## Data Flow

### Scripted Test Flow

```
User Input → Streamlit UI → ScriptedTest.run()
                                    ↓
                          Execute predefined steps
                                    ↓
                          Browser ← Selenium commands
                                    ↓
                          Observe results
                                    ↓
                          Log observations
                                    ↓
                          Generate insights (AI)
                                    ↓
                          Display results → Streamlit UI
```

### Intelligent Test Flow

```
User Input → Streamlit UI → IntelligentTest.run()
                                    ↓
                          Navigate to URL
                                    ↓
                    ┌────── Observe page state ──────┐
                    │                                  │
                    ▼                                  │
         Ask AI: "What to do next?"                   │
                    │                                  │
                    ▼                                  │
         AI analyzes context & decides                │
                    │                                  │
                    ▼                                  │
         Execute AI's decision                        │
                    │                                  │
                    ▼                                  │
         Take screenshot & log                        │
                    │                                  │
                    └──────────────────────────────────┘
                              │
                              ▼
                    Generate AI insights
                              │
                              ▼
                    Display results → Streamlit UI
```

## Component Interaction

```
┌──────────────────────────────────────────────────────────┐
│                     User Interface                        │
│                     (Streamlit)                           │
└────────────────────┬─────────────────────────────────────┘
                     │ User selects:
                     │ • Website
                     │ • Test type
                     │ • Settings
                     ▼
┌──────────────────────────────────────────────────────────┐
│                  Test Coordinator                         │
│                (test_scenarios.py)                        │
│                                                           │
│  Decides which test to run and orchestrates execution    │
└────────────────────┬─────────────────────────────────────┘
                     │
          ┌──────────┴──────────┐
          ▼                     ▼
┌─────────────────┐   ┌─────────────────┐
│  Scripted Test  │   │ Intelligent Test│
│                 │   │                  │
│ Fixed steps     │   │ AI-driven steps  │
└────────┬────────┘   └────────┬─────────┘
         │                     │
         └──────────┬──────────┘
                    ▼
┌──────────────────────────────────────────────────────────┐
│              Intelligent Browser Agent                    │
│                   (agent.py)                              │
│                                                           │
│  ┌────────────────────────────────────────────────────┐  │
│  │  1. Browser Control (Selenium)                     │  │
│  │     • Navigate, click, type, wait                  │  │
│  │                                                     │  │
│  │  2. Observation                                    │  │
│  │     • Page state, errors, forms, images            │  │
│  │                                                     │  │
│  │  3. AI Reasoning (Gemini)                          │  │
│  │     • Decide next action                           │  │
│  │     • Analyze screenshots                          │  │
│  │     • Generate insights                            │  │
│  │                                                     │  │
│  │  4. Evidence Collection                            │  │
│  │     • Screenshots, logs, timestamps                │  │
│  └────────────────────────────────────────────────────┘  │
└─────────────────────┬───────────────────────────────┬────┘
                      │                               │
                      ▼                               ▼
            ┌──────────────────┐          ┌──────────────────┐
            │   Web Browser    │          │   Google Gemini  │
            │   (Chrome)       │          │   (AI API)       │
            │                  │          │                  │
            │  • Renders pages │          │  • Makes decisions│
            │  • Executes JS   │          │  • Analyzes images│
            │  • Takes actions │          │  • Generates text │
            └──────────────────┘          └──────────────────┘
```

## Key Design Patterns

### 1. Observer Pattern
```
Agent observes browser state
  ↓
Collects comprehensive data
  ↓
Stores in Observation objects
  ↓
Available for analysis
```

### 2. Strategy Pattern
```
Test Type Selected
  ↓
ScriptedStrategy OR IntelligentStrategy
  ↓
Different execution paths
  ↓
Same output format
```

### 3. AI Decision Loop
```
┌──────────────────────────────┐
│  1. Observe current state    │
│                               │
│  2. Send to AI with context  │
│                               │
│  3. AI returns decision      │
│                               │
│  4. Execute decision         │
│                               │
│  5. Observe new state        │
│                               │
└──────────┬───────────────────┘
           │
           └─── Repeat until goal achieved
```

## Technology Stack Layers

```
┌─────────────────────────────────────┐
│         Presentation Layer           │
│            Streamlit                 │
│  (UI, Forms, Charts, Interactions)   │
└─────────────────┬───────────────────┘
                  │
┌─────────────────▼───────────────────┐
│         Application Layer            │
│     Test Scenarios & Orchestration   │
│   (Scripted Tests, Intelligent Tests)│
└─────────────────┬───────────────────┘
                  │
┌─────────────────▼───────────────────┐
│          Business Logic              │
│     IntelligentBrowserAgent          │
│  (Observation, Reasoning, Actions)   │
└─────────────────┬───────────────────┘
                  │
┌─────────────────▼───────────────────┐
│         Integration Layer            │
│                                      │
│  ┌──────────┐      ┌──────────┐    │
│  │ Selenium │      │  Gemini  │    │
│  │  Driver  │      │   API    │    │
│  └──────────┘      └──────────┘    │
└──────────────────────────────────────┘
```

## File Dependencies

```
app.py
  ├── imports agent.py
  ├── imports test_scenarios.py
  ├── imports streamlit
  └── imports PIL

test_scenarios.py
  ├── imports agent.py
  └── imports selenium

agent.py
  ├── imports selenium
  ├── imports google.generativeai
  └── imports dotenv

.env
  └── provides GOOGLE_API_KEY

requirements.txt
  └── defines all Python packages
```

## Execution Context

```
Terminal/Shell
      ↓
streamlit run app.py
      ↓
Streamlit Server starts
      ↓
Opens Browser → http://localhost:8501
      ↓
User interacts with UI
      ↓
UI triggers test execution
      ↓
Test opens NEW Chrome instance
      ↓
Agent controls this Chrome instance
      ↓
Results displayed in Streamlit UI
```

## Data Structures

### Observation Object
```python
{
    timestamp: "2026-01-05T14:30:00",
    action: "search",
    observation: "Searched for MacBook",
    screenshot_path: "screenshots/search_123.png",
    severity: "info"  # info | warning | error
}
```

### Insight Object
```python
{
    category: "UX Issues",
    description: "Success message too subtle",
    severity: "medium",  # low | medium | high
    evidence: [
        "Screenshot at 14:30:05",
        "No clear visual feedback"
    ]
}
```

### Page State Object
```python
{
    url: "https://demo.opencart.com/",
    title: "Your Store",
    visible_text: "...",
    broken_images: [],
    error_elements: 0,
    form_count: 1,
    interactive_elements: 45
}
```

---

## Key Architectural Decisions

### Why Streamlit?
- ✅ Rapid UI development
- ✅ Python-native (no HTML/CSS/JS needed)
- ✅ Real-time updates
- ✅ Easy deployment

### Why Selenium?
- ✅ Industry standard
- ✅ Real browser testing
- ✅ JavaScript execution
- ✅ Cross-browser support

### Why Google Gemini?
- ✅ Vision API (screenshot analysis)
- ✅ Strong reasoning capabilities
- ✅ Free tier available
- ✅ Easy integration

### Why Separate Scripted & Intelligent?
- ✅ Shows baseline vs innovation
- ✅ Comparison highlights value
- ✅ Educational value
- ✅ Flexible testing approaches

---

**This architecture enables intelligent, adaptive browser testing with AI-powered insights** 🏗️✨
