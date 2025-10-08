# 🚀 Quick Start Guide - LeadGen AI

## Run the App (Simple)

```bash
# Install dependencies (first time only)
pip install -r requirements.txt

# Run the application
streamlit run app.py
```

That's it! The app will open in your browser at `http://localhost:8501`

---

## 🎮 Try the Demo (3 Steps)

### Step 1: Start the App
```bash
streamlit run app.py
```

### Step 2: Generate Demo Data
1. In the **sidebar**, select **"🎲 Generate Demo Data"**
2. Go to the **"🔍 Lead Discovery"** tab
3. Click the **"Generate Demo Data"** button
4. Wait 2-3 seconds for processing

### Step 3: View Results
1. Go to the **"📊 Dashboard"** tab
2. See your leads ranked by AI score
3. Explore lead details by clicking on any lead card
4. Check out the **"📈 Analytics"** tab for visualizations

---

## 🧪 Test Individual Modules

```bash
# Test the scoring engine
python src/scoring_engine.py

# Test the enrichment module
python src/enrichment.py

# Test the scraper
python src/scraper.py

# Run all import tests
python test_imports.py
```

---

## 📋 What You'll See

### Dashboard View
- **Priority metrics** (Hot leads, High priority, etc.)
- **Scored leads** ranked from highest to lowest
- **Score breakdown** for each lead
- **Export buttons** (CSV, Excel, JSON)

### Lead Discovery
- **Search interface** for finding new leads
- **CSV upload** for processing existing lead lists
- **Demo data generator** for testing

### Analytics
- **Score distribution** charts
- **Industry breakdown** visualizations
- **Performance metrics**

---

## 🛑 Stopping the App

Press `Ctrl+C` in the terminal where Streamlit is running

---

## ⚙️ Optional Configuration

Create a `.env` file (copy from `.env.example`) to add API keys:

```bash
cp .env.example .env
# Edit .env and add your API keys if you have them
```

**Note:** The app works perfectly without API keys using free sources!

---

## 💡 Pro Tips

1. **Use demo data first** to understand how scoring works
2. **Adjust the minimum score slider** in the dashboard to filter leads
3. **Click on lead cards** to see detailed score breakdowns
4. **Export hot leads only** by setting min score to 80+
5. **Check Analytics tab** to understand your lead pool composition

---

## 🆘 Common Issues

### "streamlit: command not found"
```bash
pip install streamlit
```

### "No module named 'src'"
Make sure you're in the project directory:
```bash
cd caprae-leadgen-ai
streamlit run app.py
```

### Port already in use
```bash
streamlit run app.py --server.port 8502
```

---

## 📞 Need Help?

Check the full [README.md](README.md) for detailed documentation, or run:
```bash
streamlit --help
```

---

**Happy Lead Scoring! 🎯**
