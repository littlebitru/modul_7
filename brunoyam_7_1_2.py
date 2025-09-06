import requests
from bs4 import BeautifulSoup
import matplotlib.pyplot as plt

url = "https://mfd.ru/currency/?currency=USD"

response = requests.get(url)
response.encoding = "utf-8"

soup = BeautifulSoup(response.text, "html.parser")
table = soup.find("table", class_="mfd-table")
rows = table.find_all("tr")[1:6]  # первые 5 строк (без заголовка)

dates = []
rates = []

for row in rows:
    cols = row.find_all("td")
    date = cols[0].text.strip()
    rate = float(cols[1].text.strip().replace(",", "."))
    dates.append(date)
    rates.append(rate)

print("Курс доллара:")
for d, r in zip(dates, rates):
    print(d, ":", r)

plt.plot(dates, rates, marker="o")
plt.title("Курс доллара (mfd.ru)")
plt.xlabel("Дата")
plt.ylabel("Курс (RUB)")
plt.grid()
plt.xticks(rotation=45)
plt.show()
