"""Every word on the site: alt texts, captions, headings and the order of the sections."""

MR = "https://github.com/adnaneGdihi/spectraMR"
IO = "https://github.com/adnaneGdihi/spectramr_io"
DOCS = "https://spectramr.readthedocs.io/en/latest/"
MR_INSTALL = 'pip install "spectramr[mri] @ git+https://github.com/adnaneGdihi/spectraMR"'
IO_INSTALL = "pip install spectramr-io"

NAV = [("index.html", "Overview"), ("spectramr.html", "spectraMR"), ("spectramr-io.html", "spectramr_io"), (DOCS, "Docs")]

ALT = {
    "system": "A scan moves through six stations. In spectramr_io it is read, transformed and cut into patches. In spectraMR it trains a network and the result is scored. spectramr_io then saves the image.",
    "layers": "An arrow runs down the six layers of spectraMR, from the command line to core and config. An import from models up to pipelines is crossed out. An import of the shared Fourier transform is allowed.",
    "registry": "Three lines of a YAML file each build one part: network, training step and loss. Changing a name changes the part. The misspelled name swinnir is reported as not registered.",
    "audit": "Four configurations go through four audit tiers. Three stop at tier 0, 1 and 2 with a named error. The fourth passes all of them.",
    "strategies": "Four training steps in turn: reconstruction, adversarial, cold diffusion and self-supervised.",
    "plugins": "A class marked with a decorator appears in the spectraMR model registry and is then selected by name in a YAML file.",
    "data_consistency": "Measured k-space lines are placed over an estimate. The combined image scores 25.6 dB, against 22.8 dB for the measured lines alone and 22.7 dB for the estimate.",
    "io_layers": "A Python call passes through a binding layer to four Rust threads. Each thread fills parts of one brain image, which is returned to Python.",
    "partial_read": "Loading a whole volume reads 16.8 MB. Loading eight slices with a selector reads 2.1 MB.",
    "data_path": "Four CPU threads decode volumes. Finished k-space waits in memory, moves to the GPU, becomes an image there and is used for training.",
    "speedup": "Four bars count training steps for nine seconds. They end at 30, 73, 81 and 111 steps.",
    "prefetch": "Two timelines. When each copy happens before its training step, five batches finish and the GPU waits 150 ms. When the next batch is copied during training, eight finish and it waits 25 ms.",
    "patch_queue": "Patches from three brain scans are shuffled into a queue of twelve. A batch of four patches holds all three subjects.",
    "staging": "Two set-ups load 21.6 GB. The one that copies everything first needs 123 seconds for 2,000 batches. The one that trains during the copy needs 77 seconds.",
    "coils": "Four coil images are weighted by their sensitivity maps and added into one brain image.",
    "acceleration_masks": "Eight k-space sampling masks lose points as acceleration rises from 1 to 16. The image beside each mask gets blurred or streaked.",
    "radial": "A brain image sharpens as the number of radial spokes grows from 3 to 233. At each step the L1 wavelet reconstruction scores higher than gridding.",
    "reconstruction": "Four iterative solvers reduce the error of an undersampled brain image over 24 iterations.",
    "degradations": "Eight brain images show scanner artefacts growing from none to severe, among them noise, motion, ghosts and distortion.",
}


def scene(film, title, text, caption):
    return {"film": film, "title": title, "text": text, "caption": caption}


REGISTRY = scene(
    "registry", "Choose the parts by name",
    "<p>Models, training strategies, losses and metrics live in registries, and the YAML file selects them. The loaded configuration is frozen: nothing changes it during the run.</p>",
    "The YAML is shortened. A complete file also declares its data, optimizer and metrics.",
)
AUDIT = scene(
    "audit", "Check before you train",
    "<p>The audit names the YAML key that is wrong and suggests a fix. By default, a warning is not a pass.</p>",
    "Times are per configuration. <code>spectramr audit</code> covers tiers 0 and 1, <code>--probe</code> adds tier 2, and tier 3 is a short training run on your data.",
)
STRATEGIES = scene(
    "strategies", "Many ways to train",
    "<p>Supervised, adversarial, diffusion, variational, self-supervised and physics-driven training share the same data, models and reports. That makes them comparable.</p>",
    "Schematic. The name at the top right is the value you write in the YAML.",
)
DATA_PATH = scene(
    "data_path", "From storage to training",
    "<p>Threads decode volumes ahead of the GPU. Coil combination, degradation, augmentation and normalization can run on the GPU, next to the training.</p>",
    "Schematic. Each colour follows one volume.",
)

