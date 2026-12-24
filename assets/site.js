// Play/pause for the GIF films, and copy buttons for the code blocks.
const still = matchMedia("(prefers-reduced-motion: reduce)").matches;

for (const film of document.querySelectorAll(".film")) {
  const img = film.querySelector("img");
  const source = film.querySelector("source");
  const button = film.querySelector(".toggle");
  const gif = img.getAttribute("src");
  let playing = !still;
  const label = () => {
    button.textContent = playing ? "Pause" : "Play";
    button.setAttribute("aria-label", `${button.textContent} animation: ${img.dataset.name}`);
  };
  button.hidden = false;
  label();
  button.addEventListener("click", () => {
    playing = !playing;
    source.remove(); // from here on the button decides, not the media query
    img.src = playing ? gif : source.getAttribute("srcset");
    label();
  });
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
