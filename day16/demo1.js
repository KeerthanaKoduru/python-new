// Student Grading Dashboard Logic
let students = [];

const gradeCalculator = (score) => {
  if (score >= 90) return "A";
  if (score >= 80) return "B";
  if (score >= 70) return "C";
  if (score >= 60) return "D";
  return "F";
};

function formatName(name) {
  let upper = name.toUpperCase();
  return upper.length > 10 ? upper.slice(0, 10) : upper;
}

function addStudent() {
  const nameInput = document.getElementById("studentName");
  const scoreInput = document.getElementById("studentScore");
  const name = nameInput.value.trim();
  const score = Number(scoreInput.value);
  if (!name || isNaN(score) || score < 0 || score > 100) {
    alert("Please enter a valid name and score (0-100).");
    return;
  }
  students.push({ name, score });
  nameInput.value = "";
  scoreInput.value = "";
  displayStudents();
  displayFiltered();
  hideTopScorers();
}

function displayStudents() {
  const list = document.getElementById("studentList");
  list.innerHTML = "";
  const displayArr = students.map((s) => {
    const grade = gradeCalculator(s.score);
    return `${formatName(s.name)} - ${s.score} - ${grade}`;
  });
  displayArr.forEach((str) => {
    const li = document.createElement("li");
    li.textContent = str;
    list.appendChild(li);
  });
}

function displayFiltered() {
  const filtered = students.filter((s) => s.score > 80);
  const list = document.getElementById("filteredList");
  list.innerHTML = "";
  filtered
    .map((s) => {
      const grade = gradeCalculator(s.score);
      return `${formatName(s.name)} - ${s.score} - ${grade}`;
    })
    .forEach((str) => {
      const li = document.createElement("li");
      li.textContent = str;
      list.appendChild(li);
    });
}

function showTopScorers() {
  const topScorersDiv = document.querySelector(".top-scorers");
  topScorersDiv.style.display = "block";
  const list = document.getElementById("topScorersList");
  list.innerHTML = "";
  const topScorers = students.filter((s) => {
    const grade = gradeCalculator(s.score);
    return grade === "A" || grade === "B";
  });
  topScorers
    .map((s) => {
      const grade = gradeCalculator(s.score);
      return `${formatName(s.name)} - ${s.score} - ${grade}`;
    })
    .forEach((str) => {
      const li = document.createElement("li");
      li.textContent = str;
      list.appendChild(li);
    });
}

function hideTopScorers() {
  document.querySelector(".top-scorers").style.display = "none";
}
