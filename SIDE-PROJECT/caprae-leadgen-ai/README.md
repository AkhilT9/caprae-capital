# 🎯 LeadGen AI - Intelligent Lead Scoring Platform

> **Built for Caprae Capital's AI-Readiness Challenge**

An AI-powered lead generation and scoring platform that helps businesses prioritize outreach by intelligently ranking leads based on conversion probability and business fit.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.31-red.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

---

## 🚀 What Makes This Different?

Unlike traditional lead generation tools that simply scrape and dump data, **LeadGen AI** goes further by:

### 🎯 **Smart Prioritization**
- AI-powered scoring engine that ranks leads by conversion likelihood
- Multi-factor analysis (company fit, data quality, engagement potential, tech stack, growth signals)
- Priority tiers: Hot (80+), High (65-80), Medium (50-65), Low (<50)

### 💡 **Actionable Intelligence**
- Specific recommendations for each lead (e.g., "Enrich immediately" vs "Nurture campaign")
- Score breakdowns by category to understand WHY a lead scored high/low
- Auto-enrichment suggestions for high-priority leads

### 💰 **ROI Optimization**
- Helps you spend enrichment credits wisely by scoring BEFORE enrichment
- Identifies which leads deserve immediate attention vs. long-term nurturing
- Reduces wasted outreach on low-quality leads

### 🔄 **Multi-Source Enrichment**
- Combines data from multiple sources (APIs, web scraping, pattern analysis)
- Validates and cross-references data for accuracy
- Detects tech stack, company size, growth signals

---

## 📊 Key Features

### 1. **AI-Powered Lead Scoring** 🤖
```
Five scoring dimensions:
├── Company Fit Score (30% weight) - ICP alignment
├── Engagement Score (25% weight) - Contact data availability
├── Data Quality Score (20% weight) - Completeness & accuracy
├── Technology Score (15% weight) - Tech stack sophistication
└── Growth Score (10% weight) - Growth indicators
```

### 2. **Priority Dashboard** 📈
- Visual lead ranking with color-coded priorities
- Real-time score calculations
- Interactive filters and sorting
- Export capabilities (CSV, Excel, JSON)

### 3. **Lead Discovery** 🔍
- Web scraping from public sources
- CSV upload support
- Demo data generator for testing

### 4. **Analytics & Insights** 📊
- Score distribution analysis
- Industry breakdown
- Category performance tracking
- ROI metrics

---

## 🛠️ Tech Stack

| Component | Technology | Purpose |
|-----------|-----------|---------|
| **Frontend** | Streamlit | Interactive UI/UX |
| **ML/AI** | scikit-learn | Lead scoring algorithms |
| **Scraping** | BeautifulSoup, Requests | Data collection |
| **Data Processing** | Pandas, NumPy | Data manipulation |
| **Visualization** | Plotly | Charts & graphs |
| **APIs** | Clearbit, Hunter.io (optional) | Data enrichment |

---

## 📦 Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip package manager
- (Optional) API keys for Clearbit and Hunter.io

### Step 1: Clone Repository
```bash
git clone https://github.com/yourusername/caprae-leadgen-ai.git
cd caprae-leadgen-ai
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Configure Environment (Optional)
```bash
cp .env.example .env
# Edit .env and add your API keys
```

### Step 4: Run the Application
```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`

---

## 🎮 Usage Guide

### Quick Start (Demo Mode)
1. Open the app in your browser
2. In the sidebar, select **"🎲 Generate Demo Data"**
3. Click **"Generate Demo Data"** button
4. Explore the scored leads in the **Dashboard** tab

### Production Use
1. Go to **"🔍 Lead Discovery"** tab
2. Enter search queries (e.g., "SaaS companies, tech startups")
3. Specify location and max results
4. Click **"🔍 Search Leads"**
5. Review discovered leads
6. Click **"✨ Enrich & Score"** to process
7. View prioritized results in **Dashboard**

### Export Leads
1. Navigate to the **Dashboard** tab
2. Filter leads by minimum score
3. Select export format (CSV/Excel/JSON)
4. Click **"Download"** button

---

## 📈 How the Scoring Works

### Scoring Algorithm

Each lead receives scores across 5 dimensions (0-100):

#### 1. **Company Fit Score** (30% weight)
- Industry match with ICP
- Employee count alignment
- Revenue indicators
- Geographic relevance

#### 2. **Engagement Score** (25% weight)
- Email availability (+20)
- Phone availability (+15)
- LinkedIn presence (+15)
- Company rating (+10)

#### 3. **Data Quality Score** (20% weight)
- Field completeness (9 key fields)
- Multi-source validation
- Enrichment confidence

#### 4. **Technology Score** (15% weight)
- Modern tech stack detection
- Enterprise tools usage
- Cloud/SaaS indicators

#### 5. **Growth Score** (10% weight)
- Domain age (new = growing)
- Funding signals
- Social media presence
- Hiring indicators

### Priority Tiers

| Tier | Score Range | Action Recommended |
|------|-------------|-------------------|
| 🔥 **HOT** | 80-100 | Immediate enrichment & outreach |
| ⭐ **HIGH** | 65-79 | Priority enrichment, personalized outreach |
| ✓ **MEDIUM** | 50-64 | Standard follow-up if credits available |
| ○ **LOW** | 0-49 | Nurture campaign or skip |

---

## 🎯 Business Value Proposition

### Problem Solved
Most lead gen tools give you **quantity without quality**. You end up:
- ❌ Wasting enrichment credits on low-value leads
- ❌ Spending time on leads unlikely to convert
- ❌ Missing high-priority opportunities in the noise

### Our Solution
LeadGen AI provides **quality through intelligence**:
- ✅ Score leads BEFORE spending credits
- ✅ Focus outreach on high-conversion opportunities
- ✅ Clear ROI on every enrichment decision

### ROI Example
```
Traditional Approach:
- 1000 leads scraped
- 1000 credits spent enriching all
- ~50 convert (5% rate)
- Cost: $200 (1000 × $0.20)
- Cost per conversion: $4.00

