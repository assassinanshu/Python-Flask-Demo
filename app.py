from flask import Flask, request, jsonify
app = Flask(__name__)

# in-memeory database
items=[
    {"id": 1, "name": "Laptop", "price": 52000},
    {"id": 2, "name": "iPhone", "price": 63000}
]


@app.route("/")
def home():
    return {"message": "Welcome to the Flask REST API!"}


# get all items

@app.route("/items", methods=["GET"])
def get_items():
    return jsonify(items)

#get item by id
@app.route("/items/<int:itemid>", methods=["GET"])
def get_item(itemid):
    item = next((i for i in items if i["id"] == itemid), None)
    if item:

        return jsonify(item)
    abort(404, description="Item not found")

# create item
@app.route("/items", methods=["POST"])
def create_item():
    data = request.get_json()
    if not data or "name" not in data or "price" not in data:
       abort(404, description="Invalid Input")
    newid = items[-1]["id"] + 1 if items else 1
    item = {
        "id": newid,
        "name": request.json["name"],
        "price": float(request.json["price"])
    }
    items.append(item)
    return jsonify(item), 201

@app.route("/items/<int:itemid>", methods=["PUT"])
def update_item(itemid):
    item = next((i for i in items if i["id"] == itemid), None)
    if item is None:
        abort(404)
    if not request.json:
        abort(404)
    item['name'] = request.json.get('name', item['name'])
    item['price'] = float(request.json.get('price', item['price']))
    return jsonify(item)

# delete item
@app.route("/items/<int:itemid>", methods=["DELETE"])
def delete_items(itemid):
    global items
    item = [i for i in items if i["id"] != itemid]
    return jsonify({'message' :'ITEM DELETED'})

if __name__ == "__main__":
    app.run(debug=True)
