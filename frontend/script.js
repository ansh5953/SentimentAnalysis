function predictSentiment() {
    const tweetText = document.getElementById("tweetInput").value;

    fetch("/predict", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ text: tweetText })
    })
    .then(response => response.json())
    .then(data => {
        const resultDiv = document.getElementById("result");
        const sentiment = data.sentiment.toLowerCase();

        resultDiv.textContent = `Sentiment: ${sentiment}`;

        // Apply class based on sentiment
        resultDiv.className = ""; // Reset previous styles
        if (sentiment === "positive") {
            resultDiv.classList.add("result-positive");
        } else if (sentiment === "negative") {
            resultDiv.classList.add("result-negative");
        } else {
            resultDiv.classList.add("result-neutral");
        }
    })
    .catch(error => {
        console.error("Error:", error);
        document.getElementById("result").textContent = "Error processing request.";
    });
}
