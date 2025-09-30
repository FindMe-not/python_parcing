# Books Parser

A website parser for [Books to Scrape](http://books.toscrape.com).  
The script collects information about books and saves it to a CSV: Name, Price, Amount of Stars, Link, Availability, Category and Image URL.

---

## Requirements

- Python 3.8+
- Libraries: `requests`, `beautifulsoup4`

---

## Installing Dependencies

Make sure Python is installed, then install the required libraries:

```bash
pip install requests beautifulsoup4
```

## Run project

```bash
parcing.py
```

## Example Content CSV

| Name         | Price  | Amount of Stars | Link                                     | Availability            | Category| Image                                                             |
|--------------|--------|-----------------|------------------------------------------|-------------------------|---------|-------------------------------------------------------------------|
| Example Book | £51.77 | 3/5             | http://books.toscrape.com/.../index.html | In stock (22 available) | Poetry  | http://books.toscrape.com/.../fe72f0532301ec28892ae79a629a293c.jpg|
 