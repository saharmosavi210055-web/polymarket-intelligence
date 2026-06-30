import requests

url = "https://gamma-api.polymarket.com/markets"

markets = requests.get(url).json()

html = """
<html>
<head>
<title>Polymarket Intelligence</title>

<style>

body{
    font-family: Arial;
    background:#111;
    color:white;
    padding:40px;
}

.card{
    background:#222;
    padding:20px;
    margin-bottom:20px;
    border-radius:10px;
}

</style>

</head>
<body>

<h1>Polymarket Intelligence Report</h1>

"""

for market in markets:

    html += f"""
    <div class="card">

        <h2>{market["question"]}</h2>

        <p>Volume: ${market["volume"]}</p>

        <p>Liquidity: ${market["liquidity"]}</p>

    </div>
    """

html += "</body></html>"

with open("report.html", "w", encoding="utf-8") as f:

    f.write(html)

print("Report Created")