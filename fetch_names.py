import json
import requests
from logger import py_log
from country_mapper import normalize_country

# RandomUser API endpoint and headers
RANDOMUSER_URL = "https://randomuser.me/api/"
HEADERS = {
    "User-Agent": "MultitoolNameFetcher/1.0 (+https://example.local)"
}

def fetch_names(count=100, nats='us'):
    nats = normalize_country(nats)

    py_log(f"Names Nation: {nats}")
    
    # Request extra to reduce duplicates after de-duplication
    requested = max(count * 2, count)
    params = {
        "results": requested,
        "inc": "name",
        "noinfo": "1",
        "nat": nats,
    }
    r = requests.get(RANDOMUSER_URL, params=params, timeout=10, headers=HEADERS)
    r.raise_for_status()
    data = r.json()

    first_names = set()
    last_names = set()
    for item in data.get("results", []):
        name = item.get("name", {})
        first = name.get("first")
        last = name.get("last")
        if first:
            first_names.add(first)
        if last:
            last_names.add(last)
    return sorted(first_names)[:count], sorted(last_names)[:count]

def save_json(first_names, last_names):
    data = {
        "first_names": first_names,
        "last_names": last_names
    }
    with open("names.json", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

def create_names_file(nats):
    py_log(f"First and Last Names Fetcher started")
    first_names, last_names = fetch_names(1000, nats)
    py_log(f"{len(first_names)} First names found")

    py_log("Fetching last names...")
    py_log(f"{len(last_names)} Last names found")

    save_json(first_names, last_names)
    py_log("names.json created successfully")