from flask import Flask, render_template, request
import requests

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/convert', methods=['POST'])
def convert():
    try:
        # Get form data
        amount = float(request.form['amount'])
        from_currency = request.form['from_currency'].upper()
        to_currency = request.form['to_currency'].upper()
        
        # API call
        url = f"https://api.exchangerate-api.com/v4/latest/{from_currency}"
        response = requests.get(url, timeout=5)
        
        if response.status_code == 200:
            data = response.json()
            
            if to_currency in data['rates']:
                rate = data['rates'][to_currency]
                result = amount * rate
                
                return render_template('index.html', 
                                     amount=amount,
                                     from_currency=from_currency,
                                     to_currency=to_currency,
                                     result=result,
                                     rate=rate)
            else:
                error = f"Currency '{to_currency}' not found!"
                return render_template('index.html', error=error)
        else:
            error = "Error fetching exchange rates!"
            return render_template('index.html', error=error)
            
    except ValueError:
        error = "Please enter a valid number!"
        return render_template('index.html', error=error)
    except Exception as e:
        error = f"Error: {str(e)}"
        return render_template('index.html', error=error)

if __name__ == '__main__':
    app.run(debug=True)