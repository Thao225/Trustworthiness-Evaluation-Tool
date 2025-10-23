from flask import Flask
from flask_cors import CORS
from routes.routesCrawls import crawl_bp
from routes.routesExtension import extension_bp
from routes.routesAi import routesAi

app = Flask(__name__)
CORS(app)

# Register blueprints
app.register_blueprint(extension_bp, url_prefix="/api/extension")
app.register_blueprint(crawl_bp, url_prefix="/api/crawl")
app.register_blueprint(routesAi, url_prefix="/api")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
