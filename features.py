import re
from urllib.parse import urlparse

def qty_char(text, char):
    return text.count(char)

def having_ip(url):
    domain = urlparse(url).netloc
    pattern = r'^(\d{1,3}\.){3}\d{1,3}$'
    return 1 if re.match(pattern, domain.split(':')[0]) else 0

def email_in_url(url):
    return 1 if re.search(r'[\w.-]+@[\w.-]+', url) else 0

def url_shortened(url):
    shorteners = (
        r"bit\.ly|goo\.gl|shorte\.st|go2l\.ink|x\.co|ow\.ly|t\.co|tinyurl|tr\.im|"
        r"is\.gd|cli\.gs|tiny\.cc|rb\.gy|cutt\.ly|v\.gd|s\.id"
    )
    return 1 if re.search(shorteners, url) else 0

def extract_features(url):
    parsed = urlparse(url if "://" in url else "http://" + url)
    domain = parsed.netloc
    directory = parsed.path
    features = {
        "qty_dot_url": qty_char(url, '.'),
        "qty_hyphen_url": qty_char(url, '-'),
        "qty_underline_url": qty_char(url, '_'),
        "qty_slash_url": qty_char(url, '/'),
        "qty_questionmark_url": qty_char(url, '?'),
        "qty_equal_url": qty_char(url, '='),
        "qty_at_url": qty_char(url, '@'),
        "length_url": len(url),
        "qty_dot_domain": qty_char(domain, '.'),
        "qty_hyphen_domain": qty_char(domain, '-'),
        "domain_length": len(domain),
        "domain_in_ip": having_ip(url),
        "qty_slash_directory": qty_char(directory, '/'),
        "directory_length": len(directory),
        "tld_present_params": 1 if parsed.query and '.' in parsed.query else 0,
        "qty_params": len(parsed.query.split('&')) if parsed.query else 0,
        "email_in_url": email_in_url(url),
        "url_shortened": url_shortened(url),
    }
    return features
