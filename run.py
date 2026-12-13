from app import app

# only needed when running with python directly
# debug=True does same as "set/export FLASK_DEBUG=1"
if __name__ == '__main__':
    app.run(debug=True, port=8000)
