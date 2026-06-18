import qrcode
import os

BASE_URL = os.getenv("BASE_URL", "http://10.19.109.49:5000/")   # update to your laptop IP or domain
TABLE_COUNT = 15

os.makedirs("static/qr", exist_ok=True)

for table_no in range(1, TABLE_COUNT + 1):
    url = f"{BASE_URL}?table={table_no}"
    img = qrcode.make(url)
    img.save(f"static/qr/table_{table_no}.png")

print("QR codes generated in static/qr/")
