from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def index():
    # Ye home page (form) dikhayega
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate():
    # Isse saare input fields (q1, u1, p1, etc.) ek dictionary mein aa jayenge
    data = request.form.to_dict() 
    return render_template('resume.html', data=data)

if __name__ == '__main__':
    app.run(debug=True)