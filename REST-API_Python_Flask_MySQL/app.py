from flask import Flask, request, make_response, jsonify




POSTS = [
    {'id': 1,
     'title': 'title 1',
     'text': 'text 1'
     },
    {'id': 2,
     'title': 'title 2',
     'text': 'text 2'
     },
    {'id': 3,
     'title': 'title 3',
     'text': 'text 3'
     },
    {'id': 4,
     'title': 'title 4',
     'text': 'text 4'
     },
]


app = Flask(__name__)


def create_app():
    app = Flask(__name__)

    with app.app_context():
        return app

@app.route("/posts", methods=['GET', 'POST'])
def items():
    response_data = {
        'success': True,
        'data': []
    }

    if request.method == 'GET':
        response_data['data'] = POSTS
        return jsonify(response_data)
    elif request.method == 'POST':
        data = request.json
        if 'id' not in data or 'title' not in data or 'text' not in data:
            response_data['success'] = False
            response_data['error'] = "Provide required data"
            response = jsonify(response_data)
            response.status_code = 400
        else:
            POSTS.append(data)
            response_data['data'] = POSTS
            response = jsonify(response_data)
            response.status_code = 201

        return response


@app.route('/posts/<int:post_id>', methods=['GET', 'POST'])
def item(post_id):
    response_data = {
        'success': True,
        'data': []
    }

    # item = ''
    # for post in POSTS:
    #     if post['id'] == post_id:
    #         item = post
    # response_data['data'] = item
    # return jsonify(response_data)
    try:
        item = [post for post in POSTS if post['id'] == post_id][0]
    except IndexError:
        response_data['success'] = False
        response_data['error'] = "Not found"
        response = jsonify(response_data)
        response.status_code = 404
    else:
        response_data['data'] = item
        response = jsonify(response_data)
    return response


@app.errorhandler(404)
def err(error):
    response_data = {
        'success': False,
        'data': [],
        'error': "Not found"
    }

    response = jsonify(response_data)
    response.status_code = 404
    return response



# def index():
    # print(request.headers)
    # print(f"method: {request.method}")
    # print(f"path: {request.path}")
    # print(f"url: {request.url}")
    # print(request.headers['Authorization'])
    # print(request.headers['Content-Type'])
    # print(request.json)
    # print(request.json.get('name'))

    # response = make_response([{'id': 1, 'title': 'Title'}])
    # response = jsonify([{'id': 1, 'title': 'Title'}])
    # response = jsonify([{'error':'Note found'}])
    # response.status_code = 404
    # response.headers['Content-Type'] = 'application/json'

    # return response

    # return "<h1>_____Hello World_____</h1>"


if __name__ == "__main__":

        app.run(debug=True)
