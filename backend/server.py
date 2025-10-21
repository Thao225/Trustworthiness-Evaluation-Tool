from flask import Flask
from flask_cors import CORS
from routes.routesCrawls import crawl_bp
from routes.routesExtension import extension

app = Flask(__name__)
CORS(app, origins=["chrome-extension://fhinlehidmddacjkekkkcaabpligiihg"], supports_credentials=True)

# Đăng ký blueprint
app.register_blueprint(extension, url_prefix="/api/extension")

# prefix cho tất cả route trong crawl_bp
app.register_blueprint(crawl_bp, url_prefix="/api/crawl")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
