import base64
import ipaddress
from urllib.parse import parse_qs, urlencode, urlparse, urlunparse


# 1. urllib.parse: Parsing, modifying, and building URLs safely
print("--- 1. URL Parsing & Query Building ---")
raw_url = "https://api.example.com/v2/search?q=python+async&page=1&sort=desc"
parsed = urlparse(raw_url)
params = parse_qs(parsed.query)
print("Scheme:", parsed.scheme, "| Host:", parsed.netloc, "| Path:", parsed.path)
print("Parsed query params:", params)

# Build an updated URL with new parameters
new_query = urlencode({"q": "python patterns", "page": 2, "limit": 25})
rebuilt_url = urlunparse(parsed._replace(query=new_query))
print("Rebuilt URL:", rebuilt_url)

print()

# 2. base64: URL-safe encoding & decoding
print("--- 2. Base64 URL-Safe Encoding ---")
payload = "user=aditya&role=admin&day=49".encode("utf-8")
encoded_token = base64.urlsafe_b64encode(payload).decode("ascii")
decoded_text = base64.urlsafe_b64decode(encoded_token).decode("utf-8")
print("Encoded token:", encoded_token)
print("Decoded text:", decoded_text)

print()

# 3. ipaddress: Subnet math & IP validation
print("--- 3. IPv4 Subnet & Address Validation ---")
subnet = ipaddress.ip_network("192.168.10.0/29")
print("Network:", subnet, "| Netmask:", subnet.netmask, "| Total hosts:", subnet.num_addresses - 2)
print("Usable hosts:", [str(ip) for ip in subnet.hosts()])

for candidate in ["192.168.10.4", "10.0.0.1", "invalid-ip"]:
    try:
        ip_obj = ipaddress.ip_address(candidate)
        in_subnet = ip_obj in subnet
        print(f"  {candidate} -> valid IPv{ip_obj.version}, in subnet? {in_subnet}")
    except ValueError:
        print(f"  {candidate} -> invalid IP address")
