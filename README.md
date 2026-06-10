# Stock Portfolio Tracker System

## 📌 Project Overview

Stock Portfolio Tracker System is a Python-based console application that helps users manage and analyze their stock investments.

The application allows users to add, update, remove, view, and save stock holdings while calculating portfolio investment values and generating reports in multiple file formats.

This project demonstrates core Python programming concepts including dictionaries, functions, file handling, exception handling, JSON processing, CSV operations, and modular programming.

---

## 🚀 Features

### Portfolio Management

* Add stocks to portfolio
* Update stock quantities
* Remove stocks from portfolio
* View complete portfolio

### Investment Analytics

* Calculate total investment value
* Find highest value stock
* Find lowest value stock
* Display total number of stocks

### Data Storage

* Save portfolio to JSON file
* Save portfolio to CSV file
* Save portfolio to TXT report
* Automatically load saved portfolio

### User-Friendly Interface

* Menu-driven application
* Input validation
* Error handling
* Colored terminal output
* Formatted tables using Tabulate

---

## 🛠 Technologies Used

* Python 3
* JSON
* CSV
* Colorama
* Tabulate

---

## 📂 Project Structure

```text
Stock-Portfolio-Tracker/
│
├── main.py
├── utils.py
├── requirements.txt
├── portfolio.json
├── portfolio.csv
├── portfolio.txt
├── README.md
└── screenshots/
```

---

## 📊 Stock Prices Used

| Stock Symbol | Price ($) |
| ------------ | --------- |
| AAPL         | 180       |
| TSLA         | 250       |
| GOOGL        | 140       |
| MSFT         | 420       |
| AMZN         | 190       |
| NFLX         | 500       |
| META         | 350       |

---

## ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/your-username/Stock-Portfolio-Tracker.git
```

### Move into Project Folder

```bash
cd Stock-Portfolio-Tracker
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Project

```bash
python main.py
```

---

## 📸 Sample Output

```text
==================================================
      STOCK PORTFOLIO TRACKER
==================================================

1. Add Stock
2. View Portfolio
3. Update Stock Quantity
4. Remove Stock
5. Calculate Investment
6. Save Portfolio
7. Load Portfolio
8. Exit

Enter Choice: 1
```

### Portfolio Summary

```text
+---------+------------+---------+---------+
| Stock   | Quantity   | Price   | Value   |
+---------+------------+---------+---------+
| AAPL    | 10         | 180     | 1800    |
| TSLA    | 5          | 250     | 1250    |
+---------+------------+---------+---------+
```

### Analytics

```text
Total Investment Value : $3050

Highest Value Stock    : AAPL ($1800)

Lowest Value Stock     : TSLA ($1250)

Total Stocks           : 2
```

---

## 🧠 Python Concepts Used

* Dictionaries
* Functions
* Loops
* Conditional Statements
* Exception Handling
* File Handling
* JSON Handling
* CSV Module
* Modular Programming

---

## 🔒 Error Handling

The project handles:

* Invalid stock symbols
* Negative quantities
* Non-numeric input
* Missing files
* JSON read errors

---

## 📈 Future Enhancements

* Real-time stock price API integration
* Portfolio profit/loss tracking
* Graphical dashboard using Tkinter
* Database integration with MySQL
* Web-based version using Flask or Django
* Stock price trend visualization

---

## 🎯 Learning Outcomes

Through this project, users can learn:

* Python programming fundamentals
* Data structures
* File operations
* Modular code organization
* Report generation
* Software project structure

---

## 👨‍💻 Author

**Kataru Poluraju**

B.Tech – Computer Science & Engineering (Data Science)

Raghu Engineering College, Visakhapatnam

### Connect With Me

GitHub:
https://github.com/poluraju2004

LinkedIn:
https://www.linkedin.com/in/polu-raju/

Email:
[polurajukataru@gmail.com](mailto:polurajukataru2004@gmail.com)

---

## ⭐ Internship Project

This project is suitable for:

* CodeAlpha Python Internship
* InternPe Python Internship
* Oasis Infobyte Internship
* Resume Projects
* GitHub Portfolio

If you found this project useful, consider giving it a ⭐ on GitHub.
