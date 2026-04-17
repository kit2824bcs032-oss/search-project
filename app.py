from flask import Flask, render_template, request, jsonify
import time

app = Flask(__name__)

def linear_search(arr, target):
    steps = []
    for i in range(len(arr)):
        steps.append(f"Checking index {i} -> {arr[i]}")
        if arr[i] == target:
            return i, steps
    return -1, steps

def binary_search(arr, target):
    steps = []
    low, high = 0, len(arr) - 1

    while low <= high:
        mid = (low + high) // 2
        steps.append(f"Checking middle index {mid} -> {arr[mid]}")

        if arr[mid] == target:
            return mid, steps
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

    return -1, steps

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/search', methods=['POST'])
def search():
    data = request.json
    arr = list(map(int, data['array'].split(',')))
    target = int(data['target'])
    method = data['method']

    start = time.time()

    if method == "linear":
        index, steps = linear_search(arr, target)
    else:
        arr.sort()
        index, steps = binary_search(arr, target)

    end = time.time()

    return jsonify({
        "index": index,
        "steps": steps,
        "time": round(end - start, 6),
        "array": arr
    })

if __name__ == '__main__':
    app.run(debug=True)