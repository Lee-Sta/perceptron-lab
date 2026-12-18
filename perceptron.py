def dot(w, x):
    return sum(wi * xi for wi, xi in zip(w, x))

def perceptron(w, x, b):
    return 1 if dot(w, x) - b > 0 else 0

apple = [1, 1, 1]
watermelon = [0, 0, 1]
w, b = [0.5, 0.5, 0.5], 1.5

print(perceptron(w, apple, b))
print(perceptron(w, watermelon, b))
