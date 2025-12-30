from flask import Flask, render_template, request
from recommend import recommend_songs

app = Flask(__name__)

@app.route('/', methods=['GET','POST'])
def index():
    if request.method == 'POST':
        mood = request.form['mood']
        songs = recommend_songs(mood)
        return render_template('result.html', tables=songs.values.tolist())
    return render_template('index.html')

if __name__ == "__main__":
    app.run(debug=True)

