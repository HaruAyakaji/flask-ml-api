import pickle

from sklearn.datasets import load_digits
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split

digits = load_digits()
x = digits.data  # type: ignore
y = digits.target  # type: ignore
x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.5, random_state=0)

logreg = LogisticRegression(max_iter=2000)
model = logreg.fit(x_train, y_train)
with open('model.pickle', mode='wb') as fp:
    pickle.dump(model, fp)
