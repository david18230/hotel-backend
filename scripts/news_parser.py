from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime

import feedparser
from matplotlib.pyplot import title
import json


urls = [
    "https://lenta.ru/rss/news",
    "https://www.tourdom.ru/rss/",
    "https://ratanews.ru/rss/"
]

news_list = []
week_ago = datetime.now(timezone.utc) - timedelta(days=7)
keywords = ["отель", "туризм", "путешеств", "сочи", "гостиниц", "курорт", "пляж", "bounty"]
for url in urls:
    feed = feedparser.parse(url)
    for entry in feed.entries:
        pub_date = parsedate_to_datetime(entry.published)
        if pub_date < week_ago:
            continue
        title_lower = entry.title.lower()
        if any(word in title_lower for word in keywords):
            news_list.append({
                "title": entry.title,
                "link": entry.link,
                "date": pub_date.strftime("%d.%m.%Y")
            })
with open("news.json", "w", encoding="utf-8") as f:
    json.dump(news_list, f, ensure_ascii=False, indent=2)