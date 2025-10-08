"""
AI-Powered Lead Scoring Engine
Uses machine learning to prioritize leads based on multiple factors
"""

import pandas as pd
import numpy as np
from typing import Dict, List, Tuple
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
import joblib
import os
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class LeadScoringEngine:
    """
    AI-powered lead scoring system that ranks leads by conversion probability
    """

    def __init__(self):
        self.scaler = StandardScaler()
        self.model = None
        self.feature_importance = {}

    def calculate_lead_score(self, lead: Dict) -> Dict:
        """
        Calculate comprehensive lead score based on multiple factors
        Returns score (0-100) and breakdown by category
        """

        scores = {
            'company_fit_score': self._score_company_fit(lead),
            'engagement_score': self._score_engagement_potential(lead),
            'data_quality_score': self._score_data_quality(lead),
            'technology_score': self._score_technology_stack(lead),
            'growth_score': self._score_growth_signals(lead),
        }

        # Weighted composite score
        weights = {
            'company_fit_score': 0.30,
            'engagement_score': 0.25,
            'data_quality_score': 0.20,
            'technology_score': 0.15,
            'growth_score': 0.10,
        }

        composite_score = sum(scores[k] * weights[k] for k in scores.keys())

        return {
            'total_score': round(composite_score, 2),
            'priority_tier': self._get_priority_tier(composite_score),
            'scores_breakdown': scores,
            'recommendation': self._get_recommendation(composite_score, scores)
        }

    def _score_company_fit(self, lead: Dict) -> float:
        """
        Score based on Ideal Customer Profile (ICP) fit
        Factors: industry, company size, location, revenue
        """
        score = 50.0  # Base score

        # Industry match (demo logic - customize for your ICP)
        target_industries = ['software', 'saas', 'technology', 'fintech', 'healthtech']
        industry = lead.get('industry', '').lower()
        category = lead.get('category', '').lower()

        if any(ind in industry or ind in category for ind in target_industries):
            score += 20

        # Company size preference (medium to large companies)
        employee_count = lead.get('employee_count', 0)
        if isinstance(employee_count, (int, float)):
            if 50 <= employee_count <= 500:
                score += 15
            elif 500 < employee_count <= 2000:
                score += 20
            elif employee_count > 2000:
                score += 10

        # Revenue indicators
        estimated_revenue = lead.get('estimated_revenue', 0)
        if isinstance(estimated_revenue, (int, float)) and estimated_revenue > 1000000:
            score += 15

        return min(score, 100.0)

    def _score_engagement_potential(self, lead: Dict) -> float:
        """
        Score based on likelihood of engagement
        Factors: contact info availability, social presence, rating
        """
        score = 40.0  # Base score

        # Email availability
        if lead.get('emails') or lead.get('email'):
            score += 20

        # Phone availability
        if lead.get('phone') or lead.get('phones'):
            score += 15

        # LinkedIn presence
        if lead.get('linkedin_url') or lead.get('linkedin'):
            score += 15

        # Company rating (if from Google Maps)
        rating = lead.get('rating', 0)
        if isinstance(rating, (int, float)) and rating >= 4.0:
            score += 10

        return min(score, 100.0)

    def _score_data_quality(self, lead: Dict) -> float:
        """
        Score based on data completeness and quality
        More complete data = higher confidence in lead
        """
        score = 0.0
        max_score = 100.0

        # Count available fields
        key_fields = [
            'company_name', 'website', 'email', 'phone', 'address',
            'industry', 'description', 'employee_count', 'linkedin_url'
        ]

        fields_present = sum(1 for field in key_fields if lead.get(field))
        score = (fields_present / len(key_fields)) * max_score

        # Bonus for enrichment sources
        enrichment_sources = lead.get('enrichment_sources', [])
        if len(enrichment_sources) > 1:
            score += 10

        return min(score, 100.0)

    def _score_technology_stack(self, lead: Dict) -> float:
        """
        Score based on technology stack (indicates sophistication)
        """
        score = 50.0  # Base score

        tech_stack = lead.get('tech_stack', []) or lead.get('tech_indicators', [])

        if not tech_stack:
            return score

        # Prefer modern tech stacks
        modern_tech = ['react', 'vue', 'angular', 'node.js', 'python', 'aws', 'kubernetes']
        enterprise_tech = ['salesforce', 'hubspot', 'marketo', 'google analytics']

        tech_lower = [t.lower() for t in tech_stack]

        # Modern tech bonus
        modern_count = sum(1 for tech in modern_tech if any(tech in t for t in tech_lower))
        score += min(modern_count * 10, 30)

        # Enterprise tools bonus
        enterprise_count = sum(1 for tech in enterprise_tech if any(tech in t for t in tech_lower))
        score += min(enterprise_count * 5, 20)

        return min(score, 100.0)

    def _score_growth_signals(self, lead: Dict) -> float:
        """
        Score based on growth indicators
        Factors: domain age, hiring signals, funding
        """
        score = 50.0  # Base score

        # Domain age (newer can indicate growth stage)
        domain_age = lead.get('domain_age_estimate', '')
        if domain_age == 'new':
            score += 20  # Startups often need tools
        elif domain_age == 'established':
            score += 10  # Established = stable

        # Funding signals (if available from enrichment)
        if lead.get('funding_total'):
            score += 20

        # Social media presence indicates active marketing
        social_count = sum(1 for s in ['linkedin_url', 'twitter_url', 'facebook'] if lead.get(s))
        score += social_count * 5

        return min(score, 100.0)

    def _get_priority_tier(self, score: float) -> str:
        """Convert score to priority tier"""
        if score >= 80:
            return "🔥 HOT - Immediate Action"
        elif score >= 65:
            return "⭐ HIGH - Priority Outreach"
        elif score >= 50:
            return "✓ MEDIUM - Standard Follow-up"
        else:
            return "○ LOW - Nurture Campaign"

    def _get_recommendation(self, total_score: float, breakdown: Dict) -> str:
        """Generate actionable recommendation"""
        if total_score >= 80:
            return "Enrich immediately and add to high-priority outreach queue"
        elif total_score >= 65:
            return "Enrich and personalize outreach based on company profile"
        elif total_score >= 50:
            return "Consider for enrichment if credits available"
        else:
            # Find weakest area
            min_category = min(breakdown.items(), key=lambda x: x[1])
            return f"Low priority - Missing key data in {min_category[0].replace('_', ' ')}"

    def score_leads_batch(self, leads: List[Dict]) -> List[Dict]:
        """
        Score a batch of leads and return sorted by priority
        """
        scored_leads = []

        for lead in leads:
            try:
                scoring_result = self.calculate_lead_score(lead)
                lead['scoring'] = scoring_result
                lead['total_score'] = scoring_result['total_score']
                lead['priority_tier'] = scoring_result['priority_tier']
                scored_leads.append(lead)
            except Exception as e:
                logger.error(f"Error scoring lead {lead.get('company_name')}: {e}")
                lead['total_score'] = 0
                scored_leads.append(lead)

        # Sort by score descending
        scored_leads.sort(key=lambda x: x.get('total_score', 0), reverse=True)

        return scored_leads

    def train_model(self, training_data: pd.DataFrame, labels: np.ndarray):
        """
        Train ML model on historical conversion data
        This is optional - the rule-based scoring above works without training
        """
        logger.info("Training lead scoring model...")

        # Feature engineering
        features = self._extract_features(training_data)

        # Scale features
        X_scaled = self.scaler.fit_transform(features)

        # Train Random Forest
        self.model = RandomForestClassifier(
            n_estimators=100,
            max_depth=10,
            random_state=42
        )
        self.model.fit(X_scaled, labels)

        # Store feature importance
        self.feature_importance = dict(zip(
            features.columns,
            self.model.feature_importances_
        ))

        logger.info("Model training complete")

    def _extract_features(self, df: pd.DataFrame) -> pd.DataFrame:
        """Extract numerical features for ML model"""
        features = pd.DataFrame()

        features['has_email'] = df['email'].notna().astype(int)
        features['has_phone'] = df['phone'].notna().astype(int)
        features['has_linkedin'] = df['linkedin_url'].notna().astype(int)
        features['employee_count'] = df['employee_count'].fillna(0)
        features['rating'] = df['rating'].fillna(0)

        return features

    def save_model(self, path: str = 'models/lead_scorer.joblib'):
        """Save trained model"""
        if self.model:
            joblib.dump({
                'model': self.model,
                'scaler': self.scaler,
                'feature_importance': self.feature_importance
            }, path)
            logger.info(f"Model saved to {path}")

    def load_model(self, path: str = 'models/lead_scorer.joblib'):
        """Load trained model"""
        if os.path.exists(path):
            saved = joblib.load(path)
            self.model = saved['model']
            self.scaler = saved['scaler']
            self.feature_importance = saved['feature_importance']
            logger.info(f"Model loaded from {path}")


