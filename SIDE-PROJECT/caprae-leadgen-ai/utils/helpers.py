"""
Utility helper functions
"""

import re
from typing import Optional, List
from urllib.parse import urlparse


def clean_phone_number(phone: str) -> Optional[str]:
    """Clean and validate phone number (basic validation)"""
    if not phone:
        return None

    # Basic phone cleaning - remove non-digits
    cleaned = re.sub(r'[^\d+]', '', phone)
    return cleaned if cleaned else phone


def validate_email_address(email: str) -> bool:
    """Validate email address (basic regex validation)"""
    if not email:
        return False

    # Simple email regex
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(pattern, email))


def extract_domain_from_url(url: str) -> Optional[str]:
    """Extract clean domain from URL"""
    if not url:
        return None

    # Add protocol if missing
    if not url.startswith(('http://', 'https://')):
        url = f'https://{url}'

    try:
        parsed = urlparse(url)
        domain = parsed.netloc or parsed.path
        # Remove www.
        domain = re.sub(r'^www\.', '', domain, flags=re.IGNORECASE)
        return domain.lower()
    except:
        return None


def calculate_data_completeness(lead: dict, required_fields: List[str]) -> float:
    """Calculate data completeness percentage"""
    present = sum(1 for field in required_fields if lead.get(field))
    return (present / len(required_fields)) * 100 if required_fields else 0


def format_currency(amount: float) -> str:
    """Format currency for display"""
    if amount >= 1_000_000:
        return f"${amount/1_000_000:.1f}M"
    elif amount >= 1_000:
        return f"${amount/1_000:.0f}K"
    else:
        return f"${amount:.0f}"


def truncate_text(text: str, max_length: int = 100) -> str:
    """Truncate text with ellipsis"""
    if not text or len(text) <= max_length:
        return text
    return text[:max_length-3] + "..."
