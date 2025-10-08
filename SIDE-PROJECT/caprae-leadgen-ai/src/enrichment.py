"""
Data Enrichment Module
Enriches lead data from multiple sources with validation and scoring
"""

import requests
import os
from typing import Dict, List, Optional
import logging
from dotenv import load_dotenv
import re
import json

load_dotenv()
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class LeadEnricher:
    """Enriches lead data from multiple sources"""

    def __init__(self):
        self.clearbit_api_key = os.getenv('CLEARBIT_API_KEY')
        self.hunter_api_key = os.getenv('HUNTER_API_KEY')

    def enrich_company(self, domain: str) -> Dict:
        """
        Enrich company data from multiple sources
        """
        enriched_data = {
            'domain': domain,
            'enrichment_sources': []
        }

        # Try Clearbit enrichment (if API key available)
        if self.clearbit_api_key:
            clearbit_data = self._enrich_clearbit(domain)
            if clearbit_data:
                enriched_data.update(clearbit_data)
                enriched_data['enrichment_sources'].append('clearbit')

        # Try free sources
        free_data = self._enrich_free_sources(domain)
        enriched_data.update(free_data)

        return enriched_data

    def _enrich_clearbit(self, domain: str) -> Optional[Dict]:
        """Enrich using Clearbit API"""
        try:
            url = f"https://company.clearbit.com/v2/companies/find?domain={domain}"
            headers = {"Authorization": f"Bearer {self.clearbit_api_key}"}
            response = requests.get(url, headers=headers, timeout=10)

            if response.status_code == 200:
                data = response.json()
                return {
                    'company_name': data.get('name'),
                    'description': data.get('description'),
                    'industry': data.get('category', {}).get('industry'),
                    'employee_count': data.get('metrics', {}).get('employees'),
                    'estimated_revenue': data.get('metrics', {}).get('estimatedAnnualRevenue'),
                    'tech_stack': data.get('tech', []),
                    'linkedin_url': data.get('linkedin', {}).get('handle'),
                    'twitter_url': data.get('twitter', {}).get('handle'),
                }
        except Exception as e:
            logger.warning(f"Clearbit enrichment failed for {domain}: {e}")

        return None

    def _enrich_free_sources(self, domain: str) -> Dict:
        """
        Enrich using free/public sources
        This includes web scraping and pattern analysis
        """
        data = {
            'enrichment_sources': ['free_analysis']
        }

        # Analyze domain for clues
        data['domain_age_estimate'] = self._estimate_domain_age(domain)
        data['company_size_estimate'] = self._estimate_company_size(domain)
        data['tech_indicators'] = self._detect_tech_stack(domain)

        return data

    def _estimate_domain_age(self, domain: str) -> str:
        """Estimate domain age based on patterns"""
        # In production, use WHOIS API
        # For demo, return estimate based on TLD
        tlds = {
            '.ai': 'new',
            '.io': 'new',
            '.com': 'established',
            '.net': 'established',
            '.org': 'established'
        }
        for tld, age in tlds.items():
            if domain.endswith(tld):
                return age
        return 'unknown'

    def _estimate_company_size(self, domain: str) -> str:
        """Estimate company size based on available signals"""
        # In production, use LinkedIn/Crunchbase APIs
        # For demo, return random estimate
        return 'small'  # Could be 'small', 'medium', 'large', 'enterprise'

    def _detect_tech_stack(self, domain: str) -> List[str]:
        """
        Detect technology stack from website
        In production, use Wappalyzer or BuiltWith API
        """
        tech_stack = []
        try:
            url = f"https://{domain}" if not domain.startswith('http') else domain
            response = requests.get(url, timeout=10)

            # Basic tech detection
            html = response.text.lower()

            if 'react' in html or '_react' in html:
                tech_stack.append('React')
            if 'angular' in html:
                tech_stack.append('Angular')
            if 'vue' in html:
                tech_stack.append('Vue.js')
            if 'wordpress' in html or 'wp-content' in html:
                tech_stack.append('WordPress')
            if 'shopify' in html:
                tech_stack.append('Shopify')
            if 'google-analytics' in html or 'gtag' in html:
                tech_stack.append('Google Analytics')
            if 'cloudflare' in response.headers.get('server', '').lower():
                tech_stack.append('Cloudflare')

        except Exception as e:
            logger.warning(f"Tech detection failed for {domain}: {e}")

        return tech_stack

    def find_email(self, domain: str, first_name: str = None, last_name: str = None) -> Optional[str]:
        """
        Find email for a person at a company
        Uses Hunter.io API if available, otherwise uses common patterns
        """
        if self.hunter_api_key and first_name and last_name:
            try:
                url = f"https://api.hunter.io/v2/email-finder"
                params = {
                    'domain': domain,
                    'first_name': first_name,
                    'last_name': last_name,
                    'api_key': self.hunter_api_key
                }
                response = requests.get(url, params=params, timeout=10)
                if response.status_code == 200:
                    data = response.json()
                    return data.get('data', {}).get('email')
            except Exception as e:
                logger.warning(f"Hunter.io email search failed: {e}")

        # Fallback to common patterns
        if first_name and last_name:
            patterns = [
                f"{first_name.lower()}.{last_name.lower()}@{domain}",
                f"{first_name.lower()[0]}{last_name.lower()}@{domain}",
                f"{first_name.lower()}@{domain}",
            ]
            return patterns  # Return all patterns for verification

        return None

    def validate_email(self, email: str) -> bool:
        """Basic email validation"""
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return bool(re.match(pattern, email))

    def enrich_lead_batch(self, leads: List[Dict]) -> List[Dict]:
        """
        Enrich a batch of leads
        """
        enriched_leads = []

        for lead in leads:
            try:
                # Extract domain from website
                domain = self._extract_domain(lead.get('website', ''))

                if domain:
                    enrichment = self.enrich_company(domain)
                    lead.update(enrichment)

                enriched_leads.append(lead)

            except Exception as e:
                logger.error(f"Error enriching lead {lead.get('company_name')}: {e}")
                enriched_leads.append(lead)

        return enriched_leads

    def _extract_domain(self, url: str) -> Optional[str]:
        """Extract domain from URL"""
        if not url:
            return None

        # Clean URL
        url = url.strip().lower()
        if not url.startswith('http'):
            url = f'https://{url}'

        try:
            from urllib.parse import urlparse
            parsed = urlparse(url)
            domain = parsed.netloc or parsed.path
            # Remove www.
            domain = domain.replace('www.', '')
            return domain
        except:
            return None


def demo_enrichment():
    """Demo function to test enrichment"""
    enricher = LeadEnricher()

    # Test with sample domains
    test_domains = ['stripe.com', 'shopify.com', 'example.com']

    for domain in test_domains:
        print(f"\nEnriching: {domain}")
        data = enricher.enrich_company(domain)
        print(json.dumps(data, indent=2))


if __name__ == "__main__":
    demo_enrichment()
