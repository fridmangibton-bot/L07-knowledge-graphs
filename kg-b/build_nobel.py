"""Build nobel.xlsx from two Wikipedia pages.

uv run --with pandas --with lxml --with openpyxl --with requests python build_nobel.py
"""
import re
import sys
import unicodedata
from datetime import date
from pathlib import Path

import lxml.html
import openpyxl
import pandas as pd
import requests
from openpyxl.worksheet.table import Table, TableStyleInfo

sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent
URL_COUNTRY = "https://en.wikipedia.org/wiki/List_of_Nobel_laureates_by_country"
URL_LIST = "https://en.wikipedia.org/wiki/List_of_Nobel_laureates"
HEADERS = {"User-Agent": "nobel-xlsx-builder/1.0 (python-requests)"}

# Wikipedia name -> name in countries.xlsx
RENAME = {
    "Russia/ USSR": "Russia",
    "Russia and Soviet Union": "Russia",
    "Czechia": "Czech Republic",
    "East Timor": "Timor-Leste",
    "China, People's Republic of": "China",
    # section lists people born in mainland China under Republic of China rule
    "China, Republic of": "China",
    "Congo, Democratic Republic": "Democratic Republic of the Congo",
    "Myanmar (Burma)": "Myanmar",
}


def fetch(url):
    response = requests.get(url, headers=HEADERS, timeout=60)
    response.raise_for_status()
    doc = lxml.html.fromstring(response.content)
    for junk in doc.xpath('//style|//sup[contains(@class,"reference")]'):
        junk.drop_tree()
    return doc


def clean(text):
    text = re.sub(r"\[[^\]]*\]|\(\d\)", "", text)
    return " ".join(text.split()).strip(" ;")


def plain(text):
    text = unicodedata.normalize("NFKD", text)
    return "".join(c for c in text if not unicodedata.combining(c)).lower()


valid = {
    row[0]
    for row in openpyxl.load_workbook(HERE.parent / "kg-a" / "countries.xlsx", read_only=True)["Info"]
    .iter_rows(min_row=2, values_only=True)
}
by_country_doc = fetch(URL_COUNTRY)
list_doc = fetch(URL_LIST)

# --- ByCountry: the summary table; the first number is laureates, "(n)" is prizes
by_country, skipped = [], []
table = by_country_doc.xpath('//table[contains(@class,"wikitable")]')[0]
for tr in table.xpath(".//tr")[1:]:
    cells = [clean(c.text_content()) for c in tr.xpath("./th|./td")]
    if not cells:
        continue
    name = RENAME.get(cells[0], cells[0])
    number = re.fullmatch(r"(\d+)(?: \(\d+\))?", cells[1])
    if name not in valid:
        skipped.append((cells[0], cells[1]))
        continue
    # a range such as "1-6" is not a number: leave the cell empty
    by_country.append((name, int(number[1]) if number else None))
    if not number:
        print(f"No single number for {name}: page says {cells[1]!r}, left empty")

# --- country sections: "Name[*], [notes,] Category, Year"
entries, section = [], None
for el in by_country_doc.xpath("//h2|//h3|//li"):
    if el.tag in ("h2", "h3"):
        section = el.text_content().strip() if el.tag == "h3" else None
        continue
    if not section:
        continue
    text = clean(el.text_content())
    match = re.search(r"(Physics|Chemistry|Physiology or Medicine|Literature|Peace|Economics),? (\d{4})", text)
    if not match or int(match[2]) < 2000:
        continue
    name = text.split(",")[0]
    entries.append({
        "country": RENAME.get(section, section),
        "name": name.rstrip("*").strip(),
        "birth_only": name.endswith("*"),
        "titles": {a.get("title") for a in el.xpath(".//a")} - {None},
        "category": "Economic Sciences" if match[1] == "Economics" else match[1],
        "year": int(match[2]),
        "used": False,
    })

