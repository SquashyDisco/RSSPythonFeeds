import requests
import xml.etree.ElementTree as ET
from colorama import Fore, Back, Style
from datetime import date

today = date.today()
print("\n")
print(Fore.BLUE + 'WEATHER FORECAST FOR MILTON KEYNES AS OF', today)
print("\n")

rss_feed_url = "https://weather-broker-cdn.api.bbci.co.uk/en/forecast/rss/3day/2642465"

response = requests.get(rss_feed_url)
rss_feed = response.content

root = ET.fromstring(rss_feed)

def extract_text(element):
    if element is not None:
        return element.text
    return None

items = root.findall('.//item')
for item in items:
    title = extract_text(item.find('title'))
    link = extract_text(item.find('link'))
    description = extract_text(item.find('description'))
    
    print(Fore.GREEN + f"{title}")
    print(Style.RESET_ALL)
    print(f"{description}")

    print("\n")


