// The host can change the accent without modifying the source or disclosure state.
class FieldDisclosure extends HTMLElement {
  static observedAttributes = ["accent"];

  connectedCallback() {
    if (this.shadowRoot) return;
    const root = this.attachShadow({ mode: "open" });
    root.innerHTML = `
      <style>
        :host { display:block; color:#242a27; --accent:#316447; }
        details { background:#fcfcf9; border:1px solid #bdc8bf; border-inline-start:5px solid var(--accent);
          border-radius:.3rem; font:1rem/1.55 system-ui,sans-serif; }
        summary { padding:.85rem 1rem; cursor:pointer; color:var(--accent); font-weight:650; }
        summary:focus-visible { outline:3px solid currentColor; outline-offset:2px; }
        .body { padding:0 1rem 1rem; }
      </style>
      <details><summary></summary><div class="body"><slot></slot></div></details>`;
    root.querySelector("summary").textContent = this.getAttribute("label") || "Field notes";
    root.querySelector("details").open = this.hasAttribute("open");
    this.applyAccent();
  }

  attributeChangedCallback() { this.applyAccent(); }

  applyAccent() {
    const value = this.getAttribute("accent");
    if (value && CSS.supports("color", value)) this.style.setProperty("--accent", value);
    else this.style.removeProperty("--accent");
  }
}
if (!customElements.get("field-disclosure")) customElements.define("field-disclosure", FieldDisclosure);
