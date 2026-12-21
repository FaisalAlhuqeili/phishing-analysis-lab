import re
import sys
from email import policy
from email.parser import BytesParser
from urllib.parse import urlparse

with open(sys.argv[1], "rb") as file:
    message = BytesParser(policy=policy.default).parse(file)

sender = message.get("From", "")
reply_to = message.get("Reply-To", "")
body = message.get_body(preferencelist=("plain",))
content = body.get_content() if body else ""

print("Phishing Email Analysis")
print("=" * 30)
print("From:", sender)
print("Reply-To:", reply_to)
print("Subject:", message.get("Subject"))

if reply_to and reply_to != sender:
    print("Review: From and Reply-To differ")

urls = re.findall(r'https?://[^\s<>"]+', content)

for url in urls:
    parsed = urlparse(url)
    print("\nURL:", url)
    print("Domain:", parsed.hostname)
    if parsed.scheme == "http":
        print("Warning: Unencrypted HTTP")
    if "verify" in parsed.path.lower():
        print("Review: Verification-related path")

print("\nTotal URLs:", len(urls))
print("Manual investigation required.")
