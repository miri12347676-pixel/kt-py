from flask import Flask, render_template

app = Flask(__name__)
app.secret_key = 'key'

@app.route('/')
def resume():
    return render_template('resume.html')  # рендеринг шаблона

if __name__ == '__main__':
    app.run(debug=True)