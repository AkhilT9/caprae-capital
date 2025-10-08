"""
Lead Scraping Module
Scrapes company data from public sources like Google Maps, company websites, etc.
"""

import requests
from bs4 import BeautifulSoup
import re
import time
from typing import Dict, List, Optional
from urllib.parse import urlparse, urljoin
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class LeadScraper:
    """Scrapes and collects lead data from public sources"""

    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })

    def search_google_maps(self, query: str, location: str = "United States", max_results: int = 10) -> List[Dict]:
        """
        Simulates Google Maps search for businesses (demonstration purposes)
        In production, this would use Google Places API
        """
        logger.info(f"Searching for: {query} in {location}")

        # For demo purposes, return sample data structure
        # In production, integrate with Google Places API
        sample_leads = []

        for i in range(min(max_results, 5)):
            lead = {
                'company_name': f"{query.title()} Company {i+1}",
                'address': f"{100+i} Main St, {location}",
                'phone': f"+1-555-{1000+i:04d}",
                'website': f"https://example-{i+1}.com",
                'category': query.lower(),
                'rating': round(3.5 + (i * 0.3), 1),
                'source': 'google_maps'
            }
            sample_leads.append(lead)

        return sample_leads

    def extract_company_info(self, url: str) -> Dict:
        """Extract company information from website"""
        try:
            response = self.session.get(url, timeout=10)
            soup = BeautifulSoup(response.content, 'html.parser')

            # Extract basic info
            title = soup.find('title')
            description = soup.find('meta', {'name': 'description'})

            # Try to find email
            emails = self._extract_emails(response.text)

            # Try to find phone
            phones = self._extract_phones(response.text)

            # Try to find social links
            social_links = self._extract_social_links(soup)

            return {
                'url': url,
                'title': title.text.strip() if title else '',
                'description': description.get('content', '') if description else '',
                'emails': emails[:3],  # Top 3 emails
                'phones': phones[:2],  # Top 2 phones
                'linkedin': social_links.get('linkedin'),
                'twitter': social_links.get('twitter'),
                'facebook': social_links.get('facebook'),
            }
        except Exception as e:
            logger.error(f"Error scraping {url}: {e}")
            return {'url': url, 'error': str(e)}

    def _extract_emails(self, text: str) -> List[str]:
        """Extract email addresses from text"""
        email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
        emails = re.findall(email_pattern, text)
        # Filter out common false positives
        filtered = [e for e in emails if not any(x in e.lower() for x in ['example', 'test', 'sample', 'wixpress', 'sentry'])]
        return list(set(filtered))

    def _extract_phones(self, text: str) -> List[str]:
        """Extract phone numbers from text"""
        phone_patterns = [
            r'\+?1?\s*\(?(\d{3})\)?[\s.-]?(\d{3})[\s.-]?(\d{4})',
            r'\+\d{1,3}\s?\(?\d{1,4}\)?[\s.-]?\d{1,4}[\s.-]?\d{1,9}'
        ]
        phones = []
        for pattern in phone_patterns:
            matches = re.findall(pattern, text)
            phones.extend([''.join(m) if isinstance(m, tuple) else m for m in matches])
        return list(set(phones))[:5]

    def _extract_social_links(self, soup: BeautifulSoup) -> Dict[str, str]:
        """Extract social media profile links"""
        social_links = {}
        all_links = soup.find_all('a', href=True)

        for link in all_links:
            href = link['href'].lower()
            if 'linkedin.com' in href:
                social_links['linkedin'] = link['href']
            elif 'twitter.com' in href or 'x.com' in href:
                social_links['twitter'] = link['href']
            elif 'facebook.com' in href:
                social_links['facebook'] = link['href']

        return social_links

    def scrape_company_list(self, search_queries: List[str], location: str = "United States") -> List[Dict]:
        """
        Scrape multiple companies based on search queries
        """
        all_leads = []

        for query in search_queries:
            logger.info(f"Searching for: {query}")
            leads = self.search_google_maps(query, location, max_results=10)
            all_leads.extend(leads)
            time.sleep(1)  # Rate limiting

        return all_leads


def demo_scraper():
    """Demo function to test the scraper"""
    scraper = LeadScraper()

    # Example search queries for SaaS companies
    queries = [
        "software company",
        "tech startup",
        "saas company"
    ]

    leads = scraper.scrape_company_list(queries, "San Francisco, CA")

    for lead in leads:
        print(f"Company: {lead['company_name']}")
        print(f"  Website: {lead.get('website', 'N/A')}")
        print(f"  Phone: {lead.get('phone', 'N/A')}")
        print()

    return leads


if __name__ == "__main__":
    demo_scraper()
