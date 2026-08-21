import numpy as np

X = np.array([[18, 2],
             [19, 3],
             [20, 4],
             [21, 5],
             [22, 6]])

y = np.array([40, 52, 64, 76, 88])


w = np.zeros(2)

b = 0.0

def predict(X, w, b):
    return X @ w + b 

def mse(y, y_pred):
    return (y - y_pred)**2

def gradient(y, y_pred, X):
    
    n = len(y_pred)
    
    dw = -2/n * (X.T @ (y - y_pred))
    
    db = -2/n * np.sum((y - y_pred))
    
    return dw, db

learning_rate = 0.001
epochs = 1000

for epoch in range(epochs):
    y_pred = predict(X, w, b)
    
    dw, db = gradient(y, y_pred, X)
    
    w = w - learning_rate * dw
    
    b = b - learning_rate * db
    

print(w)
print(b)

new_student = np.array([23, 7])

print(predict(new_student, w, b))




    