FOOTER = f"""<footer><div class="wrap">
<div>
<p><strong>Not for clinical use.</strong> Both projects are research software. They are not medical devices, and no regulatory authority has evaluated them.</p>
<p>The brain scans come from <a href="https://doi.org/10.5281/zenodo.8056074">M4Raw</a> (Lyu et al., <a href="https://doi.org/10.1038/s41597-023-02181-4">Scientific Data 10, 264, 2023</a>), under <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>. They were changed: repetitions were averaged, and the images were combined, cropped, resized, degraded and reconstructed.</p>
</div>
<div><strong>spectraMR</strong><ul>
<li><a href="{MR}">Source on GitHub</a></li><li><a href="{DOCS}">Documentation</a></li><li><a href="https://pypi.org/project/spectramr/">PyPI package</a></li><li><a href="https://doi.org/10.5281/zenodo.22291316">Cite with DOI</a></li><li><a href="{MR}/blob/main/LICENSE">Apache 2.0 licence</a></li></ul></div>
<div><strong>spectramr_io</strong><ul>
<li><a href="{IO}">Source on GitHub</a></li><li><a href="{IO}/blob/main/docs/python-guide.md">Python guide</a></li><li><a href="https://pypi.org/project/spectramr-io/">PyPI package</a></li><li><a href="https://doi.org/10.5281/zenodo.25610808">Cite with DOI</a></li><li><a href="{IO}/blob/main/LICENSE">Apache 2.0 licence</a></li></ul></div>
</div></footer>"""

# ---------------------------------------------------------------- overview
INDEX = {
    "file": "index.html",
    "theme": "home-page",
    "toc": False,
    "title": "spectraMR: train MRI reconstruction models from raw scan files",
    "description": "Two open-source packages for MRI research: spectraMR trains reconstruction models from one YAML file, and spectramr_io feeds them from raw scan files in Rust and CUDA.",
    "intro": """<div class="intro">
<h1>Train MRI reconstruction models from raw scan files</h1>
<p class="lead"><a class="mr" href="spectramr.html">spectraMR</a> trains and evaluates the models. <a class="io" href="spectramr-io.html">spectramr_io</a> reads the scans and keeps the GPU supplied. Both are open source.</p>
</div>
<div class="scanner">
<figure><canvas id="kspace" width="256" height="256" role="img" aria-label="k-space of a brain slice. Measured samples are blue."></canvas>
<figcaption>What the scanner measures: k-space. Drag here to measure more.</figcaption></figure>
<figure><canvas id="image" width="256" height="256" role="img" aria-label="The brain image given by the measured samples alone."></canvas>
<figcaption>The image those measurements give, before any reconstruction.</figcaption></figure>
<div class="panel">
<div><output id="speed" for="amount">–</output><span>fewer samples than a full scan</span></div>
<fieldset><legend>Sampling pattern</legend><button type="button" data-pattern="lines" aria-pressed="true">Lines</button><button type="button" data-pattern="spokes" aria-pressed="false">Spokes</button></fieldset>
<div><label for="amount" id="share">25% of k-space measured</label><input id="amount" type="range" min="1" max="100" value="25"></div>
<button type="button" id="clear">Clear k-space</button>
<p>Fewer samples make a faster scan and a worse image. Closing that gap is what these tools are for.</p>
</div>
</div>
<noscript><p>This demo needs JavaScript. The animations below work without it.</p></noscript>""",
    "sections": [
        {"title": "Two packages, one run", "parts": [
            ("wide", scene(
                "system", "How they fit together",
                """<p><strong class="io">spectramr_io</strong> is a Rust library with a Python interface. It reads and writes MRI files, builds training batches on the CPU or the GPU, and reconstructs images with classical solvers. You can use it alone, in any PyTorch or NumPy project.</p>
<p><a href="spectramr-io.html">How spectramr_io works</a></p>
<p><strong class="mr">spectraMR</strong> is a framework for reconstruction, super-resolution, quantitative mapping and generative models. It gets all its data through spectramr_io.</p>
<p><a href="spectramr.html">How spectraMR works</a></p>""",
                "Orange is Rust and CUDA. Blue is Python and PyTorch. Schematic: the image at Score and Save is the original scan, not a network output.")),
        ]},
        {"title": "What happens in a run", "parts": [
            ("stepper",
             {**REGISTRY, "title": "Describe it in YAML", "text": "<p>Models, training strategies and losses are chosen by name. To compare two networks, change one line. A name that does not exist is an error, never a silent default.</p>"},
             {**AUDIT, "title": "Audit it", "text": "<p>Most broken experiments can be spotted before they use a GPU. The audit runs the cheap checks first and stops at the first failure.</p>"},
             {**DATA_PATH, "title": "Feed the GPU", "text": "<p>spectramr_io decodes volumes on CPU threads ahead of time, so the next batch is ready when the GPU asks for it.</p>"},
             {**STRATEGIES, "title": "Train it", "text": "<p>The strategy defines the training step: what goes in, what the output is compared with, and which networks are updated.</p>"}),
        ]},
        {"id": "start", "title": "Install", "parts": [
            ("html", '<div class="pair install"><div><h3 class="mr">spectraMR</h3>'),
            ("code", MR_INSTALL),
            ("html", '<p>Python 3.12 or newer. Training needs an NVIDIA GPU unless you ask for the CPU. This installs the current version from GitHub, with spectramr_io included.</p>\n<p><a href="spectramr.html#start">First steps with spectraMR</a></p></div>\n<div><h3 class="io">spectramr_io</h3>'),
            ("code", IO_INSTALL),
            ("html", '<p>Python 3.12 or newer on 64-bit Intel or AMD Linux. The same package runs with or without a GPU, and you do not need the CUDA toolkit.</p>\n<p><a href="spectramr-io.html#start">First steps with spectramr_io</a></p></div></div>'),
        ]},
    ],
}

