from app_server import create_app
from app_server.extensions import db
from app_server.models import Review, Wishlist

app = create_app()
with app.app_context():
    # Only create missing tables, doesn't drop existing ones
    db.create_all()
    print("Review and Wishlist tables created successfully.")
