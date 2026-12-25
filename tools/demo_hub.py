"""Build spectraMR's dashboard over made-up runs, to photograph it (needs spectramr):  python tools/demo_hub.py OUT

The pages are the real ones that `spectramr report --dashboard` writes. Every run, score and curve in them is invented,
and the arms have neutral names so that nobody reads a result into them.
"""

import json
import math
import random
import sys
from pathlib import Path

from gifkit import ROOT
from PIL import Image, ImageFilter
from spectramr.infrastructure.reporting.hub import build_hub

rng = random.Random(4)
SCAN = Image.open(ROOT / "assets/img/slice.png").convert("L")
MODELS = {"model_a": 31.2, "model_b": 34.6, "model_c": 33.1, "model_d": 33.8, "model_e": 32.4}


def run(folder, name, r, model, psnr, baseline, ok=True):
    d = folder / name
    (d / "logs").mkdir(parents=True)
    summary = {"run_id": f"{folder.name}_{name}", "success": ok, "duration_sec": rng.randint(9000, 40000), "model_type": model,
               "hardware": {"gpu_types": {"V100": 1}}}
    if not ok:
        summary["error"] = "CUDA out of memory"
    (d / "run_summary.json").write_text(json.dumps(summary))
    (d / "resolved_config.json").write_text(json.dumps({
        "model": {"model_type": model},
        "data": {"processing": {"transforms": [{"name": "mask", "kwargs": {"acceleration": r, "pattern": "equispaced"}}]}},
        "metadata": {"description": f"{model} at R={r}", "hypothesis": "Made-up run for a demonstration."},
    }))
    steps = range(0, 20001, 250)
    loss = [f"{s},{s // 1000},{0.02 + 0.3 * math.exp(-s / 3500) + rng.gauss(0, 0.004):.5f}" for s in steps]
    (d / "logs/training_metrics.csv").write_text("iteration,epoch,loss\n" + "\n".join(loss) + "\n")
    val = [f"{s},{psnr - 9 * math.exp(-s / 3800) + rng.gauss(0, 0.12):.3f}" for s in range(500, 20001, 500)]
    (d / "logs/validation_metrics.csv").write_text("iteration,val_psnr\n" + "\n".join(val) + "\n")
    for kind, blur in (("real", 0), ("fake", max(0.3, (37 - psnr) / 4))):
        folder_ = d / f"logs/metrics/{kind}_images"
        folder_.mkdir(parents=True)
        for k, step in enumerate((5000, 10000, 20000)):
            im = SCAN.filter(ImageFilter.GaussianBlur(blur * (3 - k) / 1.5)) if blur else SCAN
            im.save(folder_ / f"validation_epoch{k:03d}_step{step:06d}_t_{kind}_000.png")
    if ok:
        inf = d / "inference"
        (inf / "test").mkdir(parents=True)
        ssim = 0.62 + psnr / 120
        (inf / "test_metrics.json").write_text(json.dumps({"metrics": {"val_psnr": round(psnr, 2), "val_ssim": round(ssim, 4)}, "split": "test"}))
        (inf / "run_summary.json").write_text(json.dumps({"ended_at": "2026-12-01T00:00:00+00:00"}))
        rows = [f"s{s},{c},f{s},{z},{psnr + rng.gauss(0, 0.9):.2f}" for s in range(6) for c in ("T1", "T2", "FLAIR") for z in range(6)]
        (inf / "test/per_slice_metrics.csv").write_text("subject_id,contrast,file_id,slice_index,val_psnr\n" + "\n".join(rows) + "\n")
    return {"name": name, "output_dir": f"x/{name}", "status": "completed" if ok else "failed", "role": "baseline" if baseline else "variant"}


def main(out):
    root = Path(out) / "campaigns"
    for camp, about, models, rates in (
        ("acceleration_sweep", "How far can each model be accelerated?", MODELS, (4, 6, 8)),
        ("loss_ablation", "Which loss keeps fine detail?", {"loss_a": 32.8, "loss_b": 33.2, "loss_c": 33.0, "loss_d": 32.1}, (4,)),
        ("low_field", "Do the results hold at 0.3 T?", {"model_a": 29.4, "model_b": 31.8, "model_c": 30.9}, (2, 4)),
    ):
        folder = root / camp
        arms = []
        for r in rates:
            for i, (m, base) in enumerate(models.items()):
                psnr = base - 0.95 * (r - 4) + rng.gauss(0, 0.2)
                arms.append(run(folder, f"{m}_r{r}", r, m, psnr, i == 0, ok=not (m == "model_c" and r == 8)))
        (folder / "campaign_state.json").write_text(json.dumps({"description": about, "experiments": arms}))
    print(build_hub(root, Path(out) / "hub"))


if __name__ == "__main__":
    main(sys.argv[1])
