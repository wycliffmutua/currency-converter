# Currency Converter 💱

A simple command-line currency converter built with Python that fetches real-time exchange rates.

## Features

- Convert between 150+ currencies
- Real-time exchange rates via API
- Simple and easy-to-use interface
- Error handling for invalid inputs

## Requirements

- Python 3.x
- `requests` library

## Installation

1. Clone this repository:
```bash
git clone https://github.com/wycliffmutua/currency-converter.git
cd currency-converter
```

2. Install required packages:
```bash
pip install requests
```

## Usage

Run the program:
```bash
python converter.py
```

Follow the prompts:
1. Enter the amount you want to convert
2. Enter the source currency (e.g., USD, EUR, KES)
3. Enter the target currency

### Example:
```
=== Currency Converter ===

Enter amount: 100
From currency (e.g., USD): USD
To currency (e.g., KES): KES

100.0 USD = 12897.00 KES
Exchange rate: 1 USD = 128.9700 KES
```

## Supported Currencies

The app supports all major currencies including:
- USD (US Dollar)
- EUR (Euro)
- GBP (British Pound)
- KES (Kenyan Shilling)
- JPY (Japanese Yen)
- And 150+ more!

## API

This project uses the [ExchangeRate-API](https://www.exchangerate-api.com/) for real-time exchange rates.

## Author

**Wycliff Mutua**
- GitHub: [@wycliffmutua](https://github.com/wycliffmutua)

## License

This project is open source and available for anyone to use and modify.