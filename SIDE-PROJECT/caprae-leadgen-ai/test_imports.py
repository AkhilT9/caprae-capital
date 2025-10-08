"""
Quick test to verify all modules can be imported
"""

print("Testing module imports...")
print("-" * 50)

try:
    from src.scraper import LeadScraper
    print("✓ scraper.py imported successfully")
except Exception as e:
    print(f"✗ scraper.py import failed: {e}")

try:
    from src.enrichment import LeadEnricher
    print("✓ enrichment.py imported successfully")
except Exception as e:
    print(f"✗ enrichment.py import failed: {e}")

try:
    from src.scoring_engine import LeadScoringEngine
    print("✓ scoring_engine.py imported successfully")
except Exception as e:
    print(f"✗ scoring_engine.py import failed: {e}")

try:
    import streamlit as st
    import pandas as pd
    import plotly.express as px
    print("✓ streamlit and dependencies imported successfully")
except Exception as e:
    print(f"✗ streamlit dependencies import failed: {e}")

print("-" * 50)
print("\nRunning quick integration test...")

try:
    # Create instances
    scraper = LeadScraper()
    enricher = LeadEnricher()
    scorer = LeadScoringEngine()

    # Generate a test lead
    test_lead = {
        'company_name': 'Test Corp',
        'industry': 'software',
        'employee_count': 100,
        'email': 'test@test.com',
        'phone': '+1-555-1234',
        'tech_stack': ['React', 'AWS']
    }

    # Score it
    result = scorer.calculate_lead_score(test_lead)

    print(f"✓ Integration test passed!")
    print(f"  Test lead scored: {result['total_score']:.2f}/100")
    print(f"  Priority: {result['priority_tier']}")

except Exception as e:
    print(f"✗ Integration test failed: {e}")
    import traceback
    traceback.print_exc()

print("-" * 50)
print("✅ All tests complete!")
