"""Configuration for PV news scraper — site lists, keywords, constants."""

# === Keywords for filtering (case-insensitive) ===

MOUNTING_KEYWORDS = [
    # English
    "mounting", "tracker", "racking", "fixed-tilt", "fixed tilt",
    "single-axis", "single axis", "dual-axis", "dual axis",
    "ground-mount", "ground mount", "rooftop mount",
    "solar structure", "PV structure", "mounting structure",
    "tracking system", "solar tracking",
    # Chinese
    "光伏支架", "跟踪支架", "跟踪器", "固定支架",
    "安装结构", "支架系统", "跟踪系统",
]

COMPANY_KEYWORDS = [
    # English
    "product launch", "new product", "new facility", "expansion",
    "contract", "partnership", "acquisition", "merger",
    "shipment", "installed", "deployment", "pipeline",
    "patent", "innovation", "R&D",
    # Chinese
    "新品", "发布", "签约", "项目", "合作", "收购", "出货",
    "扩产", "创新", "专利",
]

# === Request settings ===
REQUEST_TIMEOUT = 15  # seconds per site
USER_AGENT = (
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
    "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0.0.0 Safari/537.36"
)
MAX_RETRIES = 1

# === Output ===
CSV_FILE = "data/pv_news.csv"
LOG_FILE = "logs/scraper.log"
CSV_HEADERS = [
    "date", "source", "title", "url", "summary",
    "keywords_matched", "category",
]

# === Site definitions ===

# News sites with known RSS feeds
RSS_SITES = [
    {
        "name": "PV Magazine",
        "url": "https://www.pv-magazine.com/feed/",
    },
    {
        "name": "Solar Power World",
        "url": "https://www.solarpowerworldonline.com/feed/",
    },
    {
        "name": "Solar Industry Mag",
        "url": "https://solarindustrymag.com/feed/",
    },
    {
        "name": "CleanTechnica",
        "url": "https://cleantechnica.com/feed/",
    },
    {
        "name": "PV Tech",
        "url": "https://www.pv-tech.org/feed/",
    },
    {
        "name": "Taiyang News",
        "url": "https://taiyangnews.info/feed/",
    },
    {
        "name": "Solar Builder Mag",
        "url": "https://solarbuildermag.com/feed/",
    },
    {
        "name": "Greentech Media",
        "url": "https://www.greentechmedia.com/feed",
    },
]

# Sites to scrape via HTML (news section / blog)
HTML_SITES = [
    {
        "name": "SEIA News",
        "url": "https://seia.org/news/",
        "article_selector": "article a, .news-item a, .post a",
    },
    {
        "name": "IEA",
        "url": "https://www.iea.org/newsroom",
        "article_selector": "a[href*='/news/'], .article a, .news-item a",
    },
    {
        "name": "Photon Info",
        "url": "https://www.photon.info/en/news",
        "article_selector": "article a, .news-list a, h3 a",
    },
    {
        "name": "GameChange Solar",
        "url": "https://www.gamechangesolar.com/news",
        "article_selector": "article a, .news-item a, .blog-post a",
    },
    {
        "name": "TrinaTracker",
        "url": "https://www.trinasolar.com/en-glb/trinatracker",
        "article_selector": "a[href*='news'], a[href*='article'], .news-item a",
    },
    {
        "name": "Arctech Solar",
        "url": "https://en.arctechsolar.com/news",
        "article_selector": "a[href*='news'], a[href*='article'], .post a",
    },
    {
        "name": "Array Technologies",
        "url": "https://arraytechinc.com/news/",
        "article_selector": "article a, .news-item a, .post a",
    },
    {
        "name": "Nextracker",
        "url": "https://nextpower.com/news",
        "article_selector": "a[href*='news'], a[href*='article'], .post a",
    },
    {
        "name": "PV Hardware",
        "url": "https://pvhardware.com/news/",
        "article_selector": "article a, .news-item a, .post a",
    },
    {
        "name": "Nevados Solar",
        "url": "https://nevados.solar/news/",
        "article_selector": "article a, .news-item a, .blog-post a",
    },
    {
        "name": "PV Tracker",
        "url": "https://pv-tracker.de/en/news/",
        "article_selector": "article a, .news-item a, .post a",
    },
    {
        "name": "Soltigua",
        "url": "https://www.soltigua.com/news/",
        "article_selector": "article a, .news-item a, .blog-post a",
    },
    {
        "name": "Axial Structural",
        "url": "https://www.axialstructural.com/en/news/",
        "article_selector": "article a, .news-item a, .post a",
    },
    {
        "name": "Schletter Group",
        "url": "https://www.schletter-group.com/en-US/news",
        "article_selector": "article a, .news-item a, .post a",
    },
    {
        "name": "Valmont Solar",
        "url": "https://www.valmontsolar.com/news/",
        "article_selector": "article a, .news-item a, .post a",
    },
    {
        "name": "Ideematec",
        "url": "https://www.ideematec.com/en/news/",
        "article_selector": "article a, .news-item a, .post a",
    },
    {
        "name": "Antai Solar",
        "url": "https://www.antaisolar.com/news/",
        "article_selector": "article a, .news-item a, .post a",
    },
]
