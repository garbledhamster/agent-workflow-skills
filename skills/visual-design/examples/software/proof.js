const form = document.querySelector("form");
const copies = document.querySelector("#copies");
const error = document.querySelector("#error");
const result = document.querySelector("#result");
const previous = document.referrer && new URL(document.referrer);
if (previous && previous.origin === location.origin) {
  const treatment = previous.searchParams.get("design");
  if (["before", "outline"].includes(treatment)) document.querySelector("#back").href = "index.html?design=" + treatment;
}
form.addEventListener("submit", (event) => {
  event.preventDefault();
  const count = copies.valueAsNumber;
  const valid = Number.isInteger(count) && count >= 1 && count <= 24;
  error.hidden = valid;
  copies.setAttribute("aria-invalid", String(!valid));
  copies.setAttribute("aria-describedby", valid ? "range" : "range error");
  error.textContent = valid ? "" : "That edition size is outside the range. Choose 1 to 24 prints.";
  result.textContent = valid ? `Edition size confirmed for ${count} ${count === 1 ? "print" : "prints"}.` : "";
  if (!valid) copies.focus();
});
