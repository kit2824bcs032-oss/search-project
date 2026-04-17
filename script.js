function search() {
    let array = document.getElementById("array").value;
    let target = document.getElementById("target").value;
    let method = document.getElementById("method").value;

    fetch('/search', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ array, target, method })
    })
    .then(res => res.json())
    .then(data => {
        document.getElementById("result").innerText =
            "Index: " + data.index + " | Time: " + data.time + " sec";

        if (method === "binary") {
            document.getElementById("sortedArray").innerText =
                "Sorted Array: " + data.array;
        } else {
            document.getElementById("sortedArray").innerText = "";
        }

        let stepsList = document.getElementById("steps");
        stepsList.innerHTML = "";

        data.steps.forEach(step => {
            let li = document.createElement("li");
            li.innerText = step;
            stepsList.appendChild(li);
        });
    });
}