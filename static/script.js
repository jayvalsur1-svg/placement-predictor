document.getElementById('prediction-form').addEventListener('submit', async function (event) {
    event.preventDefault();

    const cgpa = document.getElementById('cgpa').value;
    const iq = document.getElementById('iq').value;
    const resultDiv = document.getElementById('result');

    resultDiv.textContent = 'Predicting...';

    try {
        const response = await fetch('/predict', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                cgpa: parseFloat(cgpa),
                iq: parseInt(iq),
            }),
        });

        const data = await response.json();

        if (response.ok) {
            resultDiv.textContent = `Placement: ${data.Placement}`;
        } else {
            resultDiv.textContent = `Error: ${data.detail || 'Something went wrong'}`;
        }
    } catch (error) {
        resultDiv.textContent = `Error: ${error.message}`;
    }
});