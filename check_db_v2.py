from app_server import create_app
from app_server.models import Product

app = create_app()
with app.app_context():
    products = Product.query.order_by(Product.id.desc()).limit(10).all()
    print(f"Latest 10 Products:")
    for p in products:
        print(f"ID: {p.id} | Name: {p.name} | Stock: {p.stock} | R:{p.show_in_recent} | G:{p.show_in_gifts} | D:{p.show_in_deals}")
