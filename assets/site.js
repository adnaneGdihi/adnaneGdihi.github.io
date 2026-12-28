// Controls for the films, the step list on the first page, and copy buttons for the code blocks.
const still = matchMedia("(prefers-reduced-motion: reduce)").matches;

function makeButton(text, label, onclick) {
  const button = document.createElement("button");
  button.type = "button";
  button.textContent = text;
  if (label) button.setAttribute("aria-label", label);
  button.addEventListener("click", onclick);
  return button;
}

const dialog = document.createElement("dialog");
const large = document.createElement("img");
const stage = document.createElement("div");
stage.append(large);
dialog.append(makeButton("Close", "", () => dialog.close()), stage);
document.body.append(dialog);

for (const film of document.querySelectorAll(".film:not(.shot)") /* gallery.js looks after .shot */) {
  const img = film.querySelector("img");
  const source = film.querySelector("source");
  const gif = img.getAttribute("src"), poster = source.getAttribute("srcset");
  let playing = !still;
  const toggle = makeButton("", "", () => {
    playing = !playing;
    source.remove(); // from here on the button decides, not the media query
    img.src = playing ? gif : poster;
    label();
  });
  const label = () => {
    toggle.textContent = playing ? "Pause" : "Play";
    toggle.setAttribute("aria-label", `${toggle.textContent} animation: ${img.dataset.name}`);
  };
  label();
  const enlarge = makeButton("Enlarge", `Enlarge animation: ${img.dataset.name}`, () => {
    large.src = playing ? gif : poster;
    large.alt = img.alt;
    dialog.setAttribute("aria-label", img.dataset.name);
    dialog.showModal();
  });
  const controls = document.createElement("div");
  controls.className = "controls";
  controls.append(toggle, enlarge);
  film.querySelector("figcaption").append(controls);
}

for (const list of document.querySelectorAll(".steps")) {
  const items = [...list.children];
  const open = (item) => {
    for (const other of items) {
      other.classList.toggle("open", other === item);
      other.querySelector("h3 button").setAttribute("aria-expanded", other === item);
    }
  };
  for (const item of items) {
    const heading = item.querySelector("h3");
    heading.replaceChildren(makeButton(heading.textContent, "", () => open(item)));
  }
  list.classList.add("live");
  open(items[0]);
}

for (const block of document.querySelectorAll(".code")) {
  const button = document.createElement("button");
  button.className = "copy";
  button.textContent = "Copy";
  button.addEventListener("click", async () => {
    try {
      await navigator.clipboard.writeText(block.querySelector("code").textContent);
      button.textContent = "Copied";
    } catch {
      button.textContent = "Select and copy";
    }
    setTimeout(() => (button.textContent = "Copy"), 1800);
  });
  block.prepend(button);
}
