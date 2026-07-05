"""
Yogi's Sweet Crumb Bakery - Website
=============================
A simple Flask website to showcase your cake shop, display your products
with images/prices, and let customers call you directly to place an order.

HOW TO RUN:
1. Install Flask (only once):      pip install flask
2. Start the website:              python app.py
3. Open your browser to:           http://127.0.0.1:5000

HOW TO CUSTOMIZE (no coding experience needed):
- Change SHOP_NAME, TAGLINE, PHONE_NUMBER, ADDRESS, HOURS below.
- Edit the ITEMS list to add/remove/change your cakes and bakery items.
  Just replace "image" with a link to your own photo (or see static/images
  folder instructions in the README) and update name/description/price.
"""

from flask import Flask, render_template
from urllib.parse import quote

app = Flask(__name__)

# ------------------------------------------------------------------
# 1. SHOP DETAILS  -- edit these with your real information
# ------------------------------------------------------------------
SHOP_NAME = "Sweet Crumb Bakery"
TAGLINE = "Handmade cakes, baked with love, delivered with a smile."
PHONE_NUMBER = "+91 90294 46156"          # shown on the site
WHATSAPP_NUMBER = "919029446156"          # digits only, with country code, no + or spaces
ADDRESS = "705 Shree chamunda garden, Dombivili East, Thane"
HOURS = "Tue - Sun, 9:00 AM - 8:00 PM (Closed Mondays)"
INSTAGRAM_URL = "https://www.instagram.com/yogesh_yadwad?igsh=MW5ycDBzM3podzE1MA%3D%3D&utm_source=qr"   # <-- put your real Instagram link here

# ------------------------------------------------------------------
# 2. MENU / PRODUCTS -- add or edit items here
#    "image" can be a link (https://...) or a local file placed in
#    static/images/ and referenced as "/static/images/yourfile.jpg"
# ------------------------------------------------------------------
ITEMS = [
    {
        "category": "Signature Cakes",
        "name": "Chocolate Truffle Cake",
        "description": "Rich Belgian chocolate sponge, layered with dark ganache and chocolate shavings.",
        "price": "₹950 / kg",
        # TODO: replace with a real photo of your chef/baker.
        # 1) Put the photo file in static/images/ (e.g. static/images/chef.jpg)
        # 2) Point to it like this: "image": "/static/images/chef.jpg"
        "image": "/static/images/truffle cake.jpg",
        "badge": "Bestseller",
    },
    {
        "category": "Signature Cakes",
        "name": "Red Velvet Delight",
        "description": "Classic red velvet layers with cream cheese frosting, finished with a dusting of cocoa.",
        "price": "₹1050 / kg",
        "image": "https://images.unsplash.com/photo-1586985289906-406988974504?auto=format&fit=crop&w=800&q=80",
        "badge": "Customer Favorite",
    },
    {
        "category": "Signature Cakes",
        "name": "Fresh Fruit Cake",
        "description": "Light vanilla sponge topped with seasonal fresh fruits and whipped cream.",
        "price": "₹900 / kg",
        "image": "https://images.unsplash.com/photo-1565958011703-44f9829ba187?auto=format&fit=crop&w=800&q=80",
        "badge": "Fresh Daily",
    },
 {
        "category": "Signature Cakes",
        "name": "Delicious Rasmalai Cake",
        "description": "the traditional Indian sweet with a soft, moist sponge cake.",
        "price": "₹900 / kg",
        "image": "/static/images/rasmalaicakenew.jpg",
        "badge": "Fresh Daily",
    },
    {
        "category": "Cupcakes & Pastries",
        "name": "Assorted Cupcakes (Box of 6)",
        "description": "A colourful mix of vanilla, chocolate, and red velvet cupcakes, individually frosted.",
        "price": "₹360 / box",
        "image": "https://images.unsplash.com/photo-1614707267537-b85aaf00c4b7?auto=format&fit=crop&w=800&q=80",
        "badge": "Party Favorite",
    },
    {
        "category": "Cupcakes & Pastries",
        "name": "Croissants (Butter)",
        "description": "Flaky, golden, layered French butter croissants, baked fresh every morning.",
        "price": "₹90 / piece",
        "image": "https://images.unsplash.com/photo-1555507036-ab1f4038808a?auto=format&fit=crop&w=800&q=80",
        "badge": "Fresh Daily",
    },
    {
        "category": "Custom Orders",
        "name": "Birthday & Theme Cakes",
        "description": "Custom-designed cakes for birthdays, anniversaries, and special occasions. Share your theme with us on call!",
        "price": "Starting ₹1200",
        "image": "https://images.unsplash.com/photo-1621303837174-89787a7d4729?auto=format&fit=crop&w=800&q=80",
        "badge": "Made to Order",
    },
]

# Build the category list in the order items first appear
CATEGORIES = list(dict.fromkeys(item["category"] for item in ITEMS))


def build_whatsapp_link(item_name, item_price):
    """Creates a WhatsApp link that opens a chat with WHATSAPP_NUMBER and
    pre-fills a message naming the item the customer wants to order."""
    message = f"Hi {SHOP_NAME}, I'd like to order: {item_name} ({item_price})"
    return f"https://wa.me/{WHATSAPP_NUMBER}?text={quote(message)}"


def generate_instagram_qr():
    """Regenerates the QR code image so it always points to the current
    INSTAGRAM_URL, even after you change it above."""
    try:
        import qrcode
        img = qrcode.make(INSTAGRAM_URL, box_size=10, border=2)
        img.save("static/images/instagram-qr.png")
    except Exception as e:
        print("Could not generate QR code:", e)


generate_instagram_qr()

# Attach a ready-to-use WhatsApp order link to every menu item
for _item in ITEMS:
    _item["whatsapp_link"] = build_whatsapp_link(_item["name"], _item["price"])


@app.route("/")
def home():
    return render_template(
        "index.html",
        shop_name=SHOP_NAME,
        tagline=TAGLINE,
        phone=PHONE_NUMBER,
        whatsapp=WHATSAPP_NUMBER,
        address=ADDRESS,
        hours=HOURS,
        instagram_url=INSTAGRAM_URL,
        categories=CATEGORIES,
        items=ITEMS,
    )


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0")
