from app_server import create_app, socketio

# App create karo factory function se
app = create_app()

if __name__ == "__main__":
    print("🚀 Starting SwiftCart Server...")
    # SocketIO ke zariye run karenge taake real-time features chal sakein
    socketio.run(app, debug=True, port=5000)
    