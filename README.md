# 🕷️ Price Monitor Scraper

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![BeautifulSoup](https://img.shields.io/badge/BeautifulSoup-4B8BBE?style=for-the-badge&logo=python&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)

---

## The Problem

Online shops change their prices often.
Checking hundreds of products by hand every day is slow and boring.

This project collects product data from a website automatically,
saves it as a clean table, and shows **which prices changed** since the last run.

---

## What It Does

```
1. scraper.py    visit all 50 pages and collect 1,000 products
      │
      ▼
2. pandas        clean the data (prices to numbers, ratings to 1-5)
      │
      ▼
3. data/         save as CSV and Excel, with the date in the file name
      │
      ▼
4. compare.py    compare the two latest files and report changes
```

**Fields collected:** title, price, rating, in stock, product link, date

**Website:** [books.toscrape.com](https://books.toscrape.com), a website made for scraping practice.

---

## Results

- **1,000 products** collected from **50 pages**
- Average price: **£35.07**
- Rating distribution: 1★ 226 · 2★ 196 · 3★ 203 · 4★ 179 · 5★ 196

```text
Page 1: 20 books (total 20)
...
Page 50: 20 books (total 1000)

Done! Total books: 1000
Saved: data/books_2026-12-03.csv
Average price: £ 35.07
```

### Price change report

`compare.py` finds:

- products with a **new price** (with the change in £ and %)
- **new** products
- **removed** products

```text
Old: data/books_2026-12-02.csv
New: data/books_2026-12-03.csv

Price changes: 3
           title_new  price_old  price_new  change  change_pct
A Light in the Attic      55.00      51.77   -3.23        -5.9
          Soumission      60.00      50.10   -9.90       -16.5
  Tipping the Velvet      49.99      53.74    3.75         7.5

Report saved: data/price_changes.csv
```

**How I tested it:** the prices on this practice website never change.
So I copied one day's file, changed 3 prices by hand and deleted 1 product.
The script found all of the changes.
The test file is `data/books_2026-12-02.csv`.

---

## Data Cleaning

| Raw value | Clean value |
|---|---|
| `£51.77` (text) | `51.77` (number) |
| `star-rating Three` | `3` |
| `In stock` | `True` |
| `catalogue/a-light...html` | full URL |

---

## Good Scraping Practice

- **robots.txt checked** before scraping
- **1 second wait** between pages, so the website is not overloaded
- **Timeout** of 10 seconds, so the script does not wait forever
- **User-Agent header** sent with every request
- The script follows the **"next" button** instead of guessing page numbers,
  so it still works if the number of pages changes

---

## How to Run

```bash
git clone https://github.com/maximyellowrock/price-monitor-scraper.git
cd price-monitor-scraper
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

python scraper.py     # collect today's data
python compare.py     # compare with the previous run
```

Run `scraper.py` once a day (for example with cron) to track prices over time.

---

## Files

```text
price-monitor-scraper/
├── scraper.py          collect and clean the data
├── compare.py          find price changes
├── requirements.txt
└── data/
    ├── books_2026-12-03.csv    today's data (1,000 products)
    ├── books_2026-12-03.xlsx   same data in Excel
    ├── books_2026-12-02.csv    test file (3 prices changed by hand)
    └── price_changes.csv       price change report
```

---

## Next Steps

- Send the price change report by email or Telegram
- Run it automatically every day
- Save the history in a database and draw a price chart

---
## 🐧 Environment

Built and tested on **Kubuntu Linux** with **Python 3** in a virtual environment (`venv`), using **VS Code**.

On Linux, set it up like this:
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Author

**Maxim Irinov**
