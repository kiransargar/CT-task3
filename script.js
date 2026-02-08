const editor = document.getElementById("editor");
const statusText = document.getElementById("status");

editor.innerHTML = localStorage.getItem("document") || "Start typing your document here...";


let timeout = null;

editor.addEventListener("input", () => {
  statusText.textContent = "Saving...";
  statusText.style.color = "orange";

  clearTimeout(timeout);

  timeout = setTimeout(() => {
    localStorage.setItem("document", editor.innerHTML);
    statusText.textContent = "Saved";
    statusText.style.color = "green";
  }, 500);
});

