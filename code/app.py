from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return "Inventory API is running"

# Sample low stock API (basic version)
@app.route('/api/companies/<int:company_id>/alerts/low-stock', methods=['GET'])
def low_stock_alerts(company_id):
    return jsonify({
        "alerts": [],
        "total_alerts": 0
    })

if __name__ == '__main__':
    app.run(debug=True)