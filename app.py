from flask import Flask, render_template, request
import pickle

app = Flask(__name__)

filename = "finalized_model.pkl"
loaded_model = pickle.load(open(filename, 'rb'))

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    if request.method == 'POST':
        comment = request.form['comment']
        my_prediction = loaded_model.predict([comment])[0]
    return render_template('result.html', prediction=my_prediction)

if __name__ == '__main__':
    app.run(debug=True)
