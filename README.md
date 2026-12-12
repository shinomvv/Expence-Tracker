# Expense Tracker CLI

A simple command-line expense tracker written in Python. Record your income and expenses, view all transactions, and get a spending summary grouped by category. Data is saved to a JSON file, so it persists between sessions.

## Features

- **Add transactions**: record type (income/expense), amount, category, and description
- **View all transactions**: list every saved record with formatted amounts
- **Summary per category**: total spending for each category, plus total income, total expenses, and balance
- **Persistent storage**: data is saved to `trakcer.json` and loaded automatically on startup
- **Input validation**: handles invalid menu choices, non-numeric amounts, and missing or corrupted data files

## Requirements

- Python 3.6 or newer
- No external libraries (uses only the built-in `json` module)

## Usage

```bash
python main.py
```

Menu:

```
=== EXPENSE TRACKER ===
1. Add transaction
2. View all transactions
3. Summary per category
0. Exit
```

### Example summary output

```
Pengeluaran per kategori:
- makan     : Rp55.000
- transport : Rp10.000

Pemasukan  : Rp500.000
Pengeluaran: Rp65.000
Saldo      : Rp435.000
```

## Data format

Transactions are stored in `tracker.json` as a list of objects:

```json
[
  {
    "Jenis": "keluar",
    "Jumlah": 25000,
    "Kategori": "makan",
    "Keterangan": "nasi goreng"
  }
]
```

| Field | Description |
|---|---|
| `Jenis` | Transaction type: `masuk` (income) or `keluar` (expense) |
| `Jumlah` | Amount in Rupiah (integer) |
| `Kategori` | Category, e.g. food, transport |
| `Keterangan` | Free-text description |

## How it works

1. On startup, the program loads existing data from `tracer.json` (or starts with an empty list if the file does not exist).
2. Each new transaction is stored as a dictionary and appended to a list.
3. After every change, the whole list is written back to the JSON file.
4. The category summary loops through all expenses and accumulates totals in a dictionary.

## Concepts practiced

- File I/O and JSON serialization (`json.load`, `json.dump`)
- Lists and dictionaries
- Functions and modular code
- Exception handling (`try/except`)
- String formatting with f-strings

## Possible improvements

- Delete / edit transactions
- Filter by date or month
- Export to CSV
- Web or mobile interface (e.g. Streamlit or Flet)

## License

This project is for learning purposes.