def demo_scoring():
    """Demo the scoring engine"""
    scorer = LeadScoringEngine()

    # Sample leads
    sample_leads = [
        {
            'company_name': 'TechCorp Inc',
            'industry': 'software',
            'employee_count': 150,
            'estimated_revenue': 5000000,
            'email': 'contact@techcorp.com',
            'phone': '+1-555-1234',
            'linkedin_url': 'https://linkedin.com/company/techcorp',
            'tech_stack': ['React', 'AWS', 'Salesforce'],
            'domain_age_estimate': 'established',
            'rating': 4.5
        },
        {
            'company_name': 'StartupXYZ',
            'category': 'software company',
            'employee_count': 12,
            'website': 'startupxyz.io',
            'tech_indicators': ['React', 'Node.js'],
            'domain_age_estimate': 'new',
        },
    ]

    scored = scorer.score_leads_batch(sample_leads)

    for lead in scored:
        print(f"\n{'='*60}")
        print(f"Company: {lead['company_name']}")
        print(f"Total Score: {lead['total_score']}/100")
        print(f"Priority: {lead['priority_tier']}")
        print(f"Recommendation: {lead['scoring']['recommendation']}")
        print(f"\nScore Breakdown:")
        for category, score in lead['scoring']['scores_breakdown'].items():
            print(f"  {category}: {score:.1f}/100")


if __name__ == "__main__":
    demo_scoring()
