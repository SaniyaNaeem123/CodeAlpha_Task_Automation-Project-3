import requests
import re

url = "https://example.com"  

response = requests.get(url)


match = re.search(r'<title>(.*?)</title>', response.text, re.IGNORECASE)

if match:
    title = match.group(1)
    with open("webpage_title.txt", "w") as file:
        file.write(title)
    print("Title saved:", title)
else:
    print("No title found.")
