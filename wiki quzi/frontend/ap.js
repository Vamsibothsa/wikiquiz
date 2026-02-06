const API = "http://127.0.0.1:8000";

async function generateQuiz() {
  const url = document.getElementById("wikiUrl").value;
  const res = await fetch(`${API}/generate?url=${encodeURIComponent(url)}`, {
    method: "POST"
  });
  const data = await res.json();
  document.getElementById("output").textContent =
    JSON.stringify(data.quiz, null, 2);
}

async function loadHistory() {
  const res = await fetch(`${API}/history`);
  const quizzes = await res.json();
  const list = document.getElementById("history");
  list.innerHTML = "";
  quizzes.forEach(q => {
    list.innerHTML += `
      <li>
        ${q.title}
        <button onclick="takeQuiz(${q.id})">Take Quiz</button>
      </li>
    `;
  });
}

async function takeQuiz(id) {
  const res = await fetch(`${API}/history/${id}`);
  const data = await res.json();
  let html = "";
  data.quiz.forEach((q, i) => {
    html += `<p><b>${i+1}. ${q.question}</b></p>`;
    q.options.forEach(o => {
      html += `<input type="radio" name="q${i}"> ${o}<br>`;
    });
  });
  document.getElementById("output").innerHTML = html;
}
