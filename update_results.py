#!/usr/bin/env python3
"""Fetch Giro d’Italia 2027 results from the official classifications."""

import argparse
import json
import re
import sys
from concurrent.futures import ThreadPoolExecutor
from datetime import date, datetime, timedelta, timezone
from urllib.error import HTTPError, URLError
from urllib.parse import urlparse
from urllib.request import Request, urlopen

from lxml import html

from generate_ics import JSON_PATH, RACE_END, RACE_START

RANKINGS = "https://www.giroditalia.it/en/classifiche/"
VN_TZ = timezone(timedelta(hours=7))
LAST_UPDATE = RACE_END + timedelta(days=6)
OVERALL = {
    "CLGEN": ("pink_jersey", "pink_jersey_total_time"),
    "CLPUNGEN": ("purple_jersey", "purple_jersey_points"),
    "CLGPMGEN": ("blue_jersey", "blue_jersey_points"),
    "CLGENGIO": ("white_jersey", "white_jersey_total_time"),
    "CLSQAGEN": ("team_classification_leader", "team_classification_total_time"),
}


def page_at(url):
    request = Request(url, headers={"User-Agent": "Mozilla/5.0"})
    try:
        with urlopen(request, timeout=20) as response:
            return html.fromstring(response.read(), parser=html.HTMLParser(encoding="utf-8"))
    except (HTTPError, URLError, TimeoutError, html.etree.ParserError) as error:
        print(f"{url}: {error}", file=sys.stderr)
        return None


def text(node, xpath):
    return " ".join(node.xpath(f"normalize-space({xpath})").split())


def current_season(page):
    return page is not None and bool(re.fullmatch(
        r"Rankings of the Giro d['’]Italia 2027", text(page, "//title"), re.I
    ))


def first_result(page, category):
    rows = page.xpath(
        '//*[@data-category=$category]//div[@class="line-table"]',
        category=f"tab-classifica-{category}",
    )
    if not rows:
        return "", ""
    row = rows[0]
    if category == "CLSQAGEN":
        name = text(row, './div[starts-with(@class,"team ")]')
    else:
        if text(row, './/h5[starts-with(@class,"position ")]') != "1":
            return "", ""
        given = text(row, './/div[starts-with(@class,"name ")]')
        family = text(row, './/div[starts-with(@class,"surname ")]')
        name = f"{given} {family}".strip() if family else ""
    value = text(row, './div[starts-with(@class,"tempo ") or starts-with(@class,"punti ")]')
    return name, value


def route_key(route):
    route = route.lower().replace("’", "'").removesuffix(" tudor itt")
    return re.sub(r"\s*(?:>|[–—]| - )\s*", " > ", " ".join(route.split()))


def fetch_stage(row):
    number = row["stage"]
    stage_url = f"{RANKINGS}di-tappa/{number}/"
    page = page_at(stage_url)
    if not current_season(page):
        return {}
    selected = page.xpath('//div[@data-stage=$number and contains(@class,"is-active")]', number=number)
    day = date.fromisoformat(row["date_iso"]).strftime("%d/%m/%Y")
    if not selected or text(selected[0], './/span[@class="label-4"]') != day:
        # Edition-switch banners and SEO titles can change before results do.
        return {}
    if route_key(selected[0].get("data-nometappa", "")) != route_key(row["route"]):
        return {}
    name, value = first_result(page, "ORARR")
    if not name or not value:
        return {}
    return {"stage_winner": name, "stage_winner_time": value, "results_url": stage_url}


def fetch_overall():
    page = page_at(RANKINGS)
    if not current_season(page):
        return None, {}
    links = page.xpath('//a[contains(@class,"single-tab-controller") and normalize-space(.)="stage"]/@href')
    if not links:
        return None, {}
    latest = re.fullmatch(r"/en/classifiche/di-tappa/([1-9][0-9]?)/?", urlparse(links[0]).path)
    if latest is None:
        return None, {}
    result = {}
    for category, (name_field, value_field) in OVERALL.items():
        name, value = first_result(page, category)
        if name:
            result[name_field] = name
            if value:
                result[value_field] = value
    return latest[1], result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--refresh-all", action="store_true", help="Recheck every stage already raced.")
    args = parser.parse_args()
    today = datetime.now(VN_TZ).date()
    if today < RACE_START or (today > LAST_UPDATE and not args.refresh_all):
        print("Ngoài thời gian cập nhật Giro d’Italia 2027.")
        return

    rows = json.loads(JSON_PATH.read_text(encoding="utf-8"))
    raced = [
        row for row in rows if row["stage"] != "-" and date.fromisoformat(row["date_iso"]) <= today
    ]
    latest, standings = fetch_overall()
    candidates = [
        row for row in raced
        if args.refresh_all or row["stage"] == latest or not row.get("stage_winner")
        or date.fromisoformat(row["date_iso"]) >= today - timedelta(days=2)
    ]
    changed = False
    with ThreadPoolExecutor(max_workers=4) as workers:
        for row, result in zip(candidates, workers.map(fetch_stage, candidates)):
            if result and row["stage"] == latest:
                result.update(standings)
            if any(row.get(key) != value for key, value in result.items()):
                row.update(result)
                changed = True
                print(f"Đã cập nhật chặng {row['stage']}.")
    if changed:
        temporary = JSON_PATH.with_suffix(".json.tmp")
        temporary.write_text(json.dumps(rows, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        temporary.replace(JSON_PATH)
    else:
        print("Chưa có kết quả mới.")


if __name__ == "__main__":
    main()
