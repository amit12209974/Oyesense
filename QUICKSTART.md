# Quick Start Guide

## 🚀 Get Started in 3 Steps

### Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

Or use the automated setup:
```bash
./setup.sh
```

### Step 2: Verify API Key

The `.env` file is already configured with your API key:
```
GOOGLE_API_KEY=AIzaSyB3mVMxyI7W2eADHwI_a6ITpVwnb0kccAE
```

### Step 3: Run the App

```bash
streamlit run app.py
```

The browser will automatically open to `http://localhost:8501`

---

## 🎯 Try These First

### Recommended First Test
1. Select **"OpenCart Demo (E-commerce)"**
2. Choose **"Intelligent Test (AI-Driven)"**
3. Select **"E-commerce Flow Test"**
4. Click **"Run Test"**
5. Watch the agent work!

### See The Difference
1. Select **"The Internet (Test Site)"**
2. Choose **"Both (Compare)"**
3. Click **"Run Test"**
4. Compare scripted vs intelligent approaches

---

## 📊 What You'll See

### While Running
- Real-time browser interactions (if not headless)
- Progress updates in Streamlit
- Screenshots being captured

### After Completion
- **Observations Tab**: Chronological log with severity badges
- **Insights Tab**: AI-generated findings
- **Screenshots Tab**: Visual evidence gallery

---

## 🎓 Understanding the Results

### Observation Severity
- 🟢 **Info**: Normal operation
- 🟡 **Warning**: Potential issue
- 🔴 **Error**: Definite problem

### Insight Categories
- **UX Issues**: Navigation, layout, clarity
- **Errors**: Broken functionality
- **Performance**: Speed, timeouts
- **Validation**: Form handling
- **Inconsistencies**: Unexpected behavior

---

## 💡 Pro Tips

1. **Start with Headless = False** to see the browser
2. **Use "Both (Compare)"** to see scripted vs intelligent
3. **Check Screenshots** for visual evidence
4. **Read AI Insights** for high-level summary
5. **Try Custom URL** with your own website

---

## 🐛 Quick Troubleshooting

**App won't start?**
```bash
pip install --upgrade streamlit
```

**ChromeDriver error?**
- Update Google Chrome to latest version
- ChromeDriver auto-downloads, so just wait

**No insights generated?**
- Check API key in .env
- Verify internet connection
- Try running test again

---

## 📞 Need Help?

Check the main README.md for:
- Detailed architecture
- Code explanations
- Advanced usage
- Troubleshooting guide
