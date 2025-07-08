import csv
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.svm import LinearSVC

# Load data from CSV
sentences = []
commands = []

with open('dataset.csv', 'r', newline='') as file:
    csv_reader = csv.reader(file)
    next(csv_reader)  # Skip header
    for row in csv_reader:
        sentences.append(row[0])
        commands.append(row[1])

# Feature extraction
vectorizer = TfidfVectorizer(stop_words='english')
X = vectorizer.fit_transform(sentences)

# Training the model
model = LinearSVC()
model.fit(X, commands)

# New sentence to predict
while(True):

    new_sentence = input("Enter the command : ")

    # Transform the new sentence using the same vectorizer
    new_sentence_vectorized = vectorizer.transform([new_sentence])

    # Predict the corresponding command
    predicted_command = model.predict(new_sentence_vectorized)
    print("Predicted command:", predicted_command)
