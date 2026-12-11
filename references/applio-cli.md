# Applio command line reference

Applio repo: https://github.com/IAHispano/Applio (MIT license, release 3.7.1 in October 2026). Docs: https://docs.applio.org/

## Install (Linux, GPU machine)

```bash
git clone https://github.com/IAHispano/Applio.git
cd Applio
bash run-install.sh
bash run-applio.sh
```

`run-install.sh` installs build tools and ffmpeg, installs `uv` when missing, creates a `.venv` with Python 3.12 and installs the requirements with PyTorch from the `cu128` wheel index. The web UI is Gradio on `127.0.0.1` port `6969` by default. On a remote machine, reach it through an SSH tunnel to port 6969.

## Train a voice model

Dataset: a few minutes of clean speech from one speaker, varied phrases, pitches and delivery. Put the recordings in `assets/datasets/<name>/`.

In the web UI, open the Train tab:

- Preprocess: RVC version V2, sample rate 48000, automatic chunking.
- Extract: build the feature index for the model.
- Train: batch size 8 fits a 24 GB card. On a 16 GB T4, use batch 4. Example: 300 total epochs, save a checkpoint every 10 epochs.
- Index: build the retrieval index after training.

The same four steps also exist as `python core.py preprocess`, `extract`, `train` and `index`. Keep the exported `.pth` weights file and the matching `.index` file together. A model folder looks like this:

```text
Applio/
└── logs/
    └── <ModelName>/
        ├── <model>.pth
        └── <model>.index
```

## Convert narration (inference)

```bash
python core.py infer \
  --input_path input.wav \
  --output_path output.wav \
  --pth_path logs/<ModelName>/<model>.pth \
  --index_path logs/<ModelName>/<model>.index \
  --pitch 0 \
  --index_rate 0.75 \
  --volume_envelope 1 \
  --protect 0.5 \
  --f0_method rmvpe \
  --embedder_model contentvec
```

Starting values, not fixed rules. Raise `--index_rate` when the converted voice drifts away from the target, lower it when artifacts appear. Change `--pitch` in semitones when the target voice sits higher or lower than the source recording. Batch mode converts a whole folder of lines in one run.

## Voiceover workflow for the puppy videos

1. Write the narration lines per scene.
2. Generate a plain base narration with any text to speech voice, or record the voice actor directly.
3. Convert each line with the character model (one model per character).
4. Listen to every converted line before it goes into the edit.
5. Mix the converted voiceover under the video, keep the music low enough that the words stay clear.

## Rules

- Train only on a voice you own or have explicit permission to use.
- Never train on a real person's voice to make them say things they did not say.
- The puppy characters are fictional, so use a consented voice actor or the user's own voice as the base.