# --- Laureates: the year x category table, 2000 to today
laureates = []
table = list_doc.xpath('//table[contains(@class,"wikitable")]')[0]
rows = table.xpath(".//tr")
categories = [clean(c.text_content()).replace("Physiologyor", "Physiology or") for c in rows[0].xpath("./th|./td")][1:]
for tr in rows[1:]:
    cells = tr.xpath("./th|./td")
    year_text = clean(cells[0].text_content())
    if not year_text.isdigit() or not 2000 <= int(year_text) <= date.today().year:
        continue
    assert len(cells) == 7, f"unexpected layout in {year_text}"
    for category, cell in zip(categories, cells[1:]):
        titles = {clean(a.text_content()): a.get("title") for a in cell.xpath(".//a")}
        for name in filter(None, (clean(p) for p in cell.text_content().split(";"))):
            if name != "—":
                laureates.append((name, int(year_text), category, titles.get(name)))

result, no_country = [], []
for name, year, category, title in laureates:
    same_prize = [e for e in entries if e["year"] == year and e["category"] == category]
    surname = plain(re.sub(r" Jr\.$", "", name)).split()[-1]
    hits = [
        e for e in same_prize
        if title in e["titles"] or plain(e["name"]) == plain(name) or surname in plain(e["name"]).split()
    ]
    for e in hits:
        e["used"] = True
    # prefer listings that are more than a birthplace (no asterisk)
    chosen = [e for e in hits if not e["birth_only"]] or hits
    countries = sorted({e["country"] for e in chosen if e["country"] in valid})
    if not countries:
        no_country.append(f"{name} ({category} {year})")
    result += [(name, year, category, c) for c in countries or [None]]

# --- ByCategory: each award counted once, however many country rows it has
counts = pd.Series([category for _, _, category, _ in laureates]).value_counts()
by_category = [(c, int(counts.get(c, 0))) for c in categories]

today = date.today()
sources = [
    ("ByCountry", URL_COUNTRY, today),
    ("Laureates", URL_LIST, today),
    ("Laureates", URL_COUNTRY, today),
    ("ByCategory", URL_LIST, today),
]

wb = openpyxl.Workbook()
wb.remove(wb.active)
for title, header, data, widths in [
    ("ByCountry", ["Country", "Laureates"], by_country, [36, 12]),
    ("Laureates", ["Name", "Year", "Category", "Country"], result, [52, 8, 24, 32]),
    ("ByCategory", ["Category", "Count"], by_category, [24, 10]),
    ("Sources", ["Sheet", "URL", "Retrieved"], sources, [14, 70, 13]),
]:
    ws = wb.create_sheet(title)
    ws.append(header)
    for row in data:
        ws.append(row)
    for letter, width in zip("ABCD", widths):
        ws.column_dimensions[letter].width = width
    ws.freeze_panes = "A2"
    table = Table(displayName=f"tbl{title}", ref=f"A1:{'ABCD'[len(header) - 1]}{len(data) + 1}")
    table.tableStyleInfo = TableStyleInfo(name="TableStyleMedium2", showRowStripes=True)
    ws.add_table(table)
for cell in wb["Sources"]["C"][1:]:
    cell.number_format = "yyyy-mm-dd"
# note below tblSources, after a blank row, so the table keeps its three columns
wb["Sources"].cell(
    row=len(sources) + 3,
    column=1,
    value="Note: in Laureates, a laureate with two or more countries has one row per country. "
          "Count unique Name + Year + Category, not rows.",
)
wb.save(HERE / "nobel.xlsx")

print("Left out of ByCountry (not in countries.xlsx):", skipped)
print("Laureates without a country:", no_country)
print("Section entries 2000+ matching no laureate:",
      [(e["name"], e["year"], e["country"]) for e in entries if not e["used"]])
print(f"Distinct laureate awards 2000+: {len(laureates)}")
check = openpyxl.load_workbook(HERE / "nobel.xlsx")
for ws in check:
    (name, ref), = ws.tables.items()
    print(f"{ws.title}: {len(ws[ref]) - 1} rows ({name})")
bad = {r[0] for r in check["ByCountry"].iter_rows(min_row=2, values_only=True)}
bad |= {r[3] for r in check["Laureates"].iter_rows(min_row=2, values_only=True) if r[3]}
print("Country names not in countries.xlsx:", sorted(bad - valid))
