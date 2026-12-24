// The opening demo: choose which k-space samples are measured, see the zero-filled image.
const N = 256;
const $ = (id) => document.getElementById(id);
const kctx = $("kspace").getContext("2d");
const ictx = $("image").getContext("2d");

// Radix-2 FFT over one line of the complex arrays re/im, in place.
const cos = new Float64Array(N / 2), sin = new Float64Array(N / 2), rev = new Uint16Array(N);
for (let i = 0; i < N / 2; i++) {
  cos[i] = Math.cos((2 * Math.PI * i) / N);
  sin[i] = Math.sin((2 * Math.PI * i) / N);
}
for (let i = 0; i < N; i++) rev[i] = (rev[i >> 1] >> 1) | (i & 1 ? N >> 1 : 0);
const lr = new Float64Array(N), li = new Float64Array(N);
function line(re, im, start, stride, sign) {
  for (let i = 0; i < N; i++) {
    lr[rev[i]] = re[start + i * stride];
    li[rev[i]] = im[start + i * stride];
  }
  for (let size = 2; size <= N; size *= 2) {
    const half = size / 2, step = N / size;
    for (let a = 0; a < N; a += size) {
      for (let j = 0; j < half; j++) {
        const c = cos[j * step], s = sign * sin[j * step], p = a + j, q = p + half;
        const xr = lr[q] * c - li[q] * s, xi = lr[q] * s + li[q] * c;
        lr[q] = lr[p] - xr; li[q] = li[p] - xi;
        lr[p] += xr; li[p] += xi;
      }
    }
  }
  for (let i = 0; i < N; i++) {
    re[start + i * stride] = lr[i] / 16; // sqrt(256): orthonormal
    im[start + i * stride] = li[i] / 16;
  }
}
function fft2(re, im, sign) {
  for (let y = 0; y < N; y++) line(re, im, y * N, 1, sign);
  for (let x = 0; x < N; x++) line(re, im, x, N, sign);
}
const sign = (i) => ((i % N) + ((i / N) | 0)) & 1 ? -1 : 1; // centres k-space in the picture

const kr = new Float64Array(N * N), ki = new Float64Array(N * N);
const level = new Uint8Array(N * N), mask = new Uint8Array(N * N);
const re = new Float64Array(N * N), im = new Float64Array(N * N);
const kpix = kctx.createImageData(N, N), ipix = ictx.createImageData(N, N);
let pattern = "lines", queued = false;

function paint() {
  queued = false;
  let count = 0;
  for (let i = 0; i < N * N; i++) {
    const on = mask[i], v = level[i], j = i * 4;
    count += on;
    re[i] = on ? kr[i] : 0;
    im[i] = on ? ki[i] : 0;
    kpix.data[j] = on ? v * 0.45 : v * 0.16;
    kpix.data[j + 1] = on ? 25 + v * 0.8 : v * 0.16;
    kpix.data[j + 2] = on ? 60 + v : v * 0.16;
    kpix.data[j + 3] = 255;
  }
  fft2(re, im, 1);
  for (let i = 0; i < N * N; i++) {
    const v = Math.min(255, Math.hypot(re[i], im[i])), j = i * 4;
    ipix.data[j] = ipix.data[j + 1] = ipix.data[j + 2] = v;
    ipix.data[j + 3] = 255;
  }
  kctx.putImageData(kpix, 0, 0);
  ictx.putImageData(ipix, 0, 0);
  $("speed").textContent = count ? `${((N * N) / count).toFixed(1)}×` : "–";
  $("share").textContent = `${((100 * count) / (N * N)).toFixed(0)}% of k-space measured`;
}
const refresh = () => { if (!queued) { queued = true; requestAnimationFrame(paint); } };

// Centre lines first, then the rest in an evenly spreading order.
const order = [...Array(N).keys()].sort((a, b) => rank(a) - rank(b));
function rank(y) {
  const d = Math.abs(y - N / 2);
  return d <= 8 ? d / 1000 : 1 + ((y * 0.6180339887) % 1);
}
function measure(percent) {
  mask.fill(0);
  if (pattern === "lines") {
    for (const y of order.slice(0, Math.round((percent / 100) * N))) mask.fill(1, y * N, y * N + N);
  } else {
    // Golden-angle spokes, added until the requested share of k-space is covered.
    let left = Math.round((percent / 100) * N * N);
    for (let s = 0; left > 0 && s < 4000; s++) {
      const a = (s * 111.246117975 * Math.PI) / 180, dx = Math.cos(a), dy = Math.sin(a);
      for (let r = -181; r <= 181; r += 0.5) {
        const x = Math.round(N / 2 + r * dx), y = Math.round(N / 2 + r * dy);
        if (x >= 0 && y >= 0 && x < N && y < N && !mask[y * N + x]) { mask[y * N + x] = 1; left--; }
      }
    }
  }
  refresh();
}

let intro = 0;
const stopIntro = () => { cancelAnimationFrame(intro); };
const amount = $("amount");
amount.addEventListener("input", () => { stopIntro(); measure(+amount.value); });
for (const b of document.querySelectorAll("[data-pattern]")) {
  b.addEventListener("click", () => {
    stopIntro();
    pattern = b.dataset.pattern;
    for (const o of document.querySelectorAll("[data-pattern]")) o.setAttribute("aria-pressed", o === b);
    measure(+amount.value);
  });
}
$("clear").addEventListener("click", () => { stopIntro(); mask.fill(0); refresh(); });

function brush(e) {
  const box = $("kspace").getBoundingClientRect();
  const cx = ((e.clientX - box.left) / box.width) * N, cy = ((e.clientY - box.top) / box.height) * N, r = 9;
  for (let y = Math.max(0, Math.ceil(cy - r)); y < Math.min(N, cy + r); y++)
    for (let x = Math.max(0, Math.ceil(cx - r)); x < Math.min(N, cx + r); x++)
      if ((x - cx) ** 2 + (y - cy) ** 2 < r * r) mask[y * N + x] = 1;
  refresh();
}
$("kspace").addEventListener("pointerdown", (e) => { stopIntro(); $("kspace").setPointerCapture(e.pointerId); brush(e); });
$("kspace").addEventListener("pointermove", (e) => { if (e.buttons) brush(e); });

const slice = new Image();
slice.onload = () => {
  ictx.drawImage(slice, 0, 0, N, N);
  const px = ictx.getImageData(0, 0, N, N).data;
  for (let i = 0; i < N * N; i++) kr[i] = px[i * 4] * sign(i);
  fft2(kr, ki, -1);
  let top = 0;
  for (let i = 0; i < N * N; i++) top = Math.max(top, Math.log1p(Math.hypot(kr[i], ki[i])));
  for (let i = 0; i < N * N; i++) level[i] = (255 * Math.log1p(Math.hypot(kr[i], ki[i]))) / top;
  const goal = +amount.value;
  if (matchMedia("(prefers-reduced-motion: reduce)").matches) return measure(goal);
  const start = performance.now();
  const step = (now) => {
    const t = Math.min(1, (now - start) / 3000);
    amount.value = Math.max(1, goal * t);
    measure(+amount.value);
    if (t < 1) intro = requestAnimationFrame(step);
  };
  intro = requestAnimationFrame(step);
};
slice.src = "assets/img/slice.png";
