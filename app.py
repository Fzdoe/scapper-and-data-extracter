#This is a major project it will take 3 to 5 months lets get it 
from flask import Flask
app = Flask(__name__)
@app.route('/')
def home():
    return """
<html>
    <head><title>Pakwork marketplace</title></head>
    <body style='font-family: Arial, sans-serif; text-align: center;'>
    <h1>Welcome to Pakwork Marketplace</h1>
    <p style='font-size: 18px; color: #333;'>Your one-stop destination for buying and selling products online.</p>
    <hr style="width: 50%; border: 1px solid #004B23;">
    <h3>Available Services:</h3>
    <p><b>Data automation & Web scraping</b> - Starting from PKR 1500</p>
   </body>
</html>
"""
if __name__ == '__main__':
    app.run(debug=True)