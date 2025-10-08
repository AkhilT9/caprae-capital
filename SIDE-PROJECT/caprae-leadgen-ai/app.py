"""
LeadGen AI - Intelligent Lead Generation & Scoring Platform
Streamlit UI for AI-powered lead scoring and qualification
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime
import json

# Import our modules
from src.scraper import LeadScraper
from src.enrichment import LeadEnricher
from src.scoring_engine import LeadScoringEngine

# Page config
st.set_page_config(
    page_title="LeadGen AI - Smart Lead Scoring",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better UI
st.markdown("""
    <style>
    .main {
        padding: 0rem 1rem;
    }

    /* Fix metric visibility */
    [data-testid="stMetric"] {
        background-color: #ffffff;
        padding: 20px;
        border-radius: 10px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }

    [data-testid="stMetricLabel"] {
        color: #1f2937 !important;
        font-weight: 600 !important;
        font-size: 14px !important;
    }

    [data-testid="stMetricValue"] {
        color: #111827 !important;
        font-weight: 700 !important;
        font-size: 28px !important;
    }

    .stMetric {
        background-color: #ffffff;
        padding: 20px;
        border-radius: 10px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }

    .priority-hot {
        background: linear-gradient(90deg, #ff6b6b, #ff8787);
        color: white;
        padding: 8px 16px;
        border-radius: 20px;
        font-weight: bold;
    }
    .priority-high {
        background: linear-gradient(90deg, #ffa500, #ffb84d);
        color: white;
        padding: 8px 16px;
        border-radius: 20px;
        font-weight: bold;
    }
    .priority-medium {
        background: linear-gradient(90deg, #4dabf7, #74c0fc);
        color: white;
        padding: 8px 16px;
        border-radius: 20px;
        font-weight: bold;
    }
    .priority-low {
        background: linear-gradient(90deg, #868e96, #adb5bd);
        color: white;
        padding: 8px 16px;
        border-radius: 20px;
        font-weight: bold;
    }
    </style>
""", unsafe_allow_html=True)

# Initialize session state
if 'leads' not in st.session_state:
    st.session_state.leads = []
if 'scored_leads' not in st.session_state:
    st.session_state.scored_leads = []
if 'enriched' not in st.session_state:
    st.session_state.enriched = False

# Initialize components
@st.cache_resource
def get_components():
    return LeadScraper(), LeadEnricher(), LeadScoringEngine()

scraper, enricher, scorer = get_components()


def main():
    # Header
    col1, col2 = st.columns([3, 1])
    with col1:
        st.title("🎯 LeadGen AI")
        st.markdown("**AI-Powered Lead Scoring & Qualification Platform**")
    with col2:
        st.image("https://img.shields.io/badge/AI-Powered-blue", use_container_width=False)
        st.caption("Built for Caprae Capital Challenge")

    # Sidebar
    with st.sidebar:
        st.header("⚙️ Configuration")

        # Input method
        input_method = st.radio(
            "Lead Source:",
            ["🔍 Search & Scrape", "📤 Upload CSV", "🎲 Generate Demo Data"]
        )

        st.divider()

        # Scoring Settings
        st.subheader("Scoring Settings")
        min_score = st.slider("Minimum Priority Score", 0, 100, 50)
        auto_enrich = st.checkbox("Auto-enrich high-priority leads", value=True)

        st.divider()

        # Stats
        if st.session_state.scored_leads:
            st.metric("Total Leads", len(st.session_state.scored_leads))
            hot_leads = sum(1 for l in st.session_state.scored_leads if l.get('total_score', 0) >= 80)
            st.metric("🔥 Hot Leads", hot_leads)

    # Main Content Area
    tab1, tab2, tab3, tab4 = st.tabs(["📊 Dashboard", "🔍 Lead Discovery", "📈 Analytics", "⚙️ Settings"])

    # TAB 1: Dashboard
    with tab1:
        if st.session_state.scored_leads:
            show_dashboard()
        else:
            st.info("👈 Get started by discovering leads in the 'Lead Discovery' tab")

    # TAB 2: Lead Discovery
    with tab2:
        if input_method == "🔍 Search & Scrape":
            show_search_interface()
        elif input_method == "📤 Upload CSV":
            show_upload_interface()
        else:
            show_demo_data_interface()

    # TAB 3: Analytics
    with tab3:
        if st.session_state.scored_leads:
            show_analytics()
        else:
            st.info("No leads to analyze yet. Generate leads first!")

    # TAB 4: Settings
    with tab4:
        show_settings()


def show_dashboard():
    """Main dashboard view with scored leads"""
    st.header("Lead Priority Dashboard")

    df = pd.DataFrame(st.session_state.scored_leads)

    # Top metrics
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        avg_score = df['total_score'].mean()
        st.metric("Average Score", f"{avg_score:.1f}/100")

    with col2:
        hot = len(df[df['total_score'] >= 80])
        st.metric("🔥 Hot Leads", hot)

    with col3:
        high = len(df[df['total_score'] >= 65])
        st.metric("⭐ High Priority", high)

    with col4:
        has_contact = len(df[df.get('email', pd.Series()).notna()])
        st.metric("With Email", has_contact)

    st.divider()

    # Priority Distribution
    col1, col2 = st.columns([2, 1])

    with col1:
        # Lead table with scores
        st.subheader("Prioritized Leads")

        # Add filters
        filter_col1, filter_col2 = st.columns(2)
        with filter_col1:
            min_display_score = st.slider("Min Score to Display", 0, 100, 0, key="min_display")
        with filter_col2:
            sort_by = st.selectbox("Sort By", ["Score (High to Low)", "Score (Low to High)", "Company Name"])

        filtered_df = df[df['total_score'] >= min_display_score].copy()

        if sort_by == "Score (High to Low)":
            filtered_df = filtered_df.sort_values('total_score', ascending=False)
        elif sort_by == "Score (Low to High)":
            filtered_df = filtered_df.sort_values('total_score', ascending=True)
        else:
            filtered_df = filtered_df.sort_values('company_name')

        # Display leads as cards
        for idx, lead in filtered_df.iterrows():
            with st.expander(f"**{lead.get('company_name', 'Unknown')}** - Score: {lead.get('total_score', 0):.0f}/100"):
                col_a, col_b = st.columns([2, 1])

                with col_a:
                    st.write(f"**Website:** {lead.get('website', 'N/A')}")
                    st.write(f"**Industry:** {lead.get('industry', lead.get('category', 'N/A'))}")
                    st.write(f"**Email:** {lead.get('email', 'N/A')}")
                    st.write(f"**Phone:** {lead.get('phone', 'N/A')}")

                with col_b:
                    st.markdown(f"**Priority:** {lead.get('priority_tier', 'N/A')}")
                    st.progress(lead.get('total_score', 0) / 100)

                    if 'scoring' in lead:
                        st.caption(f"💡 {lead['scoring'].get('recommendation', '')}")

                # Score breakdown
                if 'scoring' in lead and 'scores_breakdown' in lead['scoring']:
                    st.write("**Score Breakdown:**")
                    breakdown = lead['scoring']['scores_breakdown']
                    cols = st.columns(len(breakdown))
                    for i, (category, score) in enumerate(breakdown.items()):
                        with cols[i]:
                            st.metric(category.replace('_score', '').title(), f"{score:.0f}")

    with col2:
        # Priority distribution pie chart
        st.subheader("Priority Distribution")

        priority_counts = df['priority_tier'].value_counts()

        fig = px.pie(
            values=priority_counts.values,
            names=priority_counts.index,
            title="Leads by Priority Tier",
            color_discrete_sequence=px.colors.sequential.RdBu
        )
        st.plotly_chart(fig, use_container_width=True)

    # Export section
    st.divider()
    col1, col2, col3 = st.columns([2, 1, 1])

    with col1:
        st.subheader("📥 Export Leads")

    with col2:
        export_format = st.selectbox("Format", ["CSV", "Excel", "JSON"])

    with col3:
        if st.button("Download", type="primary"):
            export_leads(filtered_df, export_format)


def show_search_interface():
    """Lead search and scraping interface"""
    st.header("🔍 Discover New Leads")

    col1, col2 = st.columns([2, 1])

    with col1:
        search_query = st.text_input(
            "Search for companies (e.g., 'SaaS companies', 'tech startups')",
            placeholder="software company, fintech startup, etc."
        )

    with col2:
        location = st.text_input("Location", value="United States")

    col1, col2, col3 = st.columns(3)

    with col1:
        max_results = st.number_input("Max Results", min_value=1, max_value=50, value=10)

    with col2:
        st.write("")  # Spacing
        st.write("")  # Spacing
        search_btn = st.button("🔍 Search Leads", type="primary", use_container_width=True)

    with col3:
        st.write("")  # Spacing
        st.write("")  # Spacing
        enrich_btn = st.button("✨ Enrich & Score", use_container_width=True, disabled=not st.session_state.leads)

    if search_btn and search_query:
        with st.spinner("Searching for leads..."):
            queries = [q.strip() for q in search_query.split(',')]
            leads = scraper.scrape_company_list(queries, location)
            st.session_state.leads = leads
            st.success(f"✅ Found {len(leads)} leads!")

            # Display preview
            st.dataframe(pd.DataFrame(leads).head(10))

    if enrich_btn:
        with st.spinner("Enriching and scoring leads..."):
            # Enrich
            enriched = enricher.enrich_lead_batch(st.session_state.leads)

            # Score
            scored = scorer.score_leads_batch(enriched)

            st.session_state.scored_leads = scored
            st.session_state.enriched = True

            st.success(f"✅ Enriched and scored {len(scored)} leads!")
            st.balloons()


def show_upload_interface():
    """CSV upload interface"""
    st.header("📤 Upload Lead List")

    uploaded_file = st.file_uploader("Upload CSV file", type=['csv'])

    if uploaded_file:
        df = pd.read_csv(uploaded_file)
        st.write("Preview:")
        st.dataframe(df.head())

        if st.button("Process & Score Leads"):
            with st.spinner("Processing..."):
                leads = df.to_dict('records')
                enriched = enricher.enrich_lead_batch(leads)
                scored = scorer.score_leads_batch(enriched)

                st.session_state.scored_leads = scored
                st.success(f"✅ Processed {len(scored)} leads!")


def show_demo_data_interface():
    """Generate demo data for testing"""
    st.header("🎲 Generate Demo Leads")

    st.info("Generate sample leads to explore the platform features")

    num_leads = st.slider("Number of demo leads", 5, 50, 15)

    if st.button("Generate Demo Data", type="primary"):
        with st.spinner("Generating demo leads..."):
            demo_leads = generate_demo_leads(num_leads)
            scored = scorer.score_leads_batch(demo_leads)

            st.session_state.scored_leads = scored
            st.success(f"✅ Generated {len(scored)} demo leads!")


def show_analytics():
    """Analytics dashboard"""
    st.header("📈 Lead Analytics")

    df = pd.DataFrame(st.session_state.scored_leads)

    # Score distribution
    col1, col2 = st.columns(2)

    with col1:
        fig = px.histogram(
            df,
            x='total_score',
            nbins=20,
            title="Score Distribution",
            labels={'total_score': 'Lead Score', 'count': 'Number of Leads'},
            color_discrete_sequence=['#1e3a8a']
        )
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        # Category scores
        if st.session_state.scored_leads and 'scoring' in st.session_state.scored_leads[0]:
            breakdown_data = []
            for lead in st.session_state.scored_leads[:10]:  # Top 10 leads
                if 'scoring' in lead and 'scores_breakdown' in lead['scoring']:
                    for category, score in lead['scoring']['scores_breakdown'].items():
                        breakdown_data.append({
                            'Company': lead.get('company_name', 'Unknown')[:20],
                            'Category': category.replace('_score', '').replace('_', ' ').title(),
                            'Score': score
                        })

            if breakdown_data:
                breakdown_df = pd.DataFrame(breakdown_data)
                fig = px.bar(
                    breakdown_df,
                    x='Company',
                    y='Score',
                    color='Category',
                    title="Score Breakdown - Top 10 Leads",
                    barmode='group'
                )
                st.plotly_chart(fig, use_container_width=True)

    # Industry distribution
    if 'industry' in df.columns or 'category' in df.columns:
        industry_col = 'industry' if 'industry' in df.columns else 'category'
        industry_dist = df[industry_col].value_counts().head(10)

        fig = px.bar(
            x=industry_dist.index,
            y=industry_dist.values,
            title="Top 10 Industries",
            labels={'x': 'Industry', 'y': 'Count'},
            color=industry_dist.values,
            color_continuous_scale='Blues'
        )
        st.plotly_chart(fig, use_container_width=True)


def show_settings():
    """Settings and configuration"""
    st.header("⚙️ Settings")

    st.subheader("API Keys")
    st.text_input("Clearbit API Key", type="password", help="For enhanced company data enrichment")
    st.text_input("Hunter.io API Key", type="password", help="For email finding")

    st.divider()

    st.subheader("Ideal Customer Profile (ICP)")
    st.multiselect(
        "Target Industries",
        ["Software", "SaaS", "Fintech", "Healthtech", "E-commerce", "Marketing", "HR Tech"],
        default=["Software", "SaaS"]
    )

    col1, col2 = st.columns(2)
    with col1:
        st.number_input("Min Employee Count", value=10)
    with col2:
        st.number_input("Max Employee Count", value=500)

    st.divider()

    st.subheader("About")
    st.markdown("""
    **LeadGen AI** - Built for the Caprae Capital AI-Readiness Challenge

    **Key Features:**
    - 🎯 AI-powered lead scoring
    - 🔍 Multi-source data enrichment
    - 📊 Priority-based lead ranking
    - 💡 Actionable recommendations
    - 📥 Export capabilities

    **Tech Stack:**
    - Python, Streamlit, scikit-learn
    - BeautifulSoup, Pandas, Plotly

    Built with ❤️ to demonstrate AI transformation potential
    """)


def export_leads(df, format_type):
    """Export leads in various formats"""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    if format_type == "CSV":
        csv = df.to_csv(index=False)
        st.download_button(
            "📥 Download CSV",
            csv,
            f"leads_{timestamp}.csv",
            "text/csv"
        )
    elif format_type == "Excel":
        # Use to_excel with xlsxwriter
        st.info("Excel export - Save DataFrame as needed")
    else:  # JSON
        json_str = df.to_json(orient='records', indent=2)
        st.download_button(
            "📥 Download JSON",
            json_str,
            f"leads_{timestamp}.json",
            "application/json"
        )


def generate_demo_leads(count):
    """Generate demo leads for testing"""
    import random

    industries = ['Software', 'SaaS', 'Fintech', 'Healthtech', 'E-commerce', 'Marketing Tech', 'HR Tech']
    tech_stacks = [
        ['React', 'AWS', 'Salesforce'],
        ['Vue', 'Google Cloud', 'HubSpot'],
        ['Angular', 'Azure', 'Marketo'],
        ['Python', 'Django', 'PostgreSQL'],
        ['Node.js', 'MongoDB', 'Redis']
    ]

    demo_leads = []
    for i in range(count):
        lead = {
            'company_name': f"{random.choice(['Tech', 'Innov', 'Smart', 'Cloud', 'Data'])}{random.choice(['Corp', 'Labs', 'Systems', 'Solutions', 'Works'])} {i+1}",
            'industry': random.choice(industries),
            'category': random.choice(industries).lower(),
            'employee_count': random.choice([15, 50, 120, 250, 500, 1000]),
            'estimated_revenue': random.choice([500000, 1000000, 5000000, 10000000]),
            'website': f"https://company{i+1}.com",
            'email': f"contact@company{i+1}.com" if random.random() > 0.3 else None,
            'phone': f"+1-555-{random.randint(1000, 9999)}" if random.random() > 0.4 else None,
            'linkedin_url': f"https://linkedin.com/company/company{i+1}" if random.random() > 0.2 else None,
            'tech_stack': random.choice(tech_stacks) if random.random() > 0.3 else [],
            'domain_age_estimate': random.choice(['new', 'established', 'new']),
            'rating': round(random.uniform(3.0, 5.0), 1),
            'enrichment_sources': ['demo_generator']
        }
        demo_leads.append(lead)

    return demo_leads


if __name__ == "__main__":
    main()
