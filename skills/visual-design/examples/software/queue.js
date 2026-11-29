const treatment = new URLSearchParams(location.search).get("design");
if (treatment === "before") {
  document.body.classList.add("before");
  document.querySelector("#action-label").textContent = "Continue";
} else if (treatment === "outline") {
  document.body.classList.add("outline");
}
