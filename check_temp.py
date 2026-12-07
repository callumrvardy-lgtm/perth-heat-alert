import requests
from bs4 import BeautifulSoup

NTFY_TOPIC = "bom_temp_v"  # Match your ntfy app topic
THRESHOLD_C = 17.5

url = "https://www.bom.gov.au/wa/observations/perth.shtml"
headers = {"User-Agent": "Mozilla/5.0"}

res = requests.get(url, headers=headers, timeout=15)
soup = BeautifulSoup(res.text, "html.parser")

for tr in soup.select("table tbody tr"):
    th = tr.find("th")
    if th and th.get_text(strip=True) == "Perth":
        cell = tr.find("td", headers=lambda h: h and "high-tmp" in h)
        time_cell = tr.find("td", headers=lambda h: h and "high-tmp-time" in h)
        val = cell.get_text(strip=True) if cell else "-"

        if val != "-" and float(val) >= THRESHOLD_C:
            requests.post(
                f"https://ntfy.sh/{NTFY_TOPIC}",
                data=f"Perth hit {val}°C at {time_cell.get_text(strip=True)}".encode("utf-8"),
                headers={"Title": f"Heat-Off Reached: {val}°C", "Priority": "urgent"},
         
            )
