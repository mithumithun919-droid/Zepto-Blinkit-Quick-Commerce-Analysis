# Zepto vs Blinkit | Quick Commerce Analytics

![Excel](https://img.shields.io/badge/Excel-Analytics-217346?style=flat-square) ![Python](https://img.shields.io/badge/Python-Backend-3776AB?style=flat-square) ![FastAPI](https://img.shields.io/badge/FastAPI-REST_API-009688?style=flat-square) ![JavaScript](https://img.shields.io/badge/JavaScript-Frontend-F7DF1E?style=flat-square)
## 🚀 Live Analytics Dashboard

[![Live Dashboard](https://img.shields.io/badge/Launch-Live_Dashboard-8A2BE2?style=for-the-badge&logo=render&logoColor=white)](https://zepto-blinkit-analytics.onrender.com)

Explore interactive dashboards, real-time filtering of the dataset,
sales analysis, delivery performance and customer insights.

> Note: The website is hosted on Render's free tier.
> Initial loading may take 50 seconds or more.
> A portfolio-ready, end-to-end data analytics project that compares Zepto and Blinkit using Excel dashboards and a responsive, Python-powered web application.

## Project overview

This project analyses synthetic quick-commerce orders placed throughout 2025 across eight Indian cities. The original Excel workbook contains four interactive analysis pages. The web application reproduces their analytical content and adds shared filters, a searchable data explorer, a dark/light theme and CSV exports. Python recalculates the metrics from the actual cleaned dataset for each filter selection.

This is an independent academic project, not an official report from either company.

## Dataset profile

| Attribute | Value |
|---|---:|
| Raw records | 2,445 |
| Exact duplicate rows in raw data | 45 |
| Cleaned records / unique order IDs | 2,400 |
| Source columns | 15 |
| Cleaned columns | 23 |
| Platforms | 2 |
| Cities | 8 |
| Period | Jan–Dec 2025 |

**Source:** the final submitted `Zepto_Blinkit_Quick_Commerce_Analysis.xlsx`, specifically its `Raw_Data` and `Clean_Data` worksheets. CSV exports preserve the stored data values; Excel serial dates have been converted to ISO text dates. No random replacement dataset was used.

## Dashboard preview

### 01 — Executive overview
Revenue trends, platform contribution, city-level revenue, and weekday orders.

![Excel Executive Overview](assets/excel-sales.png)

### 02 — Delivery performance
Average delivery time, on-time rate, cancellation rate, delivery time bands and city comparison.

![Excel Delivery Performance](assets/excel-delivery.png)

### 03 — Category and product performance
Revenue, units, leading product category, top ten products and discount rates. The captured Excel dashboard is filtered to August; the website opens with all months selected.

![Excel Category Performance](assets/excel-category.png)

### 04 — Customer experience and payments
Rating distribution, payment mode share and time-slot demand.

![Excel Customer Dashboard](assets/excel-customer.png)

## Key findings (all records)

| Metric | Result |
|---|---:|
| Total orders | 2,400 |
| Delivered orders | 2,274 |
| Net revenue | ₹5,60,627.30 |
| Average order value (delivered) | ₹246.54 |
| Zepto net revenue | ₹2,62,248.55 |
| Blinkit net revenue | ₹2,98,378.75 |
| Average delivery time | 11.61 min |
| On-time delivery rate | 59.10% |
| Cancellation rate | 5.25% |
| Average customer rating | 4.37 / 5 |
| UPI share of placed orders | 48.67% |

Blinkit generates 53.2% of net revenue, while Zepto has higher on-time delivery (66.9% versus 52.0%) and a lower average delivery time. Electronics & Accessories is the leading revenue category. Evening is the busiest order time slot (960 orders, 40% of total orders).

## Technology stack

- **Excel** — raw and cleaned tables, calculation engine, summaries, dashboard charts and navigation.
- **Python + FastAPI** — server-side data aggregation, validated filters and REST endpoints.
- **HTML5 + CSS3** — responsive layouts, branded purple/yellow theme and dark/light modes.
- **JavaScript** — dynamic KPIs, interactive SVG charts, filters, search and pagination.
- **CSV** — portable order-level data storage (read-only analytics; no database required).

No external chart library, API key or company account is required.

## Run the website locally (Windows / VS Code)

1. Download or clone the repository and open its root folder in VS Code.
2. Open **Terminal → New Terminal** (PowerShell or Command Prompt).
3. Create a virtual environment and install dependencies:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe app.py
```

4. Open `http://127.0.0.1:5000/` in a browser. Keep the terminal running while using the website. Press `Ctrl+C` to stop the server.

On macOS/Linux, use `python3 -m venv .venv`, `.venv/bin/python -m pip install -r requirements.txt`, and `.venv/bin/python app.py`.

If port 5000 is occupied, set `PORT` to another port or run `python -m uvicorn app:app --port 8000` and open `http://127.0.0.1:8000/`.

## Website features

| Feature | Implementation |
|---|---|
| Four dashboard views | 15 KPI cards and 14 charts, matching the four final Excel dashboard topics |
| Interactive filtering | Platform, City, Category and Month apply to all KPIs and charts in the selected view |
| Data explorer | Server-side filtering, text search and paginated order table |
| Downloads | Filtered CSV, full cleaned CSV, original Excel workbook |
| Theme | Light/dark toggle, responsive design and keyboard-accessible controls |
| API documentation | `/docs` while the server is running |

The website independently computes on-time delivery from `On_Time` and delivered records. Unlike the original Excel monthly delivery trend, the website's monthly trend respects the selected month filter. City charts also respect the city filter. No profit or repeat-customer metric is invented because the source data contains neither operating costs nor customer IDs.

## Repository structure

```text
zepto-blinkit-analytics/
├── app.py                         # FastAPI application and API routes
├── analytics.py                   # Python KPI and chart calculations
├── requirements.txt               # Python dependencies
├── README.md                      # Project documentation
├── GITHUB_SETUP.md                 # Upload and deployment instructions
├── .gitignore
├── data/
│   ├── Zepto_Blinkit_Quick_Commerce_Analysis.xlsx
│   ├── raw_data.csv
│   └── clean_data.csv
├── templates/
│   └── index.html
├── static/
│   ├── css/style.css
│   └── js/app.js
├── assets/                        # Actual Excel dashboard screenshots
├── presentation/
│   └── Zepto_Blinkit_Project_Presentation.pptx
└── tests/test_app.py               # Automated analytics and API tests
```

## KPI methodology

- **Net revenue:** sum of the workbook's `Net_Revenue` field (after discount; cancelled orders are zero in the cleaned data).
- **Average order value:** net revenue divided by number of delivered orders.
- **On-time rate:** delivered orders marked `On_Time = 1` divided by all delivered orders.
- **Cancellation rate:** cancelled orders divided by placed orders.
- **Average delivery time:** mean of recorded delivery minutes for delivered orders.
- **Average rating:** mean of recorded nonblank ratings, excluding unrated orders.
- **Discount rate:** delivered discount amount divided by delivered gross order value.
- **UPI share:** UPI orders divided by all placed orders.

## Data quality and limitations

The original workbook is included unchanged. Its `Calc_Engine` sheet contains `#REF!` formulas in the delivery-filter criteria (cells B52 and B53), so Excel's recalculated delivery dashboard may require repair. The website avoids these broken references by recalculating metrics directly from `Clean_Data`.

The dataset is synthetic and cannot establish real market share, current delivery performance or company profit. Only records with a rating contribute to customer satisfaction metrics; cancelled orders are excluded from delivery-time averages. This is an analysis application, not an ordering or delivery-management service.

## Verification

Run the automated tests from the repository root:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

Six tests cover source counts, headline KPIs, the August category view, combined filters, downloads, and API routes. JavaScript syntax was checked separately. Browser-based interaction and visual testing could not be completed in the build environment because browser navigation was blocked; run locally to check the final interface.

## Presentation

## 📊 Project Presentation

## 📊 Project Presentation

A professional 16-slide presentation covering project objectives, data cleaning, dashboard analysis, business insights and recommendations.

[📥 Download PowerPoint Presentation](presentation/Zepto_Blinkit_Zomato_Style_Presentation.pptx). It covers objectives, data preparation, dashboard pages, platform comparison, full-stack architecture, insights and recommendations.

## Author

Data Analytics Portfolio Project · MS Excel / Python / Web Development

Zepto and Blinkit names are used for educational comparison. All company names and marks belong to their respective owners.
