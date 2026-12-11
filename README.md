# Blender GPU on Kaggle and Character VO with Applio

Render a Blender character animation on Kaggle's free GPU, then voice the characters with Applio voice conversion. Built for short-form character videos, first used for the Noodle Pup and Phone Pup puppy shorts.

## What this skill covers

- **Blender on Kaggle GPU (free):** 2x NVIDIA T4 (16 GB each), about 30 GPU hours a week, at most 12 hours per session. Headless Cycles rendering with OptiX first and CUDA as fallback.
- **Character voiceover with Applio:** RVC voice conversion. Train one voice model per character, then convert narration into each character's voice from the command line.
- **Reference style:** watercolour storybook puppies, vertical 9:16 short video, Indonesian narration with burned-in captions.

## Contents

- `SKILL.md` — the full playbook
- `skill.yaml` — skill metadata
- `scripts/gpu_setup.py` — Blender script that turns on Cycles GPU rendering (OptiX, CUDA fallback)
- `scripts/render-kaggle-notebook.ipynb` — ready Kaggle notebook template for the headless render
- `references/applio-cli.md` — Applio install, training and inference commands
- `references/puppy-shorts-style.md` — format and style notes for the puppy videos
- `references/noodle-phone-pup-character-sheet.jpg` — character sheet for Noodle Pup and Phone Pup

## Quick start

1. Prepare the scene locally, pack the textures, bake the simulations.
2. Open the Kaggle notebook template, turn on GPU T4 x2 and Internet, upload the `.blend` file.
3. Render one test frame, then the full animation to `/kaggle/working`, then encode with ffmpeg.
4. Train one Applio voice model per character, convert the narration lines, mix them under the video.

## Notes

- Kaggle needs a phone-verified account for the GPU and internet toggles. Check the remaining quota with `kaggle quota` before a long job.
- Read the current Kaggle terms of service before rendering anything for a monetized channel.
- Train Applio only on a voice you own or have explicit permission to use.
- This method is assembled from official docs and guides checked in December 2026. It has not been run end to end on a connected Kaggle account yet.

## License

Skill text: CC0. Applio is MIT licensed (see its own repository). Blender is GPL licensed.
