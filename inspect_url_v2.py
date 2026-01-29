import requests
from bs4 import BeautifulSoup

url = "https://ice.ntp.niehs.nih.gov/DATASETDESCRIPTION"
try:
    response = requests.get(url, verify=False)
    soup = BeautifulSoup(response.content, 'html.parser')
    
    # Check for buttons or specific classes
    buttons = soup.find_all('button')
    for btn in buttons:
        print(f"Button: {btn.text.strip()}")

    # Print all links to see structure
    for link in soup.find_all('a'):
        href = link.get('href')
        text = link.text.strip()
        print(f"Link: {text} -> {href}")
        
except Exception as e:
    print(e)