# ---------------------------------------------------------------- spectraMR
SPECTRAMR = {
    "file": "spectramr.html",
    "theme": "mr-page",
    "toc": True,
    "title": "spectraMR: how the framework works",
    "description": "How spectraMR turns one YAML file into a checked, trained and evaluated MRI reconstruction experiment. Architecture, audit, training strategies, physics and plugins, in animations.",
    "intro": """<div class="intro">
<h1>One YAML file, one MRI experiment</h1>
<p class="lead">spectraMR is a PyTorch framework for MRI reconstruction, super-resolution, quantitative mapping and generative models.</p>
</div>""",
    "sections": [
        {"id": "architecture", "title": "Architecture", "parts": [
            ("pair",
             scene("layers", "Layers with one direction",
                   "<p>Each layer imports from the layers below it, so a network never depends on the command line. Shared physics code, such as the Fourier transform, is the exception: every layer may use it.</p>",
                   "The path of one <code>spectramr train</code> command, from the terminal down to the configuration."),
             REGISTRY),
        ]},
        {"id": "training", "title": "Training", "parts": [("wide", STRATEGIES)]},
        {"id": "physics", "title": "MRI physics", "parts": [
            ("flipped", scene(
                "data_consistency", "Keep what the scanner measured",
                "<p>Data consistency puts the scan's own measurements back into the result, so the network only fills the gaps.</p><p>Fourier transforms, sampling masks, coil maps and signal models are shared modules too, so every experiment uses the same conventions.</p>",
                "Computed with the framework's operators at one in four lines plus the centre. The estimate is a blurred copy of the scan that stands in for a network output.")),
        ]},
        {"id": "audit", "title": "Audit and plugins", "parts": [
            ("pair", AUDIT,
             scene("plugins", "Your code, outside the framework",
                   "<p>Register a model, loss or metric from your own package. spectraMR finds it through an entry point, an environment variable or the YAML. A plugin never silently replaces a built-in model.</p>",
                   f'Details are in the <a href="{DOCS}plugins.html">plugin guide</a>.')),
        ]},
        {"id": "scope", "title": "What it covers", "short": "Scope", "parts": [
            ("html", f"""<dl class="facts">
<div><dt>registered models</dt><dd>617</dd></div>
<div><dt>metrics</dt><dd>331</dd></div>
<div><dt>losses</dt><dd>229</dd></div>
<div><dt>training strategies</dt><dd>165</dd></div>
</dl>
<p>Counted in version 1.4.1 with the <code>mri</code> extra. Registered means that a configuration can select it, not that it has been benchmarked.</p>
<div class="scroll"><table>
<tr><th scope="col">Grade</th><th scope="col">Imaging regimes</th></tr>
<tr><td>Live</td><td>Structural, quantitative, diffusion-weighted, dynamic, functional, perfusion, flow, spectroscopy and fingerprinting MRI</td></tr>
<tr><td>Not implemented</td><td>CT, X-ray, ultrasound, optical imaging and NMR spectroscopy. These names are reserved and raise an error.</td></tr>
</table></div>
<p>A test compares each grade with the code. The <a href="{DOCS}known_limitations.html">known limitations</a> page lists what does not work as you might expect.</p>"""),
        ]},
        {"id": "start", "title": "First steps", "parts": [
            ("code", MR_INSTALL),
            ("html", "<p>Run one forward pass through a registered network:</p>"),
            ("code", """import torch
from spectramr.models.init_registry import populate_model_registry
from spectramr.models.registry import MODEL_REGISTRY

populate_model_registry()    # the registry is empty until you call this

entry = MODEL_REGISTRY.get("toeplitz_attention_unet")
model = entry["class"](in_channels=2, out_channels=2)
y = model(torch.randn(1, 2, 64, 64))    # torch.Size([1, 2, 64, 64])"""),
            ("html", f'<p>Then copy the <a href="{MR}/blob/main/experiments/templates/comprehensive_config_template.yaml">configuration template</a>, point it at your data, and audit it before you train:</p>'),
            ("code", "spectramr audit my_experiment.yaml\nspectramr train --config my_experiment.yaml"),
            ("html", f'<p>The audit needs Bend 2 on your machine, and it fails until the file names your data. The <a href="{DOCS}getting_started.html">getting started guide</a> covers both. For an older GPU such as the V100, install PyTorch first from its CUDA 12.6 index.</p>'),
        ]},
    ],
}

