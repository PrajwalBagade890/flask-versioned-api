from flask import Flask, jsonify
from werkzeug.exceptions import HTTPException
from .routes import v1, v2


def create_app():
    app = Flask(__name__)
    app.register_blueprint(v1, url_prefix='/api/v1')
    app.register_blueprint(v2, url_prefix='/api/v2')

    @app.errorhandler(HTTPException)
    def http_error(error):
        response = error.get_response()
        response.data = app.json.dumps({'error': {'code': error.code, 'message': error.description}})
        response.content_type = 'application/json'
        return response

    @app.errorhandler(Exception)
    def unexpected_error(error):
        app.logger.exception('Unexpected error')
        return jsonify(error={'code': 500, 'message': 'Internal server error'}), 500

    return app
