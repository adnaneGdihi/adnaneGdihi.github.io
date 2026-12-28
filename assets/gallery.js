// The simulator page: films play while on screen, a search narrows them and any one can be enlarged.
// Uses makeButton and `still` (reduced motion) from site.js.
const shots = [...document.querySelectorAll(".shot")].map((figure) => {
  const img = figure.querySelector("img");
  const scene = figure.closest(".scene");
  return {
    img,
    scene,
    title: scene.querySelector("h3").textContent,
    text: figure.querySelector("figcaption span").textContent,
    poster: img.getAttribute("src"),
    gif: img.dataset.gif,
    playing: !still,
    visible: false,
  };
});

// Only a film that is both on screen and not paused loads its GIF: together they weigh about 60 MB.
function draw(shot) {
  const next = shot.playing && shot.visible ? shot.gif : shot.poster;
  if (shot.img.getAttribute("src") !== next) shot.img.src = next;
}

const seen = new IntersectionObserver(
  (entries) => {
    for (const entry of entries) {
      const shot = shots.find((s) => s.img === entry.target);
      clearTimeout(shot.timer);
      // A film that only flies past, as on a jump to another area, never starts to load.
      if (entry.isIntersecting) {
        shot.timer = setTimeout(() => {
          shot.visible = true;
          draw(shot);
        }, 250);
      } else {
        shot.visible = false;
        draw(shot);
      }
    }
  },
  { threshold: 0.25 },
);

// The enlarged view steps through the films that the search has left.
const viewer = document.createElement("dialog");
viewer.className = "viewer";
const viewTitle = document.createElement("h3");
viewTitle.id = "viewer-title";
viewer.setAttribute("aria-labelledby", viewTitle.id);
const viewImage = document.createElement("img");
const viewStage = document.createElement("div");
viewStage.className = "stage";
viewStage.append(viewImage);
const viewText = document.createElement("p");
let list = shots;
let at = 0;

function show(k) {
  at = (k + list.length) % list.length;
  const shot = list[at];
  viewTitle.textContent = shot.title;
  viewText.textContent = shot.text;
  viewImage.src = shot.playing ? shot.gif : shot.poster;
  viewImage.alt = shot.img.alt;
}

const viewControls = document.createElement("div");
viewControls.className = "controls";
viewControls.append(
  makeButton("←", "Previous animation", () => show(at - 1)),
  makeButton("→", "Next animation", () => show(at + 1)),
  makeButton("Close", "", () => viewer.close()),
);
const bar = document.createElement("div");
bar.className = "bar";
bar.append(viewTitle, viewControls);
viewer.append(bar, viewStage, viewText);
viewer.addEventListener("keydown", (event) => {
  if (event.key === "ArrowLeft") show(at - 1);
  if (event.key === "ArrowRight") show(at + 1);
});
document.body.append(viewer);

function enlarge(shot) {
  list = shots.filter((s) => !s.scene.hidden);
  show(list.indexOf(shot));
  viewer.showModal();
}

for (const shot of shots) {
  const toggle = makeButton("", "", () => {
    shot.playing = !shot.playing;
    label();
    draw(shot);
  });
  const label = () => {
    toggle.textContent = shot.playing ? "Pause" : "Play";
    toggle.setAttribute("aria-label", `${toggle.textContent} animation: ${shot.title}`);
  };
  label();
  const controls = document.createElement("div");
  controls.className = "controls";
  controls.append(toggle, makeButton("Enlarge", `Enlarge animation: ${shot.title}`, () => enlarge(shot)));
  shot.img.closest("figure").querySelector("figcaption").append(controls);
  shot.img.addEventListener("click", () => enlarge(shot));
  seen.observe(shot.img);
}

const find = document.querySelector("#find");
find.hidden = false;
find.addEventListener("input", () => {
  const words = find.value.toLowerCase().trim().split(/\s+/);
  for (const shot of shots) shot.scene.hidden = !words.every((w) => shot.scene.dataset.q.includes(w));
  const sections = [...document.querySelectorAll("main section")];
  for (const section of sections) section.hidden = !section.querySelector(".scene:not([hidden])");
  document.querySelector("#none").hidden = sections.some((section) => !section.hidden);
  // Far down the page, the matches would otherwise be left above the screen.
  const first = sections.find((section) => !section.hidden);
  if (first && first.getBoundingClientRect().top < 0) first.scrollIntoView({ behavior: "instant" });
});
