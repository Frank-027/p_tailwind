async function loadData() {
    const res = await fetch("/api/data");
    const data = await res.json();

    const temp = document.getElementById("temp");
    if (temp) {
        temp.innerText = data.temperature + " °C";
    }

    const hum = document.getElementById("hum");
    if (hum) {
        hum.innerText = data.humidity + " %";
    }

    const press = document.getElementById("press");
    if (press) {
        press.innerText = data.pressure + " hPa";
    }

    const alt = document.getElementById("alt");
    if (alt) {
        alt.innerText = data.altitude + " m";
    }
}

// start alles expliciet
function startDashboard() {
    loadData();                 // direct
    setInterval(loadData, 2000);
}

window.onload = startDashboard;