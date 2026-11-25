<div align="center">
  <img src="./app/static/logo/bhavani-seeds.jpg" alt="Bhavani Agro POS logo" width="130" />
  <h1>Bhavani Agro POS</h1>
  <p><strong>A browser-based point-of-sale system for agricultural retail stores.</strong></p>
</div>

---

## Overview

Bhavani Agro POS is a Flask application for managing day-to-day agricultural retail operations. It combines billing, inventory, purchases, customers, suppliers, reports, and printable invoices in one simple web interface.

The app uses SQLAlchemy with SQLite by default, server-rendered Jinja templates, Bootstrap 5 for the responsive UI, Bootstrap Icons for navigation, and ReportLab for PDF generation.

## Features

- **Dashboard** with today's sales, today's purchases, profit, inventory value, sale count, recent sales, and quick actions.
- **Billing / POS** with a client-side cart, customer selection, payment method, discount, GST, stock decrement, and invoice numbers.
- **Sales history** with invoice details and downloadable PDF invoices.
- **Recent transactions PDF** with a formatted table of the latest sales and the Bhavani Agro logo.
- **Purchases** with supplier selection, cart-based entry, GST, discount, stock increment, and purchase order numbers.
- **Products and inventory** with SKU, category, MRP, stock, min/max stock, supplier, batch, expiry, and GST details.
- **Inventory insights** including low stock, upcoming expiry, and in-stock percentage.
- **Customers and suppliers** with add, list, and edit screens.
- **Reports dashboard** with revenue cards, daily/monthly/yearly charts, recent sales, and recent purchases.
- **Account settings** for updating the current user's full name and email.
- **Light and dark themes** persisted in the browser using `localStorage`.
- **Responsive layout** with a mobile-friendly sidebar and readable table layouts.
- **Seeded admin user and demo products** for quick local setup.

## Tech stack

| Layer | Technology |
| --- | --- |
| Backend | Flask 3.0.3 |
| Authentication | Flask-Login 0.6.3, Flask-WTF 1.3.0 |
| Database | SQLAlchemy 2.0.50, Flask-SQLAlchemy 3.1.1, SQLite |
| Migrations | Flask-Migrate 4.1.0 |
| Forms | WTForms 3.2.1, email-validator 2.3.0 |
| Templates | Jinja2 3.1.6 |
| PDF generation | ReportLab 4.4.10 |
| Frontend | Bootstrap 5.3.3, Bootstrap Icons 1.11.1, Chart.js, Inter font |
| Configuration | python-dotenv 1.2.2 |
| Testing | pytest / unittest |

## Requirements

- Python **3.10+**
- pip
- A modern browser

> The source uses Python 3.10+ type syntax, so Python 3.8/3.9 is not sufficient even though some older setup notes mention it.

## Quick start on Windows

The easiest way to run the project is the included `run.bat` launcher.

```bat
run.bat
```

It will:

1. Detect Python from `py -3` or `python`.
2. Create `.venv` if it does not exist.
3. Install packages from `requirements.txt`.
4. Start the app at `http://127.0.0.1:5000`.
5. Open the browser automatically.

To start without opening a browser:

```bat
run.bat --no-browser
```

## Manual setup

From the project root:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python run.py
```

Then open:

```text
http://127.0.0.1:5000
```

On macOS/Linux, activate the environment with:

```bash
source .venv/bin/activate
```

## Default login

The app seeds a default administrator on first startup.

| Field | Value |
| --- | --- |
| Username | `admin` |
| Password | `admin123` |
| Email | `admin@bhavaniagro.com` |
| Full name | `Bhavani Admin` |

Change this password before using the application outside local development.

## Configuration

Configuration is read from `config.py` and environment variables.

| Variable | Default | Purpose |
| --- | --- | --- |
| `SECRET_KEY` | `dev-secret-key` | Flask session signing key. Set a strong value in production. |
| `DATABASE_URL` | `sqlite:///instance/bhavani_agro_pos.sqlite3` | SQLAlchemy database connection string. |

Example PowerShell usage:

```powershell
$env:SECRET_KEY = "replace-with-a-long-random-value"
$env:DATABASE_URL = "sqlite:///instance/bhavani_agro_pos.sqlite3"
python run.py
```

Available config names in `config.py`:

- `development` — debug enabled, default for `run.py`.
- `production` — debug disabled.
- `testing` — in-memory SQLite database.

## Database and seed data

- Default SQLite database: `instance/bhavani_agro_pos.sqlite3`.
- Tables are created automatically at startup with `db.create_all()`.
- A default admin user and demo products are added by `seed_default_admin()`.
- Flask-Migrate is initialized, but no migration history is included in this repository.
- The reports module currently uses SQLite date functions, so SQLite is the safest database choice.

Main tables:

- `users`
- `products`
- `customers`
- `suppliers`
- `sales`
- `sale_items`
- `purchases`
- `purchase_items`

## Main routes

