# Sweet Crumb Bakery — Website

A simple Python (Flask) website to showcase your cake shop: product photos,
descriptions, prices, and a "Call to Order" / WhatsApp button so customers
can reach you directly.

## 1. Run it

```bash
pip install -r requirements.txt
python app.py
```

Then open **http://127.0.0.1:5000** in your browser.

## 2. Customize it (all in `app.py`)

At the top of `app.py` you'll find:

- `SHOP_NAME`, `TAGLINE` — your shop's name and one-line pitch
- `PHONE_NUMBER` — shown at the top of the site and used by every "Call" button
- `WHATSAPP_NUMBER` — used by the WhatsApp button (digits only, country code, no `+`)
- `ADDRESS`, `HOURS` — shown in the order section and footer

Below that is the `ITEMS` list — one entry per cake / bakery product:

```python
{
    "category": "Signature Cakes",
    "name": "Chocolate Truffle Cake",
    "description": "Rich Belgian chocolate sponge...",
    "price": "₹950 / kg",
    "image": "https://...",   # link to a photo, or "/static/images/yourfile.jpg"
    "badge": "Bestseller",
},
```

To add a new cake, copy one of these blocks and edit it. To use your own
photos instead of the placeholder ones:

1. Put your image files in the `static/images/` folder (create it if it
   doesn't exist).
2. Set `"image": "/static/images/your-photo.jpg"`.

New categories are picked up automatically — just use a new `category` name
on any item and a new menu section will appear.

## 2b. New features: Instagram, QR code, WhatsApp ordering

- **Instagram link**: set `INSTAGRAM_URL` in `app.py` to your real profile link
  (e.g. `https://instagram.com/crumbsbymohi`). It's used in the nav bar, the
  footer, and the QR code below — one place to update.
- **QR code**: generated automatically every time the app starts, always
  pointing to whatever `INSTAGRAM_URL` is currently set to. You don't need to
  create it yourself — just update `INSTAGRAM_URL` and restart the app.
- **Order buttons → WhatsApp**: every item's "Order" button now opens
  WhatsApp with a message pre-filled with that item's name and price, sent to
  `WHATSAPP_NUMBER`. Update `WHATSAPP_NUMBER` in `app.py` if it changes.
- **Chef photo**: the first menu card currently uses a placeholder image
  at `static/images/chef-placeholder.jpg` reminding you to add a real photo.
  To replace it: put your photo in `static/images/` (e.g. `chef.jpg`) and
  change that item's `"image"` value in `app.py` to `/static/images/chef.jpg`.

## 3. Put it online (so customers outside your Wi-Fi can see it)

This runs locally on your computer by default. To make it a real public
website, you can deploy it for free/cheap on services like:
- Render.com
- PythonAnywhere
- Railway.app

Any of these can host a Flask app in a few clicks — just upload this folder.

## What's included

- `app.py` — the website logic and all your editable shop/menu data
- `templates/index.html` — the page layout
- `static/style.css` — all the styling (colors, fonts, layout)
- `static/script.js` — a small helper script
