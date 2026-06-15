from app_server import create_app
from app_server.models import Product

app = create_app()
with app.app_context():
    products = Product.query.all()
    print(f"Total Products: {len(products)}")
    for p in products:
        print(f"ID: {p.id}, Name: {p.name}, Stock: {p.stock}, Recent: {p.show_in_recent}, Gifts: {p.show_in_gifts}, Deals: {p.show_in_deals}, Video: {p.show_in_video}")
