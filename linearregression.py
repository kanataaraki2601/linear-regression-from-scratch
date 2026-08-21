import numpy as np

X = np.array([1, 2, 3, 4, 5])

y = np.array([3, 5, 7, 9, 11])

w = 0.0
b = 0.0

def predct(X, w, b):
    return X * w + b

def mse(y, y_pred):
    return np.mean((y - y_pred)**2)

def gradient(X, y, y_pred):
    n = len(X)
    
    dw = -2/n * np.sum(X*(y - y_pred))
    
    db = -2/n * np.sum(y - y_pred)
    
    return dw, db

learning_rate = 0.01
epochs = 1000

for epoch in range(epochs):
    y_pred = predct(X, w, b)
    
    dw, db = gradient(X, y, y_pred)
    
    w = w - learning_rate * dw
    b = b - learning_rate * db
    
print(predct(10, w, b))

        
    