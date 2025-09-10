document.getElementById('prediction-form').addEventListener('submit', function(event) {
    event.preventDefault(); // Prevent the form from refreshing

    // Get the form data
    const form = event.target;
    const formData = new FormData(form);

    // Collect only the 3 features you want
    const features = [
        parseFloat(formData.get('mdvp_fo')),   // MDVP:Fo(Hz)
        parseFloat(formData.get('mdvp_fhi')),  // MDVP:Fhi(Hz)
        parseFloat(formData.get('d2'))         // D2
    ];

    // Create the JSON payload
    const data = { features: features };

    // Send the data to the Flask backend
    fetch('http://127.0.0.1:5000/predict', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify(data),
    })
    .then(response => {
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        return response.json();
    })
    .then(data => {
        const resultText = document.getElementById('result-text');
        if (data.status) {
            resultText.textContent = `Prediction: ${data.status}`;
            resultText.style.color = data.prediction === 1 ? 'red' : 'green';
        } else {
            resultText.textContent = "Error: Invalid response from server.";
            resultText.style.color = 'orange';
        }
    })
    .catch(error => {
        console.error('Error:', error);
        const resultText = document.getElementById('result-text');
        resultText.textContent = `Failed to connect to the server: ${error.message}`;
        resultText.style.color = 'red';
    });
});
