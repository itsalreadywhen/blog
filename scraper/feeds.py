FEEDS = [
    # Threat intel & advisories
    {"name": "CISA Advisories", "url": "https://www.cisa.gov/cybersecurity-advisories/all.xml", "category": "advisory"},
    {"name": "US-CERT", "url": "https://www.cisa.gov/uscert/ncas/alerts.xml", "category": "advisory"},
    # NVD CVEs removed 2026-12-09: NVD retired its RSS feed (404); it never delivered an article.

    # News
    {"name": "Krebs on Security", "url": "https://krebsonsecurity.com/feed/", "category": "news"},
    {"name": "The Hacker News", "url": "https://feeds.feedburner.com/TheHackersNews", "category": "news"},
    {"name": "Bleeping Computer", "url": "https://www.bleepingcomputer.com/feed/", "category": "news"},
    {"name": "Dark Reading", "url": "https://www.darkreading.com/rss.xml", "category": "news"},
    {"name": "SecurityWeek", "url": "https://feeds.feedburner.com/securityweek", "category": "news"},
    {"name": "Schneier on Security", "url": "https://www.schneier.com/feed/atom/", "category": "analysis"},

    # Threat research
    {"name": "Recorded Future", "url": "https://www.recordedfuture.com/feed", "category": "research"},
    {"name": "Malwarebytes Labs", "url": "https://www.malwarebytes.com/blog/feed/", "category": "research"},
    {"name": "Google Project Zero", "url": "https://googleprojectzero.blogspot.com/feeds/posts/default", "category": "research"},
]
