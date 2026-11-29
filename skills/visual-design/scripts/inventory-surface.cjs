// Evaluated inside the rendered page. Keep this function independent of Node.
module.exports = function inspectSurface() {
  const clean = (value) => (value || "").trim().replace(/\s+/g, " ").slice(0, 160);
  const all = [...document.querySelectorAll("body *")];
  const visible = (element) => element.checkVisibility({ checkOpacity: true, checkVisibilityCSS: true })
    && element.getBoundingClientRect().width > 0 && element.getBoundingClientRect().height > 0;
  const explicitRoles = {
    A: "link", BUTTON: "button", IMG: "img", TEXTAREA: "textbox", SELECT: "combobox",
    NAV: "navigation", MAIN: "main", ARTICLE: "article", FORM: "form", HEADER: "banner",
    DIALOG: "dialog", INPUT: "textbox", SUMMARY: "button", LABEL: "label", VIDEO: "video",
    CANVAS: "canvas", IFRAME: "iframe", SVG: "graphic"
  };
  const roleOf = (el) => {
    if (el.getAttribute("role")) return el.getAttribute("role");
    if (/^H[1-6]$/.test(el.tagName)) return "heading";
    if (el.tagName === "INPUT") {
      const types = { number: "spinbutton", checkbox: "checkbox", radio: "radio", range: "slider", submit: "button", button: "button" };
      return types[el.type] || "textbox";
    }
    return explicitRoles[el.tagName.toUpperCase()] || "text";
  };
  const style = (el) => {
    const s = getComputedStyle(el);
    return { font: s.fontFamily, size: s.fontSize, weight: s.fontWeight, leading: s.lineHeight,
      ink: s.color, background: s.backgroundColor, backgroundImage: s.backgroundImage !== "none",
      padding: s.padding, margin: s.margin, gap: s.gap, border: s.borderTop, radius: s.borderRadius,
      outline: s.outline, outlineOffset: s.outlineOffset, transition: s.transitionDuration, animation: s.animationName };
  };
  const inspected = all.filter((el) => visible(el) && el.matches(
    "h1,h2,h3,h4,h5,h6,a[href],button,input,select,textarea,img,svg,canvas,video,iframe,nav,main,article,header,form,label,summary,dialog,p,dt,dd,[role],[tabindex]"
  ));
  const groups = new Map();
  const opportunities = [];
  const notice = (element, reason, suggestion) => opportunities.push({ element, reason, suggestion });
  for (const el of inspected.slice(0, 700)) {
    const role = roleOf(el);
    const labelIds = (el.getAttribute("aria-labelledby") || "").split(/\s+/).filter(Boolean);
    const label = clean(labelIds.map((id) => document.getElementById(id)?.textContent || "").join(" ")
      || el.getAttribute("aria-label") || el.getAttribute("alt") || el.labels?.[0]?.innerText
      || (el.matches("a,button,summary,label,p,dt,dd,h1,h2,h3,h4,h5,h6,[role=alert],[role=status]") ? el.innerText : "")
      || el.getAttribute("title"));
    const rect = el.getBoundingClientRect();
    const size = [Math.round(rect.width), Math.round(rect.height)];
    const properties = style(el);
    const key = JSON.stringify([role, label, properties]);
    const source = el.currentSrc || el.getAttribute("src");
    let asset = null;
    if (source) {
      const url = new URL(source, document.baseURI);
      asset = url.origin === location.origin ? url.pathname : "embedded or external resource";
    }
    const group = groups.get(key) || { role, label, tag: el.localName, styles: properties, count: 0, examples: [] };
    group.count++;
    if (group.examples.length < 3) group.examples.push({ id: el.id || undefined, size, asset,
      href: el.matches("a[href]") && el.origin === location.origin ? el.pathname + el.search + el.hash : undefined,
      focused: document.activeElement === el, disabled: Boolean(el.disabled || el.getAttribute("aria-disabled") === "true"),
      invalid: el.getAttribute("aria-invalid") || undefined });
    groups.set(key, group);
    if (["button", "link"].includes(role) && (!label || /^(continue|submit|go|next)(\s|$)/i.test(label))) {
      notice(label || role, "The control name gives little detail about the outcome.", "Try the action and its destination in the visible name.");
    }
    if (["img", "graphic", "canvas"].includes(role)) notice(label || role, "Visible imagery gives the surface a visual identity.", "Review the original asset and its reuse terms before proposing a shared treatment.");
    if (["button", "link"].includes(role) && Math.min(...size) < 24) {
      notice(label || role, "The measured control box is under 24 CSS pixels in one dimension.", "Inspect target spacing and try the control at the narrow width.");
    }
  }
  return { title: document.title, heading: clean(document.querySelector("h1")?.innerText),
    pageSize: [document.documentElement.scrollWidth, document.documentElement.scrollHeight],
    horizontalOverflow: document.documentElement.scrollWidth > innerWidth + 1,
    candidateCount: inspected.length, omittedByElementLimit: Math.max(0, inspected.length - 700),
    groups: [...groups.values()], opportunities: opportunities.slice(0, 30),
    links: [...document.querySelectorAll("a[href]")].map((el, index) => ({ index, href: el.href, label: clean(el.innerText), visible: visible(el), download: el.hasAttribute("download"), newWindow: Boolean(el.target && el.target !== "_self") })).filter((l) => l.visible)
  };
};
