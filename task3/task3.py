import requests
import re

url = "https://www.python.org"

# Fetch webpage
response = requests.get(url)
html = response.text

# Extract <title> using regex
match = re.search(r"<title>(.*?)</title>", html, re.IGNORECASE)
if match:
    title = match.group(1)
    print("Page Title:", title)
    
    # Save to file
    with open("web_title.txt", "w") as f:
        f.write(title)
else:
    print(" Could not find page title.")
