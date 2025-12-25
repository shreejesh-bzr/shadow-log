const API = "http://localhost:5000/logs";

function loadLogs() {
  fetch(API)
    .then(res => res.json())
    .then(data => {
      const timeline = document.getElementById("timeline");
      timeline.innerHTML = "";
      data.forEach(log => {
        timeline.innerHTML += `
          <div class="log">
            <div>${log.time}</div>
            <strong>${log.text}</strong>
            <div>${log.tag}</div>
          </div>
        `;
      });
    });
}

function addLog() {
  const text = document.getElementById("text").value;
  const tag = document.getElementById("tag").value;

  fetch(API, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ text, tag })
  }).then(() => {
    loadLogs();
  });
}

loadLogs();
