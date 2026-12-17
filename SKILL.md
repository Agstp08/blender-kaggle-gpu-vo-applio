# Blender GPU on Kaggle and Character VO with Applio

Render a Blender character animation on Kaggle's free GPU, then voice the characters with Applio voice conversion. Use this skill when the user asks to render Blender with a free cloud GPU or to make character voiceover with Applio, and for the puppy short-form videos the user makes with the Noodle Pup and Phone Pup characters.

Work in this order: prepare the scene on a local machine first, render it headless on Kaggle, encode the frames, then build the voiceover with Applio. Keep the two halves independent so a failed render never blocks the voice work and a failed voice model never blocks the render.

## Check the limits before you start

- Confirm the Kaggle account has a verified phone number, because the GPU toggle and the internet toggle both need one.

- Check the remaining quota with `kaggle quota` before a long job, because the free GPU gives about 30 GPU hours a week and the quota resets on Saturday at 00:00 UTC.

- Plan one session to last at most 12 hours, because Kaggle stops a GPU session after 12 hours.

- Confirm the scene fits in 16 GB of video memory per card, because the free GPU is two NVIDIA T4 cards with 16 GB each and a scene that does not fit fails or slows down sharply.

- Read the current Kaggle terms of service before rendering anything for a monetized channel, because some guides report that Kaggle notebooks are limited to personal non-commercial use.

## Prepare the scene locally

- Render the scene cleanly on a local machine first, because a scene that fails locally also fails on Kaggle and wastes quota.

- Pack every texture into the file with File then External Data then Pack Resources, then save, because a server has no access to the local texture paths.

- Bake every simulation cache before uploading, because a server cannot re-simulate what it cannot find.

- Set the frame range, resolution, samples and output format in Output Properties, set Cycles as the engine, and save, because headless rendering uses the saved settings.

- Keep the character look locked to the reference sheet in `references/noodle-phone-pup-character-sheet.jpg`, because the two puppies must look the same in every video.

- Use the style notes in `references/puppy-shorts-style.md` for framing, captions and length, because the reference video sets the format the audience already sees.

## Render headless on Kaggle

- Open a new Kaggle notebook, open the settings side panel, set the accelerator to GPU T4 x2 and switch Internet on, then restart the session if the settings changed after it started.

- Confirm the card is visible with `nvidia-smi` in the first cell, because a missing card means the GPU toggle is off.

- Download the official Linux build from download.blender.org, unpack it into a scratch folder and call it by its full path, because Kaggle has no Blender preinstalled.

- Upload the packed `.blend` file to the notebook, either as a dataset under `/kaggle/input` or by uploading it to `/kaggle/working`.

- Copy `scripts/gpu_setup.py` into `/kaggle/working` and pass it with `-P`, because it turns on Cycles GPU rendering with OptiX first and CUDA as the fallback.

- Render one test frame first with `-f 1`, open the frame and check textures, lights and timing, because one bad frame found early saves a whole session.

- Render the animation with `-a` and write the frames to `/kaggle/working`, because that folder is the auto-saved output that survives the session.

- Split a long animation into frame ranges with `-s` and `-e` across sessions when one session cannot finish it, because each session ends after 12 hours.

- Download the frames before the session ends, then join them with ffmpeg into an MP4, because the scratch space outside `/kaggle/working` is wiped when the session ends.

- Use the ready notebook in `scripts/render-kaggle-notebook.ipynb` as the starting point, because it already holds these steps as cells.

## Build the character voice with Applio

- Install Applio from its repository with `git clone https://github.com/IAHispano/Applio.git` followed by `bash run-install.sh`, then start it with `bash run-applio.sh`, because the install script builds the Python environment and the web UI runs on port 6969.

- Train only on a voice you own or have explicit permission to use, because cloning someone else's voice without consent can be illegal.

- Record a few minutes of clean speech from the voice actor with varied phrases, pitches and delivery, because a narrow dataset gives a flat and unstable model.

- Put the recordings in `assets/datasets/<name>`, then run preprocess with RVC V2 at 48 kHz, then extract, then train, then build the index, because each step feeds the next one.

- Pick a batch size that fits the card, and lower it when training runs out of memory, because a T4 holds 16 GB and the default batch for a larger card does not fit.

- Export the finished `.pth` weights file and the matching `.index` file together, because inference needs both.

- Convert the narration with `python core.py infer` and the flags in `references/applio-cli.md`, because the command line converts a whole folder of lines without opening the web UI.

- Build the voiceover in two steps when there is no recorded actor, because Applio also has a text to speech tab, so generate a plain narration first and convert it into the character voice second.

- Keep one model per character, because Noodle Pup and Phone Pup need different voices and mixing them in one model blurs both.

- Check every converted line by listening to it before it goes into the edit, because a bad conversion is cheaper to redo than a finished video.

## Emotion must follow the narration text (updated 2026-12-17)

- Applio/RVC changes voice colour; it does not invent emotion. The emotion must already be in the source performance before conversion.
- Split the script line by line and tag each line with its emotion from the text: hook/surprise, serious, warm, funny, sad, urgent, or calm closing.
- Generate or record the source voice per line with that emotion: varied pitch, pace, pauses, emphasis, and breath. Never convert one flat read and expect Applio to add feeling.
- Keep the approved locked voice profile/model for the character; do not swap models mid-video.
- Listen per line after conversion: if the emotion does not match the words, redo the source line first, then reconvert. Fix flat, cadel, or wrong-emotion lines before editing.
- For YouTube, tick the AI-content disclosure when the aired voice is AI-processed. Keep production-tool details internal, never on public pages.

## Put the video together

- Encode the rendered frames and the converted voiceover into one 9:16 MP4 with ffmpeg, because the puppy videos publish as vertical short-form video.

- Add the burned-in captions in the same style as the reference video, because the audience reads along while the characters speak.

- Run the frame movement check on the finished video before it goes to any channel, because a video that is only still images must go back for a re-render.

- Send the finished file to the normal distribution step for the channel it belongs to, because this skill ends when the video file is ready.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [Kaggle](https://www.kaggle.com/) for the free GPU notebooks, the quota page and the notebook settings where the accelerator and internet are switched on.

- [Blender](https://www.blender.org/download/) for the official Linux build that the notebook downloads and unpacks.

- [Applio](https://github.com/IAHispano/Applio) for the voice conversion tool, its install script and its documentation.

- [Applio Docs](https://docs.applio.org/) for the install guide, the training guide and the command line reference.

## Alternatives for better results

- Render on Google Colab when Kaggle has no GPU quota left, because Colab also gives a free GPU, even though its limits are not published and its sessions stop soon after you stop interacting.

- Rent an RTX 4090 pod by the hour when a deadline is close, because it renders the same frame much faster than a T4 and the cost is only for the hours used.

- Record the voice actor directly and convert with Applio when a plain text to speech voice sounds too flat, because a real performance carries the emotion and Applio only changes the voice colour.
