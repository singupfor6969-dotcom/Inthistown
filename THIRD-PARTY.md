# What this is built on

| Thing | Used for | Licence |
|---|---|---|
| [Blender / bpy](https://www.blender.org) | all 3D | GPL-3.0-or-later. Films you render are yours. Scripts that import bpy and are published should be under a GPL-compatible licence |
| [Qwen3-TTS](https://github.com/QwenLM/Qwen3-TTS) | voices (designed, then cloned from our own clip) | Apache-2.0 |
| [Kokoro-82M](https://github.com/hexgrad/kokoro), [kokoro-onnx](https://github.com/thewh1teagle/kokoro-onnx) | small fallback voices | Apache-2.0, MIT |
| [faster-whisper](https://github.com/SYSTRAN/faster-whisper) | checks every take, times every word | MIT |
| numpy, scipy, OpenCV, Pillow, librosa | sound and finishing | BSD, Apache-2.0, HPND, ISC |
| ffmpeg | mp4 | LGPL/GPL |
| [Alegreya](https://github.com/huertatipografica/Alegreya) | captions | SIL OFL 1.1 (`engine/fonts/OFL.txt`) |

Models are downloaded by the voice step and are not in this repo. All characters, sets and sound effects are made by the code here. `assets/background.mp3` was supplied by the repo owner; its author and licence are not recorded here.
The five reference videos are not included; `prompts/` only describes them in words.
