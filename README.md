# E-Commerce Web Application Automation Framework

An end-to-end test automation framework built using Selenium WebDriver, Python, and Pytest for an e-commerce web application (SauceDemo).

---

## Tech Stack

| Tool | Purpose |
|---|---|
| Python 3.x | Programming language |
| Selenium WebDriver | Browser automation |
| Pytest | Test execution framework |
| Page Object Model | Framework design pattern |
| CSV | Data-driven testing |
| Jenkins | CI/CD pipeline |
| Git | Version control |

---

## Framework Structure

```
ecommerce-automation/
│
├── pages/                  # Page Object Model classes
│   ├── login_page.py
│   ├── search_page.py
│   ├── cart_page.py
│   └── checkout_page.py
│
├── tests/                  # Test scripts
│   ├── test_login.py
│   ├── test_search.py
│   ├── test_cart.py
│   └── test_checkout.py
│
├── test_data/              # CSV input files for data-driven testing
│   └── checkout_data.csv
│
├── utils/                  # Driver setup and helper functions
│   └── driver_setup.py
│
├── reports/                # Auto-generated HTML test reports
├── conftest.py             # Pytest fixtures (setup and teardown)
├── pytest.ini              # Pytest configuration
├── Jenkinsfile             # CI/CD pipeline configuration
├── requirements.txt        # Project dependencies
└── README.md
```

---

## Test Coverage

| Module | Test Cases |
|---|---|
| Login | Valid login, invalid credentials, empty fields, locked user, data-driven |
| Search / Products | Page load, product display, sorting A-Z and Z-A, add to cart |
| Cart | Cart load, item count, item name, remove item, checkout navigation |
| Checkout | Valid checkout, empty fields, order total, data-driven with CSV |

---

## How to Run

### 1. Clone the repository
```bash
git clone https://github.com/mdtarique2931999/ecommerce-automation.git
cd ecommerce-automation
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Run all tests
```bash
pytest
```

### 4. Run specific module
```bash
pytest tests/test_login.py
pytest tests/test_checkout.py
```

### 5. View HTML report
After running, open `reports/report.html` in your browser.

---

## Key Features

- **Page Object Model** — Locators and actions separated from test logic
- **Data-Driven Testing** — CSV files used for parameterized test inputs
- **Explicit Waits** — Handles dynamic elements and slow-loading pages
- **Pytest Fixtures** — Reusable setup and teardown via conftest.py
- **Jenkins CI/CD** — Automated test execution on every build trigger
- **HTML Reports** — Auto-generated after every test run

---

## Application Under Test

[SauceDemo](https://www.saucedemo.com) — A demo e-commerce web application used for testing practice.
