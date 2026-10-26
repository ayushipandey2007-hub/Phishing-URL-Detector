from urllib.parse import urlparse

def check_url(url):
    suspicious_signs = []
    parsed = urlparse(url)
    hostname = parsed.hostname or ""

    if parsed.scheme != "https":
        suspicious_signs.append("Website does not use HTTPS")

    if "@" in url:
        suspicious_signs.append("URL contains the @ symbol")

    if hostname.count(".") >= 4:
        suspicious_signs.append("URL has many subdomains")

    if "-" in hostname:
        suspicious_signs.append("Domain contains a hyphen")

    return suspicious_signs 