# ---------------------------------------------------------------- spectramr_io
SPECTRAMR_IO = {
    "file": "spectramr-io.html",
    "theme": "io-page",
    "toc": True,
    "title": "spectramr_io: how the data library works",
    "description": "How spectramr_io reads MRI files, feeds a GPU and reconstructs images from Python, with Rust threads and CUDA kernels. Explained in animations.",
    "intro": """<div class="intro">
<h1>MRI files in, training batches out</h1>
<p class="lead">spectramr_io reads scans, feeds a GPU and reconstructs images. The work runs in Rust and CUDA, and you call it from Python.</p>
</div>""",
    "sections": [
        {"id": "architecture", "title": "Architecture", "parts": [
            ("pair",
             scene("io_layers", "A thin Python layer",
                   "<p>The core is plain Rust and knows nothing about Python. A binding layer checks each request and releases Python's global lock (the GIL) while threads do the work.</p>",
                   "A chunked HDF5 file, decoded on threads into one output array."),
             scene("partial_read", "Read only what you need",
                   "<p>Every reader accepts a selector, so one slice of a large volume does not need the whole file in memory.</p>",
                   "For an uncompressed <code>.npy</code> file. A compressed file must still decode the blocks that hold your slices.")),
        ]},
        {"id": "formats", "title": "One call for every format", "short": "Formats", "parts": [
            ("html", """<p><code>load</code> takes the format from the file name and returns the array with its metadata. An unknown format is an error.</p>
<div class="scroll"><table>
<tr><th scope="col">Kind</th><th scope="col">Reads</th><th scope="col"><code>save</code> writes</th></tr>
<tr><td>Scanner and raw data</td><td>DICOM, ISMRMRD, Siemens TWIX, BART cfl</td><td>None</td></tr>
<tr><td>Volumes</td><td>NIfTI, NRRD, MetaImage, GIPL</td><td>NIfTI</td></tr>
<tr><td>Arrays</td><td>HDF5, npy and npz, MATLAB mat, PyTorch pt</td><td>npy, npz. HDF5 has its own function, <code>write_h5</code></td></tr>
<tr><td>Pictures</td><td>PNG, JPEG</td><td>PNG, WebP</td></tr>
</table></div>"""),
        ]},
        {"id": "loading", "title": "Feeding the GPU", "short": "Loading", "parts": [
            ("wide", DATA_PATH),
            ("flipped", scene(
                "speedup", "What each change gains",
                "<p>When the loader is the limit, moving its work to the GPU shortens every step. If the GPU is already the limit, a faster loader cannot help.</p>",
                "One VAE-GAN on one V100, played in real time. The last row was measured before coil combination moved to the GPU.")),
            ("pair",
             scene("prefetch", "Prefetching",
                   "<p>The next batch is copied while the current one is being used, so a step can start at once.</p>",
                   "250 MiB batches on a V100."),
             scene("patch_queue", "Patch queue",
                   "<p>One volume gives many patches. The queue shuffles them so that a batch mixes subjects, and each file is read once.</p>",
                   "Three subjects, a shuffled queue and a batch of four.")),
            ("wide", scene(
                "staging", "Staging on a cluster",
                "<p>Files move to the node's fast memory disk while the first batches are read from shared storage.</p>",
                'Measured with a cold cache and four threads. Once the files are cached, both ways are equally fast. The copy is driven by <a href="spectramr.html">spectraMR</a>.')),
        ]},
        {"id": "operations", "title": "MRI operations", "short": "Operations", "parts": [
            ("pair",
             scene("coils", "Coil combination", "<p>Each receive coil sees part of the head. Their images are weighted by coil maps and added.</p>",
                   "Four coils of one slice."),
             scene("acceleration_masks", "Sampling masks", "<p>Ten mask families decide which part of k-space is measured. The same seed always gives the same mask.</p>",
                   "Eight of the ten families. The image is shown without reconstruction.")),
            ("pair",
             scene("radial", "Radial sampling", "<p>Spokes at the golden angle cover k-space evenly, however many you measure.</p>",
                   "The same spokes, gridded directly and reconstructed with an L1 wavelet prior."),
             scene("reconstruction", "Iterative reconstruction", "<p>More than 100 named methods, from CG-SENSE to parameter mapping, share one <code>solve</code> call.</p>",
                   "Four solvers with one in three k-space lines. The lower row is the error.")),
            ("flipped", scene(
                "degradations", "Simulated artefacts",
                "<p>Degrade clean scans with noise, motion, field errors and hardware faults, to train or test a model against them.</p>",
                "Eight of the 67 artefacts, from none to severe.")),
        ]},
        {"id": "start", "title": "First steps", "parts": [
            ("code", IO_INSTALL + " torch"),
            ("html", "<p>Write a volume, then read part of it back:</p>"),
            ("code", """import numpy as np
import spectramr_io as sio

volume = np.random.default_rng(0).random((8, 64, 64), dtype=np.float32)
sio.save("scan.nii.gz", volume, affine=np.eye(4))
array, attrs = sio.load("scan.nii.gz")

sio.save("scan.npy", volume)
first_two = sio.load("scan.npy", selector=(slice(0, 2),)).array"""),
            ("html", "<p>Look up a reconstruction method and its parameters:</p>"),
            ("code", """from spectramr_io import solvers

print(solvers.list_solvers())
print(solvers.solver_meta("cg_sense"))"""),
            ("html", f'<p>For reconstruction, your tensors decide the device: CPU tensors run on the CPU, CUDA tensors on the GPU. The <a href="{IO}/blob/main/docs/python-guide.md">Python guide</a> continues to a full reconstruction and a training loop. These functions are not differentiable, so call them outside the part of the model you train through.</p>'),
        ]},
    ],
}

PAGES = [INDEX, SPECTRAMR, SPECTRAMR_IO]
