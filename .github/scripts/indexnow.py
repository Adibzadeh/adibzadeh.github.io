"""Prints the IndexNow request for the pages in public/sitemap.xml changed after the given time.

With no time (first run, or after a history rewrite) every page is listed; with no changed page nothing is printed.
"""
import json
import os
import sys
import xml.etree.ElementTree as ET
from datetime import datetime
from urllib.parse import urlparse

NS = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}


def parse_time(value):
    """Parses an ISO 8601 time, with "Z" or an offset."""
    return datetime.fromisoformat(value.replace("Z", "+00:00"))


since = parse_time(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1] else None
base_url = os.environ["BASE_URL"]
key = os.environ["INDEXNOW_KEY"]

urls = []
for url in ET.parse("public/sitemap.xml").getroot().findall("s:url", NS):
    lastmod = url.findtext("s:lastmod", namespaces=NS)
    if since is None or (lastmod and parse_time(lastmod) > since):
        urls.append(url.findtext("s:loc", namespaces=NS))

if urls:
    print(json.dumps({
        "host": urlparse(base_url).hostname,
        "key": key,
        "keyLocation": f"{base_url}{key}.txt",
        "urlList": urls,
    }))
