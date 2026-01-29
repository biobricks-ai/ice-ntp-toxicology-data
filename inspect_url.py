import requests
from bs4 import BeautifulSoup
import sys

url = "https://ice.ntp.niehs.nih.gov/DATASETDESCRIPTION"
try:
    response = requests.get(url, verify=False) # NTP sometimes has cert issues or redirection
    print(f"Status Code: {response.status_code}")
    soup = BeautifulSoup(response.content, 'html.parser')
    for link in soup.find_all('a'):
        href = link.get('href')
        text = link.text.strip()
        if href and ('zip' in href or 'csv' in href or 'xlsx' in href or 'tar' in href):
            print(f"Found link: {text} -> {href}")
except Exception as e:
    print(e)
