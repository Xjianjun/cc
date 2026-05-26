#!/bin/bash
cd "$(dirname "$0")/.."
source venv/bin/activate
python news_scraper/main.py