| Area | Route | Description |
| --- | --- | --- |
| Auth | `/login` | Sign in |
| Auth | `/logout` | Sign out |
| Auth | `/register` | Registration screen |
| Dashboard | `/`, `/dashboard` | Main dashboard |
| Inventory | `/inventory` | Inventory overview |
| Products | `/products` | Product list |
| Products | `/products/add` | Add product |
| Customers | `/customers` | Customer list |
| Customers | `/customers/add` | Add customer |
| Customers | `/customers/edit/<id>` | Edit customer |
| Suppliers | `/suppliers` | Supplier list |
| Suppliers | `/suppliers/add` | Add supplier |
| Suppliers | `/suppliers/edit/<id>` | Edit supplier |
| Sales | `/billing` | Create a sale |
| Sales | `/sales` | Sales history |
| Sales | `/sales/<id>` | Invoice detail |
| Sales | `/sales/<id>/pdf` | Download one invoice PDF |
| Sales | `/sales/recent-transactions.pdf` | Download recent transactions PDF |
| Purchases | `/purchase/new` | Create a purchase |
| Purchases | `/purchase` | Purchase history |
| Reports | `/reports` | Reports dashboard |
| Settings | `/settings` | Update account details |

## Common workflows

### Create a sale

1. Open **Billing** from the sidebar.
2. Select a customer or enter a walk-in customer name.
3. Add products to the cart and adjust quantities.
4. Choose the payment method, discount, and GST rate.
5. Submit the sale.
6. Open the invoice from sales history or download it as PDF.

### Create a purchase

1. Open **New Purchase** from the sidebar.
2. Optionally select a supplier.
3. Add products and quantities to the cart.
4. Set payment method, discount, and GST rate.
5. Submit the purchase; product stock will increase.
6. View the order in purchase history.

### Generate PDFs

- Invoice PDFs are generated at runtime with the Bhavani Agro logo, invoice metadata, bill-to details, line items, totals, and a thank-you note.
- The recent transactions PDF includes the logo, report metadata, and a formatted sales table.
- PDFs are returned as downloadable attachments and do not write temporary files.

### Use reports

- The reports page shows revenue and sales summary cards.
- Charts can be sliced with the 7/14/30 day, 3/6/12 month, and 5/10/15 year selectors.
- Recent sales and recent purchases are shown in readable, responsive tables.

## Project structure

```text
POS-System/
├── app/
│   ├── auth/              # Login, logout, registration
│   ├── dashboard/         # Dashboard page and metrics
│   ├── inventory/         # Stock overview
│   ├── products/          # Product routes
│   ├── customers/         # Customer routes and forms
│   ├── suppliers/         # Supplier routes and forms
│   ├── sales/             # Billing, sales history, PDF routes
│   ├── purchases/         # Purchase history and new purchase
│   ├── reports/           # Reports dashboard
│   ├── settings/          # Account settings
│   ├── models/            # SQLAlchemy models
│   ├── services/          # Business logic and PDF generation
│   ├── utils/             # Seed helper
│   ├── templates/         # Jinja templates
│   ├── static/
│   │   ├── css/           # Layout, theme, and page styles
│   │   ├── js/            # Cart, theme, and UI helpers
│   │   └── logo/          # Bhavani Agro logo used in UI and PDFs
│   └── __init__.py        # App factory and startup setup
├── instance/              # Local SQLite database
├── tests/                 # unittest/pytest test suite
├── config.py              # Config classes
├── run.py                 # Development entry point
├── run.bat                # Windows launcher
├── requirements.txt       # Pinned dependencies
└── README.md              # This file
```

## Testing

Install pytest if it is not already available:

```powershell
python -m pip install pytest
```

Run the suite:

```powershell
python -m pytest
```

Or use standard unittest discovery:

```powershell
python -m unittest discover -s tests
```

The suite covers authentication redirects, protected pages, purchase creation, dashboard purchase totals, invoice PDF downloads, and recent transactions PDF downloads.

## Development notes

- `run.py` starts Flask with `debug=True` and binds to `0.0.0.0:5000`; use it for development only.
- Bootstrap, Bootstrap Icons, Google Fonts, and Chart.js are loaded from CDNs, so an internet connection is needed for the full UI styling and charts.
- The role field exists on users, but role-based authorization is not enforced yet.
- The registration route currently stores a placeholder password hash; use the seeded admin until registration is hardened.
- Export and barcode buttons shown on some list pages are UI placeholders without implemented handlers.
- Do not commit real secrets, production databases, or virtual environment files.

## Contributing

1. Create a feature branch from `main`.
2. Make your changes with focused commits.
3. Run `python -m pytest` before opening a pull request.
4. Merge through a pull request after review.

## Repository

Clone the project:

```bash
git clone https://github.com/meetpatel11-afk/POS-SYSTEM.git
cd POS-SYSTEM
```

Built for Bhavani Agro and agricultural retail workflows.
