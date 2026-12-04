import numpy as np
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.svm import SVC
from sklearn.neural_network import MLPClassifier
from sklearn.ensemble import VotingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
digits = load_digits()
X = digits.data
y = digits.target
def model(n):
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size = 0.3, stratify = y, random_state = n) #mod1 = SVC().fit(X_train, y_train) #mod2 = MLPClassifier(hidden_layer_sizes = (64, 32), activation = 'relu', max_iter = 500).fit(X_train, y_train)
    clf1 = SVC()
    clf2 = RandomForestClassifier(n_estimators=300)
    clf3 = MLPClassifier(hidden_layer_sizes = (64, 32), activation = 'relu', max_iter = 500)

    voting = VotingClassifier(
        estimators=[("lr", clf1), ("rf", clf2), ("fg", clf3)],
        voting="hard",  # или "hard" для голосования по классам
    )
    voting.fit(X_train, y_train)
    preds = voting.predict(X_test)
#print(preds)
    print(voting.score(X_test, y_test) * 100)
    print("N = ", n)
#print("model 1 = ", mod1.score(X_test, y_test) * 100)
#print("model 2 = ", mod2.score(X_test, y_test) * 100)
for i in range(200):
    model(i)

