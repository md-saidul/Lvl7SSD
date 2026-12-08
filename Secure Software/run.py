# This is the main file to be run from the terminal
from app import create_app

app = create_app()

if __name__ == "__main__":
    app.run(debug=True)