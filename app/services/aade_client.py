import re
import requests
from bs4 import BeautifulSoup
from app.config import FIELD_MAP
from datetime import datetime


def fetch_aade_data(url: str) -> dict:
    response = requests.get(url, timeout=10)
    response.raise_for_status()

    soup = BeautifulSoup(response.content, "html.parser")
    data = {}

    # Find the table that contains class "info"
    table = soup.find("table", class_=lambda x: x and "info" in x.split())
    if not table:
        return {}

    rows = table.find_all("tr")
    for row in rows:
        cols = row.find_all("td")
        if len(cols) != 2:
            continue

        key = cols[0].get_text(strip=True)

        # First try to get <input value="...">
        input_tag = cols[1].find("input")
        if input_tag and input_tag.get("value"):
            value = input_tag["value"].strip()
        else:
            value = cols[1].get_text(strip=True)

        print(f"{key}: {value}")

        data[key] = value

    return map_aade_fields(data)

def map_aade_fields(data: dict) -> dict:
    def clean_amount(value):
        if not value:
            return None
        
        match = re.search(r"[\d.,]+", value)
        if not match:
            return None

        num_str = match.group(0).replace(",", ".")
        try:
            return float(num_str)
        except ValueError:
            return None
        
    def parse_date(value):
        if not value:
            return None

        value = value.strip()
        formats = ["%Y-%m-%d %H:%M", "%Y-%m-%d", "%d/%m/%Y", "%d/%m/%Y %H:%M"]
        for fmt in formats:
            try:
                return datetime.strptime(value, fmt)
            except ValueError:
                continue
        return None
    
    def first_available(keys):
        for key in keys:
            value = data.get(key)
            if value not in (None, ""):
                return value
        return None

    mapped = {}
    for field, config in FIELD_MAP.items():
        value = first_available(config["keys"])

        if config["type"] == "float":
            value = clean_amount(value)
        elif config["type"] == "date":
            value = parse_date(value)
        
        
        mapped[field] = value

    return mapped