function sendXML() {
    const xmlData = document.getElementById('xmlInput').value;
    
    fetch('/', {
        method: 'POST',
        headers: { 'Content-Type': 'application/xml' },
        body: xmlData
    })
    .then(response => response.text())
    .then(data => {
        document.getElementById('resultBox').style.display = 'block';
        document.getElementById('resultText').innerText = data;
    })
    .catch(error => console.error('Error:', error));
}