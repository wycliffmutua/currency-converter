# Currency Converter using Exchange Rate API
import requests

print("=== Currency Converter ===\n")

# Get user input
amount = float(input("Enter amount: "))
from_currency = input("From currency (e.g., USD): ").upper()
to_currency = input("To currency (e.g., KES): ").upper()

# API call
url = f"https://api.exchangerate-api.com/v4/latest/{from_currency}"

try:
    response = requests.get(url, timeout=5)
    
    if response.status_code == 200:
        data = response.json()
        
        if to_currency in data['rates']:
            rate = data['rates'][to_currency]
            result = amount * rate
            
            print(f"\n{amount} {from_currency} = {result:.2f} {to_currency}")
            print(f"Exchange rate: 1 {from_currency} = {rate:.4f} {to_currency}")
        else:
            print(f"Currency '{to_currency}' not found!")
    else:
        print("Error fetching exchange rates!")
        
except requests.Timeout:
    print("Request timed out!")
except ValueError:
    print("Please enter a valid number!")
except Exception as e:
    print(f"Error: {e}")