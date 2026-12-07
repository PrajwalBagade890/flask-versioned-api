from flask import Blueprint, jsonify, abort

v1 = Blueprint('v1', __name__)
v2 = Blueprint('v2', __name__)
ITEMS = [{'id': 1, 'name': 'Notebook', 'price': 50}, {'id': 2, 'name': 'Pen', 'price': 10}]


def find_item(item_id):
    item = next((i for i in ITEMS if i['id'] == item_id), None)
    if item is None:
        abort(404, description='Item not found')
    return item


def basic(item):
    return {'id': item['id'], 'name': item['name']}


@v1.get('/items')
def list_v1():
    return jsonify([basic(i) for i in ITEMS])


@v1.get('/items/<int:item_id>')
def detail_v1(item_id):
    return jsonify(basic(find_item(item_id)))


@v2.get('/items')
def list_v2():
    return jsonify(version='v2', count=len(ITEMS), items=ITEMS)


@v2.get('/items/<int:item_id>')
def detail_v2(item_id):
    return jsonify(version='v2', item=find_item(item_id))