LeadGen AI Approach:
- 1000 leads scraped & scored
- 200 high-priority leads enriched
- ~40 convert (20% rate on selected leads)
- Cost: $40 (200 × $0.20)
- Cost per conversion: $1.00

Result: 75% cost reduction, 4x better conversion rate
```

---

## 🏗️ Project Structure

```
caprae-leadgen-ai/
├── app.py                      # Main Streamlit application
├── src/
│   ├── __init__.py
│   ├── scraper.py             # Lead scraping module
│   ├── enrichment.py          # Data enrichment module
│   └── scoring_engine.py      # AI scoring engine
├── utils/
│   ├── __init__.py
│   └── helpers.py             # Utility functions
├── models/                    # Saved ML models
├── data/                      # Data storage
├── tests/                     # Unit tests
├── requirements.txt           # Python dependencies
├── .env.example              # Environment template
└── README.md                 # This file
```

---

## 🔮 Future Enhancements

### Phase 2 Features
- [ ] CRM integrations (Salesforce, HubSpot)
- [ ] Email sequence automation
- [ ] A/B testing for outreach messages
- [ ] Historical conversion tracking
- [ ] ML model retraining on conversion data

### Phase 3 Features
- [ ] Chrome extension for on-the-fly scoring
- [ ] Mobile app for lead management
- [ ] Team collaboration features
- [ ] Advanced analytics & reporting
- [ ] API for third-party integrations

---

## 🧪 Testing

Run the scoring engine demo:
```bash
python src/scoring_engine.py
```

Run the enrichment demo:
```bash
python src/enrichment.py
```

Run the scraper demo:
```bash
python src/scraper.py
```

---

## 🤝 Contributing

This project was built for the Caprae Capital AI-Readiness Challenge, demonstrating how AI can transform traditional business processes.

---

## 📝 Design Decisions

### Why Streamlit?
- **Speed**: Build beautiful UIs in hours, not days
- **User Focus**: Non-technical users can navigate easily
- **Iteration**: Rapid prototyping and testing
- **Python-native**: Seamless integration with ML libraries

### Why Rule-Based + ML Hybrid?
- **Transparency**: Business users understand why scores are assigned
- **Flexibility**: Easy to adjust weights and criteria
- **Scalability**: Can train on conversion data later
- **No Data Dependency**: Works immediately without training data

### Why Multi-Factor Scoring?
- **Holistic View**: Single metrics miss nuances
- **Explainability**: Users see breakdown by category
- **Customization**: Different businesses can weight differently
- **Action-Oriented**: Each score dimension suggests specific improvements

---

## 📧 Contact & Support

**Built by:** Akhil Tummalapalli
**Challenge:** Caprae Capital AI-Readiness Pre-Screening
**Date:** October 2025

For questions or feedback: [akhiltummalapalli369@gmail.com]

---

## 📄 License

MIT License - Feel free to use and modify for your needs

---

## 🙏 Acknowledgments

- **Caprae Capital** for the inspiring challenge and vision for AI transformation
- **SaaSQuatchLeads** for reference inspiration
- **Open-source community** for amazing tools and libraries

---

**Built with ❤️ to demonstrate AI's power to transform lead generation**

*"Good businesses become great through AI-powered transformation" - Caprae Capital Vision*
