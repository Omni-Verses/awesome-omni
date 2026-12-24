<div align="center">

# Awesome Omni

**Models, agents, datasets and benchmarks for omni-modal intelligence, organized by modality**

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
[![PRs welcome](https://img.shields.io/badge/PRs-welcome-8A2D3B)](CONTRIBUTING.md)
![Last commit](https://img.shields.io/github/last-commit/Omni-Verses/awesome-omni?color=B04448)
[![Omni-Verses](https://img.shields.io/badge/series-Omni--Verses-8A2D3B)](https://omni-verses.github.io/)

[Find a model by modality](docs/modalities.md) · [Models](#models) · [Benchmarks](#benchmarks) · [Datasets](#datasets) · [Add a work](CONTRIBUTING.md)

</div>

<p align="center"><img src="assets/overview.png" width="100%" alt="Timeline of the field: when models first covered each modality, how systems integrate modalities, where they are used, and which modalities are still open"></p>

"Omni" means all, but most omni models read text, images, video and audio. Touch, brain signals, radar, molecules and many other kinds of data are outside this set. This list starts from the modalities: it collects models and systems that handle **at least three** of them, and records for each one what it reads, what it produces and how the modalities are integrated.

<!-- BEGIN overview -->

**398** models and systems · **143** modalities, **84** of them covered · **32** benchmarks · **18** datasets · **267** works with code

<!-- END overview -->

This is the companion list of the survey *What Makes a Model Omni? A Modality-Centric Survey of Omni-Modal Intelligence* (preprint in preparation).

## Contents

- [How to read the tables](#how-to-read-the-tables)
- [The modality map](#the-modality-map)
- [The Omni-Verses series](#the-omni-verses-series)
- [Models](#models)
  - [Text, vision and audio](#text-vision-and-audio) (<!-- BEGIN count:common -->103<!-- END count:common -->): [understanding](#understanding) · [speech and sound output](#speech-and-sound-output) · [image and video output](#image-and-video-output)
  - [Extended modalities](#extended-modalities) (<!-- BEGIN count:extended -->73<!-- END count:extended -->): [alignment](#alignment-in-an-embedding-space) · [connector](#connector-to-a-language-model) · [joint training](#joint-training) · [other designs](#other-designs)
  - [Domain-specific models](#domain-specific-models) (<!-- BEGIN count:domain -->149<!-- END count:domain -->): [medicine](#medicine-and-healthcare) · [Earth observation](#earth-observation) · [robots and driving](#robots-and-driving) · [science](#molecules-proteins-and-science) · [body and ambient sensing](#body-and-ambient-sensing)
  - [Agentic systems](#agentic-systems) (<!-- BEGIN count:agentic -->73<!-- END count:agentic -->): [model coordination](#model-coordination) · [tool calling](#tool-calling) · [code execution](#code-execution) · [trained tool use](#trained-tool-use)
- [Benchmarks](#benchmarks)
- [Datasets](#datasets)
- [Surveys and related lists](#surveys-and-related-lists)
- [Toolkits](#toolkits)
- [Contributing](#contributing)
- [Citation](#citation)
- [License](#license)

## How to read the tables

- **Input → output** lists the modalities for which the paper reports results. "Shown only" marks those that it demonstrates or states without a measurement.
- **Integration** is the main way in which the modalities reach the model that gives the answer. The four ways are alternatives, not levels, and one system can combine them.

| Integration | What happens | Examples |
|:--|:--|:--|
| **Tools** | A tool, a program or another model processes the signal; the answering model reads only the result. | HuggingGPT, ViperGPT |
| **Alignment** | An encoder maps the signal into a space where it can be compared with other modalities. | ImageBind, LanguageBind |
| **Connector** | A trained connector feeds the features of an encoder into a pretrained language model. | NExT-GPT, AnyMAL |
| **Joint** | The modality is learned inside the network, usually together with the others. | Unified-IO 2, Qwen2.5-Omni |

- ⚡ marks systems described as responding in real time.
- **Date** is the month of the first public version. **Venue** is empty for preprints and where we found no publication record.
- **Code** is linked only if we could match the repository to the paper. An empty cell means that we found none.

<p align="center"><img src="assets/integration.png" width="92%" alt="Four panels: a shared embedding space, an adapter, a universal backbone and modality experts, with frozen and trained parts marked"></p>
<p align="center"><sub>Adding a new modality, here body motion, to a model that handles images: (a) alignment, (b) a connector, (c) and (d) two forms of joint training.</sub></p>

## The modality map

The map has three classes. **Perceptual** modalities (P) are what people sense or express, **instrumental** ones (I) are measured by devices, and **symbolic** ones (S) are written under a formal convention. "Covered" counts the modalities that at least one listed model reports results for. Follow a subclass to see its modalities and the models for each.

<!-- BEGIN map -->

|  | Subclass | Samples | Covered | Models |
|:--|:--|:--|:--|:--|
| **P1** | [Language, vision and audio](docs/modalities.md#p1) | <img src="assets/samples/image.png" width="68" alt="Image" title="Image"> <img src="assets/samples/video.png" width="68" alt="Video" title="Video"> <img src="assets/samples/speech.png" width="68" alt="Speech" title="Speech"> <img src="assets/samples/music.png" width="68" alt="Music audio" title="Music audio"> | 8 of 9 | 358 |
| **P2** | [Touch, smell and taste](docs/modalities.md#p2) | <img src="assets/samples/tactile_image.png" width="68" alt="Vision-based tactile image" title="Vision-based tactile image"> <img src="assets/samples/vibrotactile.png" width="68" alt="Vibrotactile and pressure touch" title="Vibrotactile and pressure touch"> <img src="assets/samples/enose.png" width="68" alt="Electronic nose" title="Electronic nose"> <img src="assets/samples/odor_molecule.png" width="68" alt="Molecule-to-odor" title="Molecule-to-odor"> | 2 of 5 | 32 |
| **P3** | [Body and expression](docs/modalities.md#p3) | <img src="assets/samples/pose_motion.png" width="68" alt="Human pose and motion" title="Human pose and motion"> <img src="assets/samples/face_gesture.png" width="68" alt="Face and gesture animation" title="Face and gesture animation"> <img src="assets/samples/sign_language.png" width="68" alt="Sign language" title="Sign language"> <img src="assets/samples/gaze.png" width="68" alt="Eye tracking and gaze" title="Eye tracking and gaze"> | 3 of 5 | 14 |
| **I1** | [Imaging beyond RGB](docs/modalities.md#i1) | <img src="assets/samples/depth.png" width="68" alt="Depth map" title="Depth map"> <img src="assets/samples/thermal.png" width="68" alt="Thermal infrared" title="Thermal infrared"> <img src="assets/samples/hyperspectral.png" width="68" alt="Hyperspectral" title="Hyperspectral"> <img src="assets/samples/event.png" width="68" alt="Event camera" title="Event camera"> | 9 of 10 | 68 |
| **I2** | [3D and spatial data](docs/modalities.md#i2) | <img src="assets/samples/point_cloud.png" width="68" alt="Point cloud" title="Point cloud"> <img src="assets/samples/lidar.png" width="68" alt="LiDAR" title="LiDAR"> <img src="assets/samples/dem.png" width="68" alt="Digital elevation model" title="Digital elevation model"> <img src="assets/samples/scene3d.png" width="68" alt="3D scene" title="3D scene"> | 4 of 5 | 51 |
| **I3** | [Medical imaging](docs/modalities.md#i3) | <img src="assets/samples/xray.png" width="68" alt="X-ray" title="X-ray"> <img src="assets/samples/mri.png" width="68" alt="MRI" title="MRI"> <img src="assets/samples/ultrasound.png" width="68" alt="Ultrasound" title="Ultrasound"> <img src="assets/samples/pathology.png" width="68" alt="Whole-slide pathology" title="Whole-slide pathology"> | 9 of 9 | 45 |
| **I4** | [Physiological and neural signals](docs/modalities.md#i4) | <img src="assets/samples/ecg.png" width="68" alt="ECG" title="ECG"> <img src="assets/samples/eeg.png" width="68" alt="EEG" title="EEG"> <img src="assets/samples/fmri.png" width="68" alt="fMRI" title="fMRI"> <img src="assets/samples/ppg_wearable.png" width="68" alt="PPG and wearable signals" title="PPG and wearable signals"> | 10 of 12 | 33 |
| **I5** | [Radar, radio and acoustic sensing](docs/modalities.md#i5) | <img src="assets/samples/mmwave.png" width="68" alt="mmWave radar" title="mmWave radar"> <img src="assets/samples/wifi_csi.png" width="68" alt="WiFi CSI" title="WiFi CSI"> <img src="assets/samples/sonar.png" width="68" alt="Sonar" title="Sonar"> <img src="assets/samples/weather_radar.png" width="68" alt="Weather radar" title="Weather radar"> | 4 of 13 | 8 |
| **I6** | [Motion, force and machine state](docs/modalities.md#i6) | <img src="assets/samples/imu.png" width="68" alt="IMU" title="IMU"> <img src="assets/samples/force_torque.png" width="68" alt="Force and torque" title="Force and torque"> <img src="assets/samples/robot_state_action.png" width="68" alt="Robot state and action" title="Robot state and action"> <img src="assets/samples/battery.png" width="68" alt="Battery cycling" title="Battery cycling"> | 4 of 15 | 66 |
| **I7** | [Scientific observation](docs/modalities.md#i7) | <img src="assets/samples/astro_spectrum.png" width="68" alt="Astronomical spectrum" title="Astronomical spectrum"> <img src="assets/samples/seismogram.png" width="68" alt="Seismogram" title="Seismogram"> <img src="assets/samples/climate_grid.png" width="68" alt="Gridded climate and ocean" title="Gridded climate and ocean"> <img src="assets/samples/mass_spec.png" width="68" alt="Mass spectrometry" title="Mass spectrometry"> | 10 of 18 | 12 |
| **S1** | [Graphics and design programs](docs/modalities.md#s1) | <img src="assets/samples/cad.png" width="68" alt="CAD and BIM" title="CAD and BIM"> <img src="assets/samples/svg.png" width="68" alt="SVG" title="SVG"> <img src="assets/samples/gui_web.png" width="68" alt="Web page and GUI" title="Web page and GUI"> <img src="assets/samples/symbolic_music.png" width="68" alt="Score and MIDI" title="Score and MIDI"> | 5 of 12 | 10 |
| **S2** | [Documents, tables and code](docs/modalities.md#s2) | <img src="assets/samples/table.png" width="68" alt="Table" title="Table"> <img src="assets/samples/code.png" width="68" alt="Code and configuration" title="Code and configuration"> <img src="assets/samples/graph.png" width="68" alt="Graph" title="Graph"> <img src="assets/samples/ehr.png" width="68" alt="Electronic health record" title="Electronic health record"> | 8 of 12 | 46 |
| **S3** | [Scientific notation](docs/modalities.md#s3) | <img src="assets/samples/molecule.png" width="68" alt="Molecule" title="Molecule"> <img src="assets/samples/protein.png" width="68" alt="Protein" title="Protein"> <img src="assets/samples/genome.png" width="68" alt="DNA and RNA sequence" title="DNA and RNA sequence"> <img src="assets/samples/crystal.png" width="68" alt="Crystal structure" title="Crystal structure"> | 6 of 6 | 32 |
| **S4** | [Machine and system records](docs/modalities.md#s4) | <img src="assets/samples/logs.png" width="68" alt="System logs" title="System logs"> <img src="assets/samples/can_bus.png" width="68" alt="CAN bus" title="CAN bus"> <img src="assets/samples/gui_action.png" width="68" alt="GUI action trace" title="GUI action trace"> <img src="assets/samples/ais.png" width="68" alt="AIS messages" title="AIS messages"> | 2 of 12 | 12 |

<!-- END map -->

## The Omni-Verses series

| Work | What it does | Links |
|:--|:--|:--|
| **Omni-Agent** | An agent harness that lets any OpenAI-compatible language model perceive and reason over arbitrary modalities. | [Paper](https://arxiv.org/abs/2612.35524) · [Code](https://github.com/Omni-Verses/Omni-Agent) · [Page](https://omni-verses.github.io/Omni-Agent) |
| **Omni-IO Skills** | A set of skills and an MCP runtime with which coding agents understand and create images, video, audio, documents, 3D assets and code. | [Paper](https://arxiv.org/abs/2609.31847) · [Code](https://github.com/Omni-Verses/Omni-IO-Skill) |
| **Awesome Omni** | This list. | |

## Models

Each table is sorted by date, newest first.

### Text, vision and audio

General models for text, images, video, speech and sound, grouped by what they can produce.

#### Understanding

They answer in text, or return labels and embeddings.

<!-- BEGIN models:common:understand -->

| Date | Model | Input → output | Integration | Venue | Links |
|:--|:--|:--|:--|:--|:--|
| 2026&#8209;12 | **TileStream** ⚡<br>[TileStream: A Codec-Guided Omni Model for Offline and Streaming Video Understanding](https://arxiv.org/abs/2612.24502) | text, video, sound → text<br><sub>shown only, in: speech</sub> | Connector |  | [Code](https://github.com/kcz358/TileStream) · [Page](https://kcz358.github.io/TileStream/) |
| 2026&#8209;09 | **OmniFysics-Captioner**<br>[OmniFysics-Captioner Technical Report: Grounding Omni-Modal Understanding in the Physical World for Better Captioning](https://arxiv.org/abs/2609.31714) | text, video, sound → text | Connector |  | [Code](https://github.com/Fysics-AI/OmniFysics-Captioner) |
| 2026&#8209;05 | **Valley3**<br>[Valley3: Scaling Omni Foundation Models for E-commerce](https://arxiv.org/abs/2605.01278) | text, image, video, speech, sound, music → text | Joint | COLM | [Code](https://github.com/bytedance/Valley) |
| 2026&#8209;05 | **OmniBoost**<br>[Boosting Omni-Modal Language Models: Staged Post-Training with Visually Debiased Evaluation](https://arxiv.org/abs/2605.12034) | text, image, video, sound → text<br><sub>shown only, in: speech</sub> | Connector |  |  |
| 2025&#8209;12 | **ChronusOmni**<br>[ChronusOmni: Improving Time Awareness of Omni Large Language Models](https://arxiv.org/abs/2512.09841) | text, video, speech, sound → text | Connector |  | [Code](https://github.com/YJCX330/Chronus) |
| 2025&#8209;10 | **video-SALMONN S** ⚡<br>[video-SALMONN S: Memory-Enhanced Streaming Audio-Visual LLM](https://arxiv.org/abs/2510.11129) | text, video, sound → text | Connector |  | [Code](https://github.com/bytedance/SALMONN) |
| 2025&#8209;10 | **Omni-Captioner**<br>[Omni-Captioner: Data Pipeline, Models, and Benchmark for Omni Detailed Perception](https://arxiv.org/abs/2510.12720) | text, video, speech, sound, music → text | Connector | ICLR 2026 | [Code](https://github.com/ddlBoJack/Omni-Captioner) |
| 2025&#8209;06 | **video-SALMONN 2**<br>[video-SALMONN 2: Caption-Enhanced Audio-Visual Large Language Models](https://arxiv.org/abs/2506.15220) | text, video, speech, sound → text | Connector |  | [Code](https://github.com/bytedance/video-SALMONN-2) |
| 2025&#8209;06 | **HumanOmniV2**<br>[HumanOmniV2: From Understanding to Omni-Modal Reasoning with Context](https://arxiv.org/abs/2506.21277) | text, video, sound → text | Connector |  | [Code](https://github.com/HumanMLLM/HumanOmniV2) |
| 2025&#8209;04 | **Dolphin**<br>[Aligned Better, Listen Better for Audio-Visual Large Language Models](https://arxiv.org/abs/2504.02061) | text, video, sound, speech, music → text<br><sub>shown only, in: image</sub> | Connector | ICLR 2025 |  |
| 2025&#8209;03 | **R1-Omni**<br>[R1-Omni: Explainable Omni-Multimodal Emotion Recognition with Reinforcement Learning](https://arxiv.org/abs/2503.05379) | text, video, sound → text | Connector |  | [Code](https://github.com/HumanMLLM/R1-Omni) |
| 2025&#8209;03 | **Phi-4-multimodal**<br>[Phi-4-Mini Technical Report: Compact yet Powerful Multimodal Language Models via Mixture-of-LoRAs](https://arxiv.org/abs/2503.01743) | text, image, video, speech, sound, music → text | Connector |  | [Code](https://github.com/microsoft/PhiCookBook) · [Page](https://huggingface.co/microsoft/Phi-4-multimodal-instruct) |
| 2025&#8209;03 | **M4** ⚡<br>[OmniMMI: A Comprehensive Multi-modal Interaction Benchmark in Streaming Video Contexts](https://arxiv.org/abs/2503.22952) | text, video, speech → text | Connector | CVPR 2025 | [Code](https://github.com/OmniMMI/M4) · [Page](https://omnimmi.github.io/) |
| 2025&#8209;02 | **video-SALMONN-o1**<br>[video-SALMONN-o1: Reasoning-enhanced Audio-visual Large Language Model](https://arxiv.org/abs/2502.11775) | text, video, sound → text<br><sub>shown only, in: speech</sub> | Connector | ICML | [Code](https://github.com/BriansIDP/video-SALMONN-o1) |
| 2025&#8209;02 | **Megrez-3B-Omni**<br>[Megrez-Omni Technical Report](https://arxiv.org/abs/2502.15803) | text, image, speech → text<br><sub>shown only, in: sound</sub> | Connector |  | [Code](https://github.com/infinigence/Infini-Megrez-Omni) |
| 2025&#8209;01 | **Omni-Emotion**<br>[Omni-Emotion: Extending Video MLLM with Detailed Face and Audio Modeling for Multimodal Emotion Analysis](https://arxiv.org/abs/2501.09502) | text, video, speech → text<br><sub>shown only, in: sound</sub> | Connector |  | [Code](https://github.com/HumanMLLM/Omni-Emotion) |
| 2025&#8209;01 | **HumanOmni**<br>[HumanOmni: A Large Vision-Speech Language Model for Human-Centric Video Understanding](https://arxiv.org/abs/2501.15111) | text, video, speech → text<br><sub>shown only, in: sound</sub> | Connector |  | [Code](https://github.com/HumanMLLM/HumanOmni) |
| 2024&#8209;10 | **OMCAT**<br>[OMCAT: Omni Context Aware Transformer](https://arxiv.org/abs/2410.12109) | text, video, sound → text | Connector |  | [Page](https://om-cat.github.io) |
| 2024&#8209;10 | **Baichuan-Omni** ⚡<br>[Baichuan-Omni Technical Report](https://arxiv.org/abs/2410.08565) | text, image, video, speech, sound → text | Joint |  | [Code](https://github.com/westlake-baichuan-mllm/bc-omni) |
| 2024&#8209;09 | **M3-JEPA**<br>[M3-JEPA: Multimodal Alignment via Multi-gate MoE based on the Joint-Embedding Predictive Architecture](https://arxiv.org/abs/2409.05929) | text, image, sound → labels or embeddings | Alignment | ICML 2025 | [Code](https://github.com/HongyangLL/M3-JEPA) |
| 2024&#8209;07 | **Meerkat**<br>[Meerkat: Audio-Visual Large Language Model for Grounding in Space and Time](https://arxiv.org/abs/2407.01851) | text, image, sound → text | Connector | ECCV 2024 | [Code](https://github.com/schowdhury671/meerkat) |
| 2024&#8209;06 | **VideoLLaMA 2**<br>[VideoLLaMA 2: Advancing Spatial-Temporal Modeling and Audio Understanding in Video-LLMs](https://arxiv.org/abs/2406.07476) | text, video, sound → text<br><sub>shown only, in: image</sub> | Connector |  | [Code](https://github.com/DAMO-NLP-SG/VideoLLaMA2) |
| 2024&#8209;06 | **video-SALMONN**<br>[video-SALMONN: Speech-Enhanced Audio-Visual Large Language Models](https://arxiv.org/abs/2406.15704) | text, image, video, speech, sound → text | Connector | ICML 2024 | [Code](https://github.com/bytedance/SALMONN) |
| 2024&#8209;06 | **Emotion-LLaMA**<br>[Emotion-LLaMA: Multimodal Emotion Recognition and Reasoning with Instruction Tuning](https://arxiv.org/abs/2406.11161) | text, video, sound → text | Connector | NeurIPS 2024 | [Code](https://github.com/ZebangCheng/Emotion-LLaMA) · [Page](https://zebangcheng.github.io/Emotion-LLaMA/) |
| 2024&#8209;05 | **Uni-MoE**<br>[Uni-MoE: Scaling Unified Multimodal LLMs with Mixture of Experts](https://arxiv.org/abs/2405.11273) | text, image, video, speech, sound → text | Connector | TPAMI 2025 | [Code](https://github.com/HITsz-TMG/Uni-MoE) · [Page](https://uni-moe.github.io/) |
| 2024&#8209;05 | **FreeBind**<br>[FreeBind: Free Lunch in Unified Multimodal Space via Knowledge Fusion](https://arxiv.org/abs/2405.04883) | text, image, sound → labels or embeddings | Alignment | ICML 2024 | [Code](https://github.com/zehanwang01/FreeBind) |
| 2024&#8209;03 | **InternVideo2**<br>[InternVideo2: Scaling Foundation Models for Multimodal Video Understanding](https://arxiv.org/abs/2403.15377) | text, image, video, sound → text<br><sub>shown only, in: speech</sub> | Alignment | ECCV 2024 | [Code](https://github.com/OpenGVLab/InternVideo) |
| 2024&#8209;03 | **Gemini 1.5**<br>[Gemini 1.5: Unlocking multimodal understanding across millions of tokens of context](https://arxiv.org/abs/2403.05530) | text, image, video, speech, document, code → text, code<br><sub>shown only, in: sound</sub> | Not disclosed |  |  |
| 2024&#8209;03 | **CAT**<br>[CAT: Enhancing Multimodal Large Language Model to Answer Questions in Dynamic Audio-Visual Scenarios](https://arxiv.org/abs/2403.04640) | text, video, sound → text | Connector | ECCV 2024 | [Code](https://github.com/rikeilong/Bay-CAT) |
| 2024&#8209;03 | **AVicuna**<br>[Empowering LLMs with Pseudo-Untrimmed Videos for Audio-Visual Temporal Understanding](https://arxiv.org/abs/2403.16276) | text, video, sound → text | Connector | AAAI 2025 |  |
| 2024&#8209;01 | **GroundingGPT**<br>[GroundingGPT:Language Enhanced Multi-modal Grounding Model](https://arxiv.org/abs/2401.06071) | text, image, video → text<br><sub>shown only, in: sound</sub> | Connector | ACL 2024 | [Code](https://github.com/lzw-lzw/GroundingGPT) |
| 2023&#8209;12 | **Audio-Visual LLM**<br>[Audio-Visual LLM for Video Understanding](https://arxiv.org/abs/2312.06720) | text, video, sound → text<br><sub>shown only, in: image</sub> | Connector | ICCV Workshop 2025 |  |
| 2023&#8209;10 | **FAVOR**<br>[Fine-grained Audio-Visual Joint Representations for Multimodal Large Language Models](https://arxiv.org/abs/2310.05863) | text, image, video, speech, sound → text | Connector |  | [Code](https://github.com/BriansIDP/AudioVisualLLM) |
| 2023&#8209;07 | **BuboGPT**<br>[BuboGPT: Enabling Visual Grounding in Multi-Modal LLMs](https://arxiv.org/abs/2307.08581) | <sub>shown only, in: text, image, sound; out: text</sub> | Connector |  | [Code](https://github.com/magic-research/bubogpt) · [Page](https://bubo-gpt.github.io) |
| 2023&#8209;06 | **Video-LLaMA**<br>[Video-LLaMA: An Instruction-tuned Audio-Visual Language Model for Video Understanding](https://arxiv.org/abs/2306.02858) | <sub>shown only, in: text, image, video, sound; out: text</sub> | Connector | EMNLP 2023 | [Code](https://github.com/DAMO-NLP-SG/Video-LLaMA) |
| 2023&#8209;06 | **Macaw-LLM**<br>[Macaw-LLM: Multi-Modal Language Modeling with Image, Audio, Video, and Text Integration](https://arxiv.org/abs/2306.09093) | <sub>shown only, in: text, image, video, sound; out: text</sub> | Connector |  | [Code](https://github.com/lyuchenyang/Macaw-LLM) |
| 2023&#8209;05 | **X-LLM**<br>[X-LLM: Bootstrapping Advanced Large Language Models by Treating Multi-Modalities as Foreign Languages](https://arxiv.org/abs/2305.04160) | text, image, speech → text<br><sub>shown only, in: video</sub> | Connector |  | [Code](https://github.com/phellonchen/x-llm) · [Page](https://x-llm.github.io) |
| 2023&#8209;05 | **VAST**<br>[VAST: A Vision-Audio-Subtitle-Text Omni-Modality Foundation Model and Dataset](https://arxiv.org/abs/2305.18500) | text, image, video, sound → text | Joint | NeurIPS 2023 | [Code](https://github.com/CASIA-IVA-Lab/VAST) |
| 2023&#8209;05 | **ONE-PEACE**<br>[ONE-PEACE: Exploring One General Representation Model Toward Unlimited Modalities](https://arxiv.org/abs/2305.11172) | text, image, video, sound → labels or embeddings | Joint |  | [Code](https://github.com/OFA-Sys/ONE-PEACE) |
| 2023&#8209;05 | **i-Code V2**<br>[i-Code V2: An Autoregressive Generation Framework over Vision, Language, and Speech Data](https://arxiv.org/abs/2305.12311) | text, image, video, speech → text | Joint | NAACL |  |
| 2023&#8209;05 | **ChatBridge**<br>[ChatBridge: Bridging Modalities with Large Language Model as a Language Catalyst](https://arxiv.org/abs/2305.16103) | text, image, video, sound → text | Connector |  | [Code](https://github.com/CASIA-IVA-Lab/ChatBridge) |
| 2023&#8209;04 | **VALOR**<br>[VALOR: Vision-Audio-Language Omni-Perception Pretraining Model and Dataset](https://arxiv.org/abs/2304.08345) | text, image, video, sound → text | Joint | TPAMI 2025 | [Page](https://casia-iva-group.github.io/projects/VALOR) |
| 2022&#8209;05 | **i-Code**<br>[i-Code: An Integrative and Composable Multimodal Learning Framework](https://arxiv.org/abs/2205.01818) | text, video, speech → labels or embeddings | Joint | AAAI 2023 | [Code](https://github.com/microsoft/i-Code) |
| 2022&#8209;02 | **data2vec**<br>[data2vec: A General Framework for Self-supervised Learning in Speech, Vision and Language](https://arxiv.org/abs/2202.03555) | text, image, speech, sound → labels or embeddings | Other | ICML 2022 | [Code](https://github.com/facebookresearch/fairseq/tree/main/examples/data2vec) |
| 2021&#8209;06 | **AudioCLIP**<br>[AudioCLIP: Extending CLIP to Image, Text and Audio](https://arxiv.org/abs/2106.13043) | text, image, sound → labels or embeddings | Alignment | ICASSP 2022 | [Code](https://github.com/AndreyGuzhov/AudioCLIP) |
| 2021&#8209;04 | **VATT**<br>[VATT: Transformers for Multimodal Self-Supervised Learning from Raw Video, Audio and Text](https://arxiv.org/abs/2104.11178) | text, image, video, sound → labels or embeddings | Alignment | NeurIPS 2021 | [Code](https://github.com/google-research/google-research/tree/master/vatt) |

<!-- END models:common:understand -->

#### Speech and sound output

They also speak or generate sound.

<!-- BEGIN models:common:speak -->

| Date | Model | Input → output | Integration | Venue | Links |
|:--|:--|:--|:--|:--|:--|
| 2026&#8209;12 | **Sage-Interaction** ⚡<br>[Sage-Interaction, an Omni Interaction Model with Agentic Task Delegation](https://arxiv.org/abs/2612.02084) | text, video, speech, sound → text, speech | Connector |  | [Code](https://github.com/InternLM/Sage-Interaction) · [Page](https://internlm.github.io/Sage-Interaction/) |
| 2026&#8209;11 | **XBot-Omni** ⚡<br>[XBot-Omni: An Omni-Modal Model for Embodied Understanding and Interaction](https://arxiv.org/abs/2611.17160) | text, image, video, speech, sound → text, body motion<br><sub>shown only, out: speech, face and gesture</sub> | Connector |  |  |
| 2026&#8209;06 | **DuplexOmni** ⚡<br>[DuplexOmni: Real-Time Listening, Seeing, Thinking, and Speaking for Full-Duplex Interaction](https://arxiv.org/abs/2606.09186) | text, video, speech → text, speech<br><sub>shown only, in: sound</sub> | Connector |  |  |
| 2026&#8209;05 | **MiniMind-O** ⚡<br>[MiniMind-O Technical Report: An Open Small-Scale Speech-Native Omni Model](https://arxiv.org/abs/2605.03937) | text, image → text, speech<br><sub>shown only, in: speech</sub> | Connector |  | [Code](https://github.com/jingyaogong/minimind-o) |
| 2026&#8209;04 | **Qwen3.5-Omni** ⚡<br>[Qwen3.5-Omni Technical Report](https://arxiv.org/abs/2604.15804) | text, image, video, speech, sound, music → text, speech | Joint |  |  |
| 2026&#8209;04 | **MiniCPM-o 4.5** ⚡<br>[MiniCPM-o 4.5: Towards Real-Time Full-Duplex Omni-Modal Interaction](https://arxiv.org/abs/2604.27393) | text, image, video, speech, sound → text, speech | Joint |  | [Code](https://github.com/OpenBMB/MiniCPM-o) · [Page](https://huggingface.co/openbmb/MiniCPM-o-4_5) |
| 2026&#8209;02 | **EmoOmni**<br>[EmoOmni: Bridging Emotional Understanding and Expression in Omni-Modal LLMs](https://arxiv.org/abs/2602.21900) | text, video, speech → text, speech | Connector |  |  |
| 2025&#8209;10 | **OmniVinci**<br>[OmniVinci: Enhancing Architecture and Data for Omni-Modal Understanding LLM](https://arxiv.org/abs/2510.15870) | text, image, video, speech, sound, music → text<br><sub>shown only, out: speech</sub> | Connector | ICLR 2026 | [Code](https://github.com/NVlabs/OmniVinci) · [Page](https://nvlabs.github.io/OmniVinci/) |
| 2025&#8209;10 | **LongCat-Flash-Omni** ⚡<br>[LongCat-Flash-Omni Technical Report](https://arxiv.org/abs/2511.00279) | text, image, video, speech, sound → text, speech<br><sub>shown only, in: music</sub> | Joint |  | [Code](https://github.com/meituan-longcat/LongCat-Flash-Omni) · [Page](https://longcat.ai) |
| 2025&#8209;10 | **InteractiveOmni** ⚡<br>[InteractiveOmni: A Unified Omni-modal Model for Audio-Visual Multi-turn Dialogue](https://arxiv.org/abs/2510.13747) | text, image, video, speech, sound, music → text, speech | Joint |  | [Code](https://github.com/OpenSenseNova/InteractiveOmni) |
| 2025&#8209;09 | **Qwen3-Omni** ⚡<br>[Qwen3-Omni Technical Report](https://arxiv.org/abs/2509.17765) | text, image, video, speech, sound, music → text, speech | Joint |  | [Code](https://github.com/QwenLM/Qwen3-Omni) |
| 2025&#8209;09 | **MGM-Omni** ⚡<br>[MGM-Omni: Scaling Omni LLMs to Personalized Long-Horizon Speech](https://arxiv.org/abs/2509.25131) | text, image, speech, sound, music → text, speech<br><sub>shown only, in: video</sub> | Connector |  | [Code](https://github.com/JIA-Lab-research/MGM-Omni) · [Page](https://huggingface.co/spaces/wcy1122/MGM-Omni) |
| 2025&#8209;06 | **Stream-Omni** ⚡<br>[Stream-Omni: Simultaneous Multimodal Interactions with Large Language-Vision-Speech Model](https://arxiv.org/abs/2506.13642) | text, image, speech → text, speech | Connector |  | [Code](https://github.com/ictnlp/Stream-Omni) |
| 2025&#8209;06 | **RoboEgo** ⚡<br>[RoboEgo System Card: An Omnimodal Model with Native Full Duplexity](https://arxiv.org/abs/2506.01934) | text, image, speech → text, speech, action<br><sub>shown only, in: video</sub> | Connector |  |  |
| 2025&#8209;04 | **Capybara-OMNI**<br>[Capybara-OMNI: An Efficient Paradigm for Building Omni-Modal Language Models](https://arxiv.org/abs/2504.12315) | text, image, video, speech → text<br><sub>shown only, in: sound; out: speech</sub> | Connector |  | [Code](https://github.com/stoney0062/CAPYBARA-OMNI) |
| 2025&#8209;03 | **ViSpeak** ⚡<br>[ViSpeak: Visual Instruction Feedback in Streaming Videos](https://arxiv.org/abs/2503.12769) | text, video, speech, sound, image → text<br><sub>shown only, out: speech</sub> | Connector | ICCV 2025 | [Code](https://github.com/HumanMLLM/ViSpeak) |
| 2025&#8209;03 | **Qwen2.5-Omni** ⚡<br>[Qwen2.5-Omni Technical Report](https://arxiv.org/abs/2503.20215) | text, image, video, speech, sound, music → text, speech | Joint |  | [Code](https://github.com/QwenLM/Qwen2.5-Omni) · [Page](https://qwenlm.github.io/blog/qwen2.5-omni/) |
| 2025&#8209;03 | **MoshiVis** ⚡<br>[Vision-Speech Models: Teaching Speech Models to Converse about Images](https://arxiv.org/abs/2503.15633) | text, image, speech → text, speech | Connector |  | [Code](https://github.com/kyutai-labs/moshivis) · [Page](https://kyutai.org/moshivis) |
| 2025&#8209;02 | **Ola**<br>[Ola: Pushing the Frontiers of Omni-Modal Language Model](https://arxiv.org/abs/2502.04328) | text, image, video, speech, sound, music → text<br><sub>shown only, out: speech</sub> | Connector |  | [Code](https://github.com/Ola-Omni/Ola) · [Page](https://ola-omni.github.io) |
| 2025&#8209;02 | **NEXUS-O**<br>[Nexus: An Omni-Perceptive And -Interactive Model for Language, Audio, And Vision](https://arxiv.org/abs/2503.01879) | text, image, video, speech → text, speech<br><sub>shown only, in: sound</sub> | Connector | ACM MM | [Code](https://github.com/HiThink-Research/NEXUS-O) |
| 2025&#8209;01 | **VITA-1.5** ⚡<br>[VITA-1.5: Towards GPT-4o Level Real-Time Vision and Speech Interaction](https://arxiv.org/abs/2501.01957) | text, image, video, speech → text<br><sub>shown only, out: speech</sub> | Connector | NeurIPS 2025 | [Code](https://github.com/MiG-NJU/VITA) |
| 2025&#8209;01 | **OpenOmni** ⚡<br>[OpenOmni: Advancing Open-Source Omnimodal Large Language Models with Progressive Multimodal Alignment and Real-Time Self-Aware Emotional Speech Synthesis](https://arxiv.org/abs/2501.04561) | text, image, speech, sound → text, speech<br><sub>shown only, in: video</sub> | Connector |  | [Code](https://github.com/RainBowLuoCS/OpenOmni) |
| 2025&#8209;01 | **Baichuan-Omni-1.5** ⚡<br>[Baichuan-Omni-1.5 Technical Report](https://arxiv.org/abs/2501.15368) | text, image, video, speech, sound → text, speech | Joint |  | [Code](https://github.com/baichuan-inc/Baichuan-Omni-1.5) |
| 2024&#8209;12 | **Lyra** ⚡<br>[Lyra: An Efficient and Speech-Centric Framework for Omni-Cognition](https://arxiv.org/abs/2412.09501) | text, image, video, speech, sound → text, speech | Connector | ICCV | [Code](https://github.com/JIA-Lab-research/Lyra) |
| 2024&#8209;12 | **InternLM-XComposer2.5-OmniLive** ⚡<br>[InternLM-XComposer2.5-OmniLive: A Comprehensive Multimodal System for Long-term Streaming Video and Audio Interactions](https://arxiv.org/abs/2412.09596) | text, video, speech → text<br><sub>shown only, in: image, sound; out: speech</sub> | Connector |  | [Code](https://github.com/InternLM/InternLM-XComposer) |
| 2024&#8209;10 | **Mini-Omni2** ⚡<br>[Mini-Omni2: Towards Open-source GPT-4o with Vision, Speech and Duplex Capabilities](https://arxiv.org/abs/2410.11190) | speech → text<br><sub>shown only, in: text, image; out: speech</sub> | Connector |  | [Code](https://github.com/gpt-omni/mini-omni2) |
| 2024&#8209;09 | **EMOVA**<br>[EMOVA: Empowering Language Models to See, Hear and Speak with Vivid Emotions](https://arxiv.org/abs/2409.18042) | text, image, speech → text, speech | Connector | CVPR 2025 | [Code](https://github.com/emova-ollm/EMOVA) · [Page](https://emova-ollm.github.io/) |
| 2024&#8209;08 | **VITA** ⚡<br>[VITA: Towards Open-Source Interactive Omni Multimodal LLM](https://arxiv.org/abs/2408.05211) | text, image, video, speech → text<br><sub>shown only, in: sound; out: speech</sub> | Connector |  | [Code](https://github.com/VITA-MLLM/VITA) · [Page](https://vita-home.github.io) |
| 2024&#8209;05 | **C3LLM**<br>[C3LLM: Conditional Multimodal Content Generation Using Large Language Models](https://arxiv.org/abs/2405.16136) | text, video, sound → text, sound | Connector |  |  |

<!-- END models:common:speak -->

#### Image and video output

They also generate images or video, and some of them speech and sound.

<!-- BEGIN models:common:generate -->

| Date | Model | Input → output | Integration | Venue | Links |
|:--|:--|:--|:--|:--|:--|
| 2026&#8209;12 | **SIMB**<br>[SIMB: Self-Improving Cross-Modal Distillation via a Mixture-of-Bridges without Forgetting](https://arxiv.org/abs/2612.02025) | text, image, speech → text, image, speech | Connector |  |  |
| 2026&#8209;10 | **MUNITE**<br>[MUNITE: Unified Multimodal Latent Inference for Any-to-Any Multimodal Generation](https://arxiv.org/abs/2610.09866) | text, image, sound → text, image, sound | Joint |  | [Page](https://munite-proj.github.io) |
| 2026&#8209;10 | **Modaliff**<br>[Modaliff: A Unified Token Diffusion Model for Any-to-Any Generation](https://arxiv.org/abs/2610.25533) | text, image, sound → text, image, sound | Joint | AAAI 2027 | [Page](https://kvmduc.github.io/modaliff-website/) |
| 2026&#8209;09 | **Qwen3.8-Omni** ⚡<br>[Qwen3.8-Omni: Towards Native Omni-Modal Agents](https://arxiv.org/abs/2609.25611) | text, image, video, speech, sound, music, spatial audio → text, speech<br><sub>shown only, in: conversation and meeting records, web or GUI; out: video, music, GUI action</sub> | Joint |  |  |
| 2026&#8209;06 | **MUNI**<br>[MUNI: Multimodal Unified Latent Diffusion for Coherent Any-to-Any Generation](https://arxiv.org/abs/2606.16408) | text, image, sound → text, image, sound | Joint |  | [Page](https://muni-proj.github.io/) |
| 2026&#8209;03 | **Dynin-Omni**<br>[Dynin-Omni: Omnimodal Unified Large Diffusion Language Model](https://arxiv.org/abs/2604.00007) | text, image, video, speech → text, image, speech | Joint |  | [Code](https://github.com/AIDASLab/Dynin-Omni) · [Page](https://dynin.ai/) |
| 2026&#8209;02 | **ERNIE 5.0**<br>[ERNIE 5.0 Technical Report](https://arxiv.org/abs/2602.04705) | text, image, video, speech, sound → text, image, video, speech | Joint |  |  |
| 2026&#8209;01 | **AR-Omni** ⚡<br>[AR-Omni: A Unified Autoregressive Model for Any-to-Any Generation](https://arxiv.org/abs/2601.17761) | text, image, speech → text, image, speech | Joint | AAAI 2027 | [Code](https://github.com/ModalityDance/AR-Omni) · [Page](https://modalitydance.github.io/AR-Omni) |
| 2025&#8209;10 | **NExT-OMNI**<br>[NExT-OMNI: Towards Any-to-Any Omnimodal Foundation Models with Discrete Flow Matching](https://arxiv.org/abs/2510.13721) | text, image, video, speech, sound → text, image, speech, sound, video | Joint | ICLR 2026 |  |
| 2025&#8209;10 | **Ming-Flash-Omni**<br>[Ming-Flash-Omni: A Sparse, Unified Architecture for Multimodal Perception and Generation](https://arxiv.org/abs/2510.24821) | text, image, video, speech → text, speech, image<br><sub>shown only, in: sound; out: sound, music</sub> | Joint |  | [Code](https://github.com/inclusionAI/Ming) |
| 2025&#8209;06 | **Ming-Omni**<br>[Ming-Omni: A Unified Multimodal Model for Perception and Generation](https://arxiv.org/abs/2506.09344) | text, image, video, speech → text, speech, image<br><sub>shown only, in: sound</sub> | Joint |  | [Code](https://github.com/inclusionAI/Ming) · [Page](https://lucaria-academy.github.io/Ming-Omni) |
| 2025&#8209;02 | **M2-omni**<br>[M2-omni: Advancing Omni-MLLM for Comprehensive Modality Support with Competitive Performance](https://arxiv.org/abs/2502.18778) | text, image, video, speech, sound → text, speech<br><sub>shown only, out: image</sub> | Joint |  |  |
| 2024&#8209;12 | **OmniFlow**<br>[OmniFlow: Any-to-Any Generation with Multi-Modal Rectified Flows](https://arxiv.org/abs/2412.01169) | text, image, sound → text, image, sound | Joint | CVPR 2025 | [Code](https://github.com/jacklishufan/OmniFlows) |
| 2024&#8209;11 | **Spider**<br>[Spider: Any-to-Many Multimodal LLM](https://arxiv.org/abs/2411.09439) | text, image, video, sound → text, image, video, sound | Connector |  | [Code](https://github.com/Layjins/Spider) |
| 2024&#8209;11 | **Mixture-of-Transformers**<br>[Mixture-of-Transformers: A Sparse and Scalable Architecture for Multi-Modal Foundation Models](https://arxiv.org/abs/2411.04996) | text, image → text, image<br><sub>shown only, in: speech; out: speech</sub> | Joint | TMLR 2025 | [Code](https://github.com/facebookresearch/Mixture-of-Transformers) |
| 2024&#8209;10 | **GPT-4o** ⚡<br>[GPT-4o System Card](https://arxiv.org/abs/2410.21276) | text, speech → text, speech<br><sub>shown only, in: image, video, sound; out: image, sound</sub> | Not disclosed |  |  |
| 2024&#8209;09 | **MIO**<br>[MIO: A Foundation Model on Multimodal Tokens](https://arxiv.org/abs/2409.17692) | text, image, video, speech → text, image, speech<br><sub>shown only, out: video</sub> | Joint | EMNLP 2025 | [Code](https://github.com/MIO-Team/MIO) |
| 2024&#8209;05 | **X-VILA**<br>[X-VILA: Cross-Modality Alignment for Large Language Model](https://arxiv.org/abs/2405.19335) | text, image, video, sound → text, image, video, sound | Connector |  |  |
| 2024&#8209;02 | **AnyGPT**<br>[AnyGPT: Unified Multimodal LLM with Discrete Sequence Modeling](https://arxiv.org/abs/2402.12226) | text, image, speech, music → text, image, speech, music | Joint | ACL 2024 | [Code](https://github.com/OpenMOSS/AnyGPT) · [Page](https://junzhan2000.github.io/AnyGPT.github.io/) |
| 2024&#8209;01 | **ModaVerse**<br>[ModaVerse: Efficiently Transforming Modalities with LLMs](https://arxiv.org/abs/2401.06395) | text, image, video, sound → text, image, video, sound | Connector | CVPR 2024 | [Code](https://github.com/xinke-wang/modaverse) |
| 2023&#8209;12 | **VideoPoet**<br>[VideoPoet: A Large Language Model for Zero-Shot Video Generation](https://arxiv.org/abs/2312.14125) | text, video → video, sound<br><sub>shown only, in: image, sound</sub> | Joint | ICML 2024 | [Page](http://sites.research.google/videopoet/) |
| 2023&#8209;12 | **Unified-IO 2**<br>[Unified-IO 2: Scaling Autoregressive Multimodal Models with Vision, Language, Audio, and Action](https://arxiv.org/abs/2312.17172) | text, image, video, sound → text, image, sound, action, depth<br><sub>shown only, in: robot state</sub> | Joint | CVPR 2024 | [Code](https://github.com/allenai/unified-io-2) |
| 2023&#8209;12 | **Gemini 1.0**<br>[Gemini: A Family of Highly Capable Multimodal Models](https://arxiv.org/abs/2312.11805) | text, image, video, speech → text<br><sub>shown only, in: sound; out: image</sub> | Not disclosed |  |  |
| 2023&#8209;11 | **TEAL**<br>[TEAL: Tokenize and Embed ALL for Multi-modal Large Language Models](https://arxiv.org/abs/2311.04589) | text, image, speech → text<br><sub>shown only, in: sound; out: sound, image</sub> | Connector |  |  |
| 2023&#8209;11 | **CoDi-2**<br>[CoDi-2: In-Context, Interleaved, and Interactive Any-to-Any Generation](https://arxiv.org/abs/2311.18775) | text, image, sound → image, sound<br><sub>shown only, in: video; out: video, text</sub> | Connector | CVPR 2024 | [Page](https://codi-2.github.io/) |
| 2023&#8209;09 | **NExT-GPT**<br>[NExT-GPT: Any-to-Any Multimodal LLM](https://arxiv.org/abs/2309.05519) | text, image, video, sound → text, image, video, sound | Connector | ICML 2024 | [Code](https://github.com/NExT-GPT/NExT-GPT) · [Page](https://next-gpt.github.io/) |
| 2023&#8209;07 | **UnIVAL**<br>[UnIVAL: Unified Model for Image, Video, Audio and Language Tasks](https://arxiv.org/abs/2307.16184) | text, image, video, sound → text, image | Joint | TMLR 2023 | [Code](https://github.com/mshukor/UnIVAL) · [Page](https://unival-model.github.io/) |
| 2023&#8209;05 | **CoDi**<br>[Any-to-Any Generation via Composable Diffusion](https://arxiv.org/abs/2305.11846) | text, image, video, sound → text, image, video, sound | Connector | NeurIPS | [Code](https://github.com/microsoft/i-Code) · [Page](https://codi-gen.github.io) |

<!-- END models:common:generate -->

### Extended modalities

General models that go beyond text, images, video and audio, for example to depth, touch, motion or brain signals. They are grouped by integration.

#### Alignment in an embedding space

<!-- BEGIN models:extended:alignment -->

| Date | Model | Input → output | Venue | Links |
|:--|:--|:--|:--|:--|
| 2026&#8209;12 | **VMLA**<br>[Motion-Language Alignment Without Paired Motion-Text Supervision](https://arxiv.org/abs/2612.06960) | text, video, body motion → labels or embeddings |  | [Code](https://github.com/irajisamurai/vmla-code) · [Page](https://irajisamurai.github.io/vmla/) |
| 2026&#8209;06 | **TacGen**<br>[TacGen: Touch Is a Necessary Dimension of Physical-World Representation: Addressing Tactile Data Scarcity with Scalable Vision-to-Touch Alignment and Generation](https://arxiv.org/abs/2606.29173) | image, touch, text → touch<br><sub>shown only, out: action</sub> |  |  |
| 2025&#8209;09 | **RLBind**<br>[RLBind: Adversarial-Invariant Cross-Modal Alignment for Unified Robust Embeddings](https://arxiv.org/abs/2509.14383) | text, image, video, sound, thermal → labels or embeddings |  |  |
| 2025&#8209;02 | **AnyTouch**<br>[AnyTouch: Learning Unified Static-Dynamic Representation across Multiple Visuo-tactile Sensors](https://arxiv.org/abs/2502.12191) | touch → labels or embeddings<br><sub>shown only, in: text, image; out: touch</sub> | ICLR 2025 | [Code](https://github.com/GeWu-Lab/AnyTouch) |
| 2024&#8209;12 | **GRAM**<br>[Gramian Multimodal Representation Learning and Alignment](https://arxiv.org/abs/2412.11959) | text, video, sound, depth → labels or embeddings | ICLR 2025 | [Code](https://github.com/ispamm/GRAM) · [Page](https://ispamm.github.io/GRAM/) |
| 2024&#8209;11 | **TaxaBind**<br>[TaxaBind: A Unified Embedding Space for Ecological Applications](https://arxiv.org/abs/2411.00683) | text, image, animal sound, satellite image, geolocation → labels or embeddings<br><sub>shown only, in: environmental sensing</sub> | WACV 2025 | [Code](https://github.com/mvrl/TaxaBind) |
| 2024&#8209;11 | **PRIMUS**<br>[PRIMUS: Pretraining IMU Encoders with Multimodal Self-Supervision](https://arxiv.org/abs/2411.15127) | IMU → labels or embeddings<br><sub>shown only, in: text, video</sub> | ICASSP Workshop 2025 | [Code](https://github.com/nokia-bell-labs/pretrained-imu-encoders) |
| 2024&#8209;07 | **OmniBind (Wang et al.)**<br>[OmniBind: Large-scale Omni Multimodal Representation via Binding Spaces](https://arxiv.org/abs/2407.11895) | text, image, sound, point cloud → labels or embeddings | ICLR 2025 | [Code](https://github.com/zehanwang01/OmniBind) · [Page](http://omnibind.github.io) |
| 2024&#8209;06 | **TLV-Link (Touch100k)**<br>[Touch100k: A Large-Scale Touch-Language-Vision Dataset for Touch-Centric Multimodal Representation](https://arxiv.org/abs/2406.03813) | text, touch → labels or embeddings<br><sub>shown only, in: image</sub> |  | [Page](https://cocacola-lab.github.io/Touch100k/) |
| 2024&#8209;05 | **OmniBind (Lyu et al.)**<br>[OmniBind: Teach to Build Unequal-Scale Modality Interaction for Omni-Bind of All](https://arxiv.org/abs/2405.16108) | text, image, sound, point cloud, thermal, event camera, touch → labels or embeddings |  |  |
| 2024&#8209;03 | **UniBind**<br>[UniBind: LLM-Augmented Unified and Balanced Representation Space to Bind Them All](https://arxiv.org/abs/2403.12532) | text, image, video, sound, point cloud, thermal, event camera → labels or embeddings | CVPR 2024 | [Code](https://github.com/QC-LY/UniBind) |
| 2024&#8209;01 | **UniTouch**<br>[Binding Touch to Everything: Learning Unified Multimodal Tactile Representations](https://arxiv.org/abs/2401.18084) | text, image, sound, touch → text, image, touch | CVPR 2024 | [Code](https://github.com/cfeng16/UniTouch) · [Page](https://cfeng16.github.io/UniTouch/) |
| 2023&#8209;11 | **ViT-Lens-2**<br>[ViT-Lens: Towards Omni-modal Representations](https://arxiv.org/abs/2311.16081) | text, video, sound, point cloud, depth, touch, EEG → labels or embeddings<br><sub>shown only, in: image; out: text, image</sub> | CVPR 2024 | [Code](https://github.com/TencentARC/ViT-Lens) |
| 2023&#8209;10 | **Uni3D**<br>[Uni3D: Exploring Unified 3D Representation at Scale](https://arxiv.org/abs/2310.06773) | text, point cloud → labels or embeddings<br><sub>shown only, in: image</sub> | ICLR 2024 | [Code](https://github.com/baaivision/Uni3D) |
| 2023&#8209;10 | **LanguageBind**<br>[LanguageBind: Extending Video-Language Pretraining to N-modality by Language-based Semantic Alignment](https://arxiv.org/abs/2310.01852) | text, image, video, sound, depth, thermal → labels or embeddings | ICLR 2024 | [Code](https://github.com/PKU-YuanGroup/LanguageBind) |
| 2023&#8209;10 | **Ex-MCR**<br>[Extending Multi-modal Contrastive Representations](https://arxiv.org/abs/2310.08884) | text, image, sound, point cloud → labels or embeddings | NeurIPS | [Code](https://github.com/MCR-PEFT/Ex-MCR) |
| 2023&#8209;09 | **Point-Bind & Point-LLM**<br>[Point-Bind & Point-LLM: Aligning Point Cloud with Multi-modality for 3D Understanding, Generation, and Instruction Following](https://arxiv.org/abs/2309.00615) | text, image, point cloud → labels or embeddings<br><sub>shown only, in: sound; out: text, 3D mesh</sub> |  | [Code](https://github.com/ZiyuGuo99/Point-Bind_Point-LLM) |
| 2023&#8209;08 | **ViT-Lens (3D)**<br>[ViT-Lens: Initiating Omni-Modal Exploration through 3D Insights](https://arxiv.org/abs/2308.10185) | text, point cloud → labels or embeddings<br><sub>shown only, in: image; out: text</sub> |  | [Code](https://github.com/TencentARC/ViT-Lens) |
| 2023&#8209;08 | **EventBind**<br>[EventBind: Learning a Unified Representation to Bind Them All for Event-based Open-world Understanding](https://arxiv.org/abs/2308.03135) | text, image, event camera → labels or embeddings | ECCV 2024 | [Page](https://vlislab22.github.io/EventBind/) |
| 2023&#8209;05 | **ULIP-2**<br>[ULIP-2: Towards Scalable Multimodal Pre-training for 3D Understanding](https://arxiv.org/abs/2305.08275) | text, point cloud → labels or embeddings<br><sub>shown only, in: image</sub> | CVPR 2024 | [Code](https://github.com/salesforce/ULIP) |
| 2023&#8209;05 | **OpenShape**<br>[OpenShape: Scaling Up 3D Shape Representation Towards Open-World Understanding](https://arxiv.org/abs/2305.10764) | text, point cloud → labels or embeddings<br><sub>shown only, in: image</sub> | NeurIPS 2023 | [Code](https://github.com/Colin97/OpenShape_code) · [Page](https://colin97.github.io/OpenShape/) |
| 2023&#8209;05 | **ImageBind**<br>[ImageBind: One Embedding Space To Bind Them All](https://arxiv.org/abs/2305.05665) | text, image, video, sound, depth, thermal, IMU → labels or embeddings | CVPR 2023 | [Code](https://github.com/facebookresearch/ImageBind) · [Page](https://imagebind.metademolab.com/) |
| 2023&#8209;05 | **C-MCR**<br>[Connecting Multi-modal Contrastive Representations](https://arxiv.org/abs/2305.14381) | text, image, sound, point cloud → labels or embeddings | NeurIPS 2023 |  |
| 2022&#8209;12 | **ULIP**<br>[ULIP: Learning a Unified Representation of Language, Images, and Point Clouds for 3D Understanding](https://arxiv.org/abs/2212.05171) | text, point cloud → labels or embeddings<br><sub>shown only, in: image</sub> | CVPR 2023 | [Code](https://github.com/salesforce/ULIP) |
| 2022&#8209;10 | **IMU2CLIP**<br>[IMU2CLIP: Multimodal Contrastive Learning for IMU Motion Sensors from Egocentric Videos and Text](https://arxiv.org/abs/2210.14395) | text, video, IMU → labels or embeddings |  | [Code](https://github.com/facebookresearch/imu2clip) |

<!-- END models:extended:alignment -->

#### Connector to a language model

<!-- BEGIN models:extended:connector -->

| Date | Model | Input → output | Venue | Links |
|:--|:--|:--|:--|:--|
| 2026&#8209;12 | **BLIP-Live-MoD** ⚡<br>[BLIP-Live-MoD: Learning to See Modalities on Demand for Proactive Streaming Video Understanding](https://arxiv.org/abs/2612.23680) | text, video, depth, gaze → text |  |  |
| 2026&#8209;08 | **Motion-Omni**<br>[Motion-Omni: End-to-End Joint Speech and Full-Body Motion for Spoken Dialogue](https://arxiv.org/abs/2609.04250) | text, speech → speech, body motion, face and gesture<br><sub>shown only, out: text</sub> |  | [Code](https://github.com/step-out/Motion-Omni) · [Page](https://step-out.github.io/Motion-Omni-Page/) |
| 2026&#8209;07 | **VVM-Tuning**<br>[Generalize LMMs to Versatile Visual Modalities via Fabricated Modality Synthesis](https://arxiv.org/abs/2607.10308) | text, thermal, depth, X-ray, optical flow → text<br><sub>shown only, in: image</sub> | ECCV 2026 | [Code](https://github.com/Hunter-Will/VVM-Tuning) |
| 2026&#8209;06 | **UniTac**<br>[UniTac: A Unified Multimodal Model for Cross-Sensor Tactile Understanding and Generation](https://arxiv.org/abs/2606.31451) | text, touch → text, touch<br><sub>shown only, in: image</sub> | ECCV 2026 |  |
| 2026&#8209;05 | **Touch-R1**<br>[Touch-R1: Reinforcing Touch Reasoning in MLLMs](https://arxiv.org/abs/2605.27154) | text, touch, image → text, touch |  | [Page](https://laiyingxin2.github.io/Projects) |
| 2026&#8209;05 | **MPM**<br>[Multimodal LLMs under Pairwise Modalities](https://arxiv.org/abs/2605.21059) | text, point cloud, touch, thermal → text<br><sub>shown only, in: image</sub> |  |  |
| 2026&#8209;03 | **SSAM**<br>[SSAM: Singular Subspace Alignment for Merging Multimodal Large Language Models](https://arxiv.org/abs/2603.21584) | text, image, video, sound, point cloud → text |  |  |
| 2026&#8209;02 | **Ex-Omni**<br>[Ex-Omni: Enabling 3D Facial Animation Generation for Omni-modal Large Language Models](https://arxiv.org/abs/2602.07106) | text, speech → text, speech, face and gesture |  | [Code](https://github.com/Tencent/Ex-Omni) |
| 2025&#8209;09 | **SEMI**<br>[Sample-efficient Integration of New Modalities into Large Language Models](https://arxiv.org/abs/2509.04606) | text, sound, satellite image, telescope image, IMU, molecule → text<br><sub>shown only, in: image, video</sub> |  | [Code](https://github.com/ospanbatyr/sample-efficient-multimodality) |
| 2025&#8209;03 | **MERA**<br>[Merge then Realign: Simple and Effective Modality-Incremental Continual Learning for Multimodal LLMs](https://arxiv.org/abs/2503.07663) | text, image, video, sound, point cloud → text | EMNLP 2025 |  |
| 2024&#8209;10 | **PathWeave**<br>[LLMs Can Evolve Continually on Modality for X-Modal Reasoning](https://arxiv.org/abs/2410.20178) | text, image, video, sound, depth, point cloud → text | NeurIPS | [Code](https://github.com/JiazuoYu/PathWeave) |
| 2024&#8209;09 | **EgoLM**<br>[EgoLM: Multi-Modal Language Model of Egocentric Motions](https://arxiv.org/abs/2409.18127) | text, video, sparse 6-DoF poses, body motion → text, body motion | CVPR 2025 | [Page](https://hongfz16.github.io/projects/EgoLM) |
| 2024&#8209;02 | **TVL (touch-vision-language)**<br>[A Touch, Vision, and Language Dataset for Multimodal Alignment](https://arxiv.org/abs/2402.13232) | text, image, touch → text | ICML | [Code](https://github.com/Max-Fu/tvl) · [Page](https://tactile-vlm.github.io) |
| 2024&#8209;02 | **NaiveMC / DAMC**<br>[Model Composition for Multimodal Large Language Models](https://arxiv.org/abs/2402.12750) | text, image, video, sound, point cloud → text | ACL | [Code](https://github.com/THUNLP-MT/ModelCompose) |
| 2024&#8209;02 | **CREMA**<br>[CREMA: Generalizable and Efficient Video-Language Reasoning via Multimodal Modular Fusion](https://arxiv.org/abs/2402.05889) | text, video, sound, depth, optical flow, surface normals, point cloud, touch, thermal → text | ICLR 2025 | [Code](https://github.com/Yui010206/CREMA) · [Page](https://CREMA-VideoLLM.github.io/) |
| 2024&#8209;01 | **MultiPLY**<br>[MultiPLY: A Multisensory Object-Centric Embodied Large Language Model in 3D World](https://arxiv.org/abs/2401.08577) | text, 3D scene, sound, touch, temperature → text, device control | CVPR | [Code](https://github.com/UMass-Embodied-AGI/MultiPLY) |
| 2023&#8209;12 | **OneLLM**<br>[OneLLM: One Framework to Align All Modalities with Language](https://arxiv.org/abs/2312.03700) | text, image, video, sound, point cloud, depth, surface normals, IMU, fMRI → text | CVPR 2024 | [Code](https://github.com/csuhan/OneLLM) |
| 2023&#8209;12 | **AllSpark**<br>[AllSpark: A Multimodal Spatio-Temporal General Intelligence Model with Ten Modalities via Language as a Reference Framework](https://arxiv.org/abs/2401.00546) | text, image, multispectral, hyperspectral, table, code, point cloud, trajectory, SAR, graph, video → labels or embeddings<br><sub>shown only, out: text</sub> | TGRS 2025 | [Code](https://github.com/GeoX-Lab/AllSpark) |
| 2023&#8209;11 | **X-InstructBLIP**<br>[X-InstructBLIP: A Framework for aligning X-Modal instruction-aware representations to LLMs and Emergent Cross-modal Reasoning](https://arxiv.org/abs/2311.18799) | text, image, video, sound, point cloud → text |  | [Code](https://github.com/artemisp/LAVIS-XInstructBLIP) |
| 2023&#8209;11 | **Octavius**<br>[Octavius: Mitigating Task Interference in MLLMs via LoRA-MoE](https://arxiv.org/abs/2311.02684) | text, image, point cloud → text | ICLR 2024 | [Page](https://openlamm.github.io/tutorial/) |
| 2023&#8209;09 | **ImageBind-LLM**<br>[ImageBind-LLM: Multi-modality Instruction Tuning](https://arxiv.org/abs/2309.03905) | text, image → text<br><sub>shown only, in: video, sound, point cloud</sub> |  | [Code](https://github.com/OpenGVLab/LLaMA-Adapter) |
| 2023&#8209;09 | **AnyMAL**<br>[AnyMAL: An Efficient and Scalable Any-Modality Augmented Language Model](https://arxiv.org/abs/2309.16058) | text, image, video, sound, IMU → text | EMNLP |  |
| 2023&#8209;07 | **Meta-Transformer**<br>[Meta-Transformer: A Unified Framework for Multimodal Learning](https://arxiv.org/abs/2307.10802) | text, image, point cloud, sound, speech, video, thermal, hyperspectral, X-ray, IMU, table, graph, time series → time series |  | [Code](https://github.com/invictus717/MetaTransformer) · [Page](https://kxgong.github.io/meta_transformer/) |
| 2023&#8209;06 | **LAMM**<br>[LAMM: Language-Assisted Multi-Modal Instruction-Tuning Dataset, Framework, and Benchmark](https://arxiv.org/abs/2306.06687) | text, image, point cloud → text | NeurIPS 2023 | [Code](https://github.com/OpenGVLab/LAMM) · [Page](https://openlamm.github.io/) |
| 2023&#8209;05 | **PandaGPT**<br>[PandaGPT: One Model To Instruction-Follow Them All](https://arxiv.org/abs/2305.16355) | <sub>shown only, in: text, image, video, sound, depth, thermal, IMU; out: text</sub> |  | [Code](https://github.com/yxuansu/pandagpt) · [Page](https://panda-gpt.github.io/) |
| 2023&#8209;02 | **ORCA**<br>[Cross-Modal Fine-Tuning: Align then Refine](https://arxiv.org/abs/2302.05738) | image, sound, ECG, EMG, table, simulation field, protein, DNA or RNA, telescope image, time series → labels or embeddings | ICML 2023 | [Code](https://github.com/sjunhongshen/ORCA) |

<!-- END models:extended:connector -->

#### Joint training

<!-- BEGIN models:extended:joint -->

| Date | Model | Input → output | Venue | Links |
|:--|:--|:--|:--|:--|
| 2026&#8209;10 | **UniSense (Beyond Omni)**<br>[Beyond Omni: A Unified MLLM for Embodied Sensory Understanding](https://arxiv.org/abs/2610.26751) | text, image, video, speech, depth, point cloud, IMU, touch, thermal, mmWave radar, body motion, electronic nose → text |  | [Code](https://github.com/Shiyun-x/Unisense) |
| 2026&#8209;05 | **EVA01**<br>[EVA01: Unified Native 3D Understanding and Generation via Mixture-of-Transformers](https://arxiv.org/abs/2605.16745) | text, image, 3D mesh → text, 3D mesh | TOG 2026 |  |
| 2025&#8209;07 | **OmniVec2**<br>[OmniVec2: A Novel Transformer based Network for Large Scale Multimodal and Multitask Learning](https://arxiv.org/abs/2507.13364) | text, image, video, sound, depth, point cloud, time series, table, graph, X-ray, thermal, hyperspectral → text<br><sub>shown only, in: IMU</sub> | CVPR 2024 |  |
| 2025&#8209;02 | **UniGraph2**<br>[UniGraph2: Learning a Unified Embedding Space to Bind Multimodal Graphs](https://arxiv.org/abs/2502.00806) | text, image, graph → labels or embeddings | WWW 2025 | [Code](https://github.com/yf-he/UniGraph2) |
| 2024&#8209;06 | **MiCo**<br>[Explore the Limits of Omni-modal Pretraining at Scale](https://arxiv.org/abs/2406.09412) | text, image, video, sound, depth, thermal, IMU, graph, time series, hyperspectral, table → text<br><sub>shown only, in: surface normals</sub> |  | [Code](https://github.com/invictus717/MiCo) · [Page](https://invictus717.github.io/MiCo/) |
| 2024&#8209;06 | **4M-21**<br>[4M-21: An Any-to-Any Vision Model for Tens of Tasks and Modalities](https://arxiv.org/abs/2406.09406) | image, depth → depth, body motion<br><sub>shown only, in: text, surface normals, segmentation map, edges, body motion, feature maps, metadata, color palette; out: text, image</sub> | NeurIPS 2024 | [Code](https://github.com/apple/ml-4m) |
| 2024&#8209;02 | **JAT (Jack of All Trades)**<br>[Jack of All Trades, Master of Some, a Multi-Purpose Transformer Agent](https://arxiv.org/abs/2402.09844) | text, image, robot state → device control<br><sub>shown only, out: text</sub> |  | [Code](https://github.com/huggingface/jat) |
| 2023&#8209;12 | **4M**<br>[4M: Massively Multimodal Masked Modeling](https://arxiv.org/abs/2312.06647) | text, image → image, depth<br><sub>shown only, in: depth, surface normals, segmentation map, bounding boxes; out: text</sub> | NeurIPS 2023 | [Code](https://github.com/apple/ml-4m) · [Page](https://4m.epfl.ch/) |
| 2023&#8209;11 | **OmniVec**<br>[OmniVec: Learning robust representations with cross modal sharing](https://arxiv.org/abs/2311.05709) | text, image, video, sound, depth, point cloud → text, depth<br><sub>shown only, in: speech</sub> | WACV 2024 |  |
| 2023&#8209;09 | **MultiModN**<br>[MultiModN- Multimodal, Multi-Task, Interpretable Modular Networks](https://arxiv.org/abs/2309.14118) | table, time series, X-ray, clinical text, weather station → labels or embeddings | NeurIPS 2023 | [Code](https://github.com/EPFLiGHT/MultiModN) |
| 2022&#8209;12 | **OFASys / OFA+**<br>[OFASys: A Multi-Modal Multi-Task Learning System for Building Generalist Models](https://arxiv.org/abs/2212.04408) | text, image, video, speech, table → text, image, speech, code<br><sub>shown only, in: sound; out: body motion</sub> |  | [Code](https://github.com/OFA-Sys/OFASys) |
| 2022&#8209;06 | **Unified-IO**<br>[Unified-IO: A Unified Model for Vision, Language, and Multi-Modal Tasks](https://arxiv.org/abs/2206.08916) | text, image → text, depth<br><sub>shown only, in: segmentation map; out: image</sub> | ICLR 2023 | [Code](https://github.com/allenai/unified-io-inference) |
| 2022&#8209;05 | **Gato**<br>[A Generalist Agent](https://arxiv.org/abs/2205.06175) | text, image, robot state → device control<br><sub>shown only, out: text</sub> | TMLR 2022 |  |
| 2022&#8209;04 | **MultiMAE**<br>[MultiMAE: Multi-modal Multi-task Masked Autoencoders](https://arxiv.org/abs/2204.01678) | image, depth, segmentation map → depth | ECCV 2022 | [Code](https://github.com/EPFL-VILAB/MultiMAE) · [Page](https://multimae.epfl.ch) |
| 2022&#8209;03 | **HighMMT**<br>[High-Modality Multimodal Transformer: Quantifying Modality & Interaction Heterogeneity for High-Modality Representation Learning](https://arxiv.org/abs/2203.01311) | text, image, video, sound, speech, time series, table, force, robot state, depth, sets → labels or embeddings | TMLR 2023 | [Code](https://github.com/pliang279/HighMMT) |
| 2022&#8209;01 | **Omnivore**<br>[Omnivore: A Single Model for Many Visual Modalities](https://arxiv.org/abs/2201.08377) | image, video, RGB-D → labels or embeddings | CVPR 2022 |  |

<!-- END models:extended:joint -->

#### Other designs

Models that share an architecture or a fusion module, but are not trained as one model for all modalities.

<!-- BEGIN models:extended:other -->

| Date | Model | Input → output | Venue | Links |
|:--|:--|:--|:--|:--|
| 2024&#8209;02 | **bGPT**<br>[Beyond Language Models: Byte Models are Digital World Simulators](https://arxiv.org/abs/2402.19155) | text, image, speech, sheet music, cpu states → text, sheet music, cpu states<br><sub>shown only, in: sound; out: image, sound</sub> |  | [Code](https://github.com/sanderwood/bgpt) |
| 2024&#8209;01 | **Multimodal Pathway (M2PT)**<br>[Multimodal Pathway: Improve Transformers with Irrelevant Data from Other Modalities](https://arxiv.org/abs/2401.14405) | image, video, sound, point cloud → labels or embeddings | CVPR 2024 | [Code](https://github.com/AILab-CVC/M2PT) |
| 2023&#8209;11 | **UniRepLKNet**<br>[UniRepLKNet: A Universal Perception Large-Kernel ConvNet for Audio, Video, Point Cloud, Time-Series and Image Recognition](https://arxiv.org/abs/2311.15599) | image, video, point cloud, time series, speech → labels or embeddings | CVPR 2024 | [Code](https://github.com/AILab-CVC/UniRepLKNet) |
| 2022&#8209;02 | **Hierarchical Perceiver**<br>[HiP: Hierarchical Perceiver](https://arxiv.org/abs/2202.10890) | image, video, sound, point cloud → labels or embeddings |  |  |
| 2021&#8209;07 | **Perceiver IO**<br>[Perceiver IO: A General Architecture for Structured Inputs & Outputs](https://arxiv.org/abs/2107.14795) | text, image, video, sound, game entities → video, sound<br><sub>shown only, out: text</sub> | ICLR 2022 | [Code](https://github.com/google-deepmind/deepmind-research/tree/master/perceiver) · [Page](https://dpmd.ai/perceiver-code) |
| 2021&#8209;03 | **Perceiver**<br>[Perceiver: General Perception with Iterative Attention](https://arxiv.org/abs/2103.03206) | image, video, sound, point cloud → labels or embeddings | ICML 2021 |  |

<!-- END models:extended:other -->

### Domain-specific models

Models that combine the instruments and notations of one field.

#### Medicine and healthcare

<!-- BEGIN models:domain:medicine -->

| Date | Model | Input → output | Integration | Venue | Links |
|:--|:--|:--|:--|:--|:--|
| 2026&#8209;08 | **MedUAG**<br>[MedUAG: Unified Understanding and Generation for Medical Multimodal Models](https://arxiv.org/abs/2608.18937) | text, X-ray, CT, MRI, PET, pathology slide → text, CT, MRI, PET, pathology slide<br><sub>shown only, out: X-ray</sub> | Connector |  |  |
| 2026&#8209;07 | **Multimodal EHR FM**<br>[Autoregressive EHR Foundation Models with Multimodal Inputs](https://arxiv.org/abs/2607.22264) | health record, ECG, X-ray, clinical text → health record | Joint |  |  |
| 2025&#8209;11 | **OralGPT-Omni**<br>[OralGPT-Omni: A Versatile Dental Multimodal Large Language Model](https://arxiv.org/abs/2511.22055) | text, image, video, X-ray, pathology slide → text<br><sub>shown only, in: 3D mesh</sub> | Connector | CVPR 2026 |  |
| 2025&#8209;10 | **UniMedVL**<br>[UniMedVL: Unifying Medical Multimodal Understanding and Generation through Observation-Knowledge-Analysis](https://arxiv.org/abs/2510.15710) | text, X-ray, CT, MRI, pathology slide → text, X-ray, CT, MRI, pathology slide, OCT, fundus or skin image, ultrasound, endoscopy video<br><sub>shown only, in: OCT, fundus or skin image, endoscopy video, ultrasound</sub> | Connector |  | [Code](https://github.com/uni-medical/UniMedVL) · [Page](https://uni-medical.github.io/UniMedVL_Web/) |
| 2025&#8209;09 | **UniECG**<br>[UniECG: Understanding and Generating ECG in One Unified Model](https://arxiv.org/abs/2509.18588) | text, ECG → text, ECG<br><sub>shown only, in: image</sub> | Connector |  |  |
| 2025&#8209;07 | **MedGemma**<br>[MedGemma Technical Report](https://arxiv.org/abs/2507.05201) | text, health record, X-ray, CT, MRI, pathology slide, fundus or skin image → text | Connector | Nature Medicine | [Code](https://github.com/Google-Health/medgemma) · [Page](https://goo.gle/medgemma) |
| 2025&#8209;06 | **Lingshu**<br>[Lingshu: A Generalist Foundation Model for Unified Multimodal Medical Understanding and Reasoning](https://arxiv.org/abs/2506.07044) | text, X-ray, CT, MRI, ultrasound, pathology slide, fundus or skin image, OCT, microscopy → text<br><sub>shown only, in: endoscopy video</sub> | Connector |  | [Page](https://alibaba-damo-academy.github.io/lingshu/) |
| 2025&#8209;04 | **UniBiomed**<br>[UniBiomed: A Universal Foundation Model for Grounded Biomedical Image Interpretation](https://arxiv.org/abs/2504.21336) | text, X-ray, CT, MRI, PET, pathology slide, OCT, ultrasound, fundus or skin image, endoscopy video → text | Connector |  | [Code](https://github.com/Luffy03/UniBiomed) |
| 2025&#8209;04 | **OmniV-Med**<br>[OmniV-Med: Scaling Medical Vision-Language Model for Universal Visual Understanding](https://arxiv.org/abs/2504.14692) | text, X-ray, CT, MRI, pathology slide, endoscopy video → text<br><sub>shown only, in: ultrasound</sub> | Connector |  |  |
| 2025&#8209;02 | **HealthGPT**<br>[HealthGPT: A Medical Large Vision-Language Model for Unifying Comprehension and Generation via Heterogeneous Knowledge Adaptation](https://arxiv.org/abs/2502.09838) | text, X-ray, CT, MRI, ultrasound, OCT, fundus or skin image, microscopy, pathology slide → text, CT, MRI<br><sub>shown only, out: X-ray</sub> | Connector | ICML 2025 | [Code](https://github.com/ZJU4HealthCare/HealthGPT) |
| 2025&#8209;01 | **THREADS**<br>[Molecular-driven Foundation Model for Oncologic Pathology](https://arxiv.org/abs/2501.16652) | pathology slide, RNA expression, gene variants → labels or embeddings | Alignment |  | [Code](https://github.com/mahmoodlab/trident) |
| 2024&#8209;12 | **UniMed-CLIP**<br>[UniMed-CLIP: Towards a Unified Image-Text Pretraining Paradigm for Diverse Medical Imaging Modalities](https://arxiv.org/abs/2412.10372) | text, X-ray, CT, MRI, ultrasound, pathology slide, fundus or skin image → labels or embeddings<br><sub>shown only, in: OCT</sub> | Alignment |  | [Code](https://github.com/mbzuai-oryx/UniMed-CLIP) |
| 2024&#8209;11 | **Symile**<br>[Contrasting with Symile: Simple Model-Agnostic Representation Learning for Unlimited Modalities](https://arxiv.org/abs/2411.01053) | X-ray, ECG, health record, image, text, speech → labels or embeddings | Alignment | NeurIPS 2024 | [Code](https://github.com/rajesh-lab/symile) |
| 2024&#8209;10 | **PanDerm**<br>[A Multimodal Vision Foundation Model for Clinical Dermatology](https://arxiv.org/abs/2410.15038) | fundus or skin image, image, pathology slide → labels or embeddings | Joint |  | [Code](https://github.com/SiyuanYan1/PanDerm) |
| 2024&#8209;10 | **MedImageInsight**<br>[MedImageInsight: An Open-Source Embedding Model for General Domain Medical Imaging](https://arxiv.org/abs/2410.06542) | text, X-ray, CT, MRI, ultrasound, pathology slide, fundus or skin image, OCT → text | Alignment |  |  |
| 2024&#8209;09 | **Uni-Med**<br>[Uni-Med: A Unified Medical Generalist Foundation Model For Multi-Task Learning Via Connector-MoE](https://arxiv.org/abs/2409.17508) | text, X-ray, CT, MRI, pathology slide, fundus or skin image → text | Connector | NeurIPS | [Code](https://github.com/MSIIP/Uni-Med) |
| 2024&#8209;09 | **EyeCLIP**<br>[EyeCLIP: A visual-language foundation model for multi-modal ophthalmic image analysis](https://arxiv.org/abs/2409.06644) | text → labels or embeddings<br><sub>shown only, in: fundus or skin image, OCT</sub> | Alignment |  | [Code](https://github.com/Michi-3000/EyeCLIP) |
| 2024&#8209;08 | **LLaVA-Tri (MedTrinity-25M)**<br>[MedTrinity-25M: A Large-scale Multimodal Dataset with Multigranular Annotations for Medicine](https://arxiv.org/abs/2408.02900) | text, X-ray, CT, MRI, pathology slide → text<br><sub>shown only, in: PET, fundus or skin image</sub> | Connector | ICLR 2025 | [Code](https://github.com/UCSC-VLAA/MedTrinity-25M) · [Page](https://yunfeixie233.github.io/MedTrinity-25M/) |
| 2024&#8209;07 | **MiniGPT-Med**<br>[MiniGPT-Med: Large Language Model as a General Interface for Radiology Diagnosis](https://arxiv.org/abs/2407.04106) | text, X-ray, CT, MRI → text | Connector |  | [Code](https://github.com/vision-cair/minigpt-med) |
| 2024&#8209;06 | **Merlin**<br>[Merlin: A Computed Tomography Vision-Language Foundation Model and Dataset](https://arxiv.org/abs/2406.06512) | CT, clinical text → text<br><sub>shown only, in: health record</sub> | Alignment | Nature | [Code](https://github.com/StanfordMIMI/Merlin) |
| 2024&#8209;06 | **HuatuoGPT-Vision**<br>[HuatuoGPT-Vision, Towards Injecting Medical Visual Knowledge into Multimodal LLMs at Scale](https://arxiv.org/abs/2406.19280) | text, X-ray, CT, MRI, pathology slide, ultrasound, OCT, fundus or skin image, microscopy → text | Connector |  | [Code](https://github.com/freedomintelligence/huatuogpt-vision) |
| 2024&#8209;05 | **MedVersa**<br>[MedVersa: A Generalist Foundation Model for Medical Image Interpretation](https://arxiv.org/abs/2405.07988) | text, X-ray, CT, fundus or skin image, MRI, ultrasound, endoscopy video, pathology slide → text | Connector |  |  |
| 2024&#8209;05 | **Med-Gemini (2D/3D/Polygenic)**<br>[Advancing Multimodal Medical Capabilities of Gemini](https://arxiv.org/abs/2405.03162) | text, X-ray, CT, MRI, pathology slide, fundus or skin image, DNA or RNA → text | Connector |  |  |
| 2024&#8209;05 | **BiomedParse**<br>[BiomedParse: a biomedical foundation model for image parsing of everything everywhere all at once](https://arxiv.org/abs/2405.12971) | text, CT, MRI, X-ray, pathology slide, ultrasound, fundus or skin image, endoscopy video, OCT → labels or embeddings | Joint | Nature Methods | [Code](https://github.com/microsoft/BiomedParse) · [Page](https://aka.ms/biomedparse-project) |
| 2024&#8209;04 | **Med-Gemini**<br>[Capabilities of Gemini Models in Medicine](https://arxiv.org/abs/2404.18416) | text, health record, ECG, endoscopy video, video, X-ray, pathology slide, fundus or skin image → text<br><sub>shown only, in: DNA or RNA, CT, MRI, ultrasound, PET</sub> | Connector |  |  |
| 2024&#8209;03 | **MedM2G**<br>[MedM2G: Unifying Medical Multi-Modal Generation via Cross-Guided Diffusion with Visual Invariant](https://arxiv.org/abs/2403.04290) | text, X-ray, CT, MRI → text, X-ray, CT, MRI | Connector | CVPR |  |
| 2024&#8209;03 | **MEDBind**<br>[MEDBind: Unifying Language and Multimodal Medical Data Embeddings](https://arxiv.org/abs/2403.12894) | clinical text, X-ray, ECG → labels or embeddings | Alignment | MICCAI |  |
| 2023&#8209;11 | **MedCoSS**<br>[Continual Self-supervised Learning: Towards Universal Multi-modal Medical Data Representation Learning](https://arxiv.org/abs/2311.17597) | text, X-ray, CT, MRI, pathology slide → labels or embeddings<br><sub>shown only, in: clinical text</sub> | Joint | CVPR | [Code](https://github.com/yeerwen/MedCoSS) |
| 2023&#8209;10 | **VisionFM**<br>[VisionFM: a Multi-Modal Multi-Task Vision Foundation Model for Generalist Ophthalmic Artificial Intelligence](https://arxiv.org/abs/2310.04992) | fundus or skin image, OCT, ultrasound, MRI, image → labels or embeddings | Other | NEJM AI |  |
| 2023&#8209;08 | **RadFM**<br>[Towards Generalist Foundation Model for Radiology by Leveraging Web-scale 2D&3D Medical Data](https://arxiv.org/abs/2308.02463) | text, X-ray, CT, MRI, PET, ultrasound → text | Connector |  | [Code](https://github.com/chaoyi-wu/radfm) |
| 2023&#8209;07 | **Med-PaLM M**<br>[Towards Generalist Biomedical AI](https://arxiv.org/abs/2307.14334) | text, clinical text, X-ray, CT, MRI, pathology slide, fundus or skin image, gene variants → text | Connector | NEJM AI 2024 |  |
| 2023&#8209;07 | **HeLM**<br>[Multimodal LLMs for health grounded in individual-specific data](https://arxiv.org/abs/2307.09018) | text, table, spirogram → text | Connector | ML4MHD |  |
| 2023&#8209;06 | **LLaVA-Med**<br>[LLaVA-Med: Training a Large Language-and-Vision Assistant for Biomedicine in One Day](https://arxiv.org/abs/2306.00890) | text, X-ray, CT, MRI, pathology slide → text | Connector | NeurIPS 2023 | [Code](https://github.com/microsoft/LLaVA-Med) · [Page](https://aka.ms/llava-med) |
| 2023&#8209;05 | **BiomedGPT**<br>[BiomedGPT: A Generalist Vision-Language Foundation Model for Diverse Biomedical Tasks](https://arxiv.org/abs/2305.17100) | text, clinical text, X-ray, CT, MRI, pathology slide, fundus or skin image, ultrasound, OCT, microscopy → text | Joint | Nature Medicine | [Code](https://github.com/taokz/BiomedGPT) |
| 2023&#8209;03 | **BiomedCLIP**<br>[BiomedCLIP: a multimodal biomedical foundation model pretrained from fifteen million scientific image-text pairs](https://arxiv.org/abs/2303.00915) | text, X-ray, CT, MRI, pathology slide → labels or embeddings<br><sub>shown only, in: microscopy</sub> | Alignment |  | [Page](https://aka.ms/biomedclip) |
| 2022&#8209;02 | **HAIM**<br>[Integrated multimodal artificial intelligence framework for healthcare applications](https://arxiv.org/abs/2202.12998) | X-ray, health record, clinical text, time series, table → labels or embeddings | Other | npj Digital Medicine 2022 | [Code](https://github.com/lrsoenksen/HAIM) |

<!-- END models:domain:medicine -->

#### Earth observation

<!-- BEGIN models:domain:earth -->

| Date | Model | Input → output | Integration | Venue | Links |
|:--|:--|:--|:--|:--|:--|
| 2026&#8209;06 | **Earth-OneVision**<br>[Earth-OneVision: Extending Remote Sensing Multimodal Large Language Models to More Sensor Modalities and Tasks](https://arxiv.org/abs/2606.10819) | text, image, video, SAR, thermal, multispectral → text | Connector |  |  |
| 2025&#8209;07 | **SkySense V2**<br>[SkySense V2: A Unified Foundation Model for Multi-modal Remote Sensing](https://arxiv.org/abs/2507.13812) | image, multispectral, SAR → labels or embeddings | Joint | ICCV |  |
| 2025&#8209;07 | **RingMo-Agent**<br>[RingMo-Agent: A Unified Remote Sensing Foundation Model for Multi-Platform and Multi-Modal Reasoning](https://arxiv.org/abs/2507.20776) | text, image, SAR, thermal → text, action | Connector | TPAMI 2026 |  |
| 2025&#8209;07 | **AlphaEarth Foundations**<br>[AlphaEarth Foundations: An embedding field model for accurate and efficient global mapping from sparse label data](https://arxiv.org/abs/2507.22291) | multispectral, SAR, thermal → labels or embeddings<br><sub>shown only, in: LiDAR, elevation, climate grid, text</sub> | Joint |  |  |
| 2025&#8209;06 | **EarthMind**<br>[EarthMind: Leveraging Cross-Sensor Data for Advanced Earth Observation Interpretation with a Unified Multimodal LLM](https://arxiv.org/abs/2506.01667) | text, image, SAR, multispectral → text | Connector |  | [Code](https://github.com/shuyansy/Earth-Observation-VLMs) |
| 2025&#8209;04 | **TerraMind**<br>[TerraMind: Large-Scale Generative Multimodality for Earth Observation](https://arxiv.org/abs/2504.11171) | multispectral, SAR, image, land cover map → multispectral, SAR, elevation, vegetation map, land cover map<br><sub>shown only, in: elevation, text, geolocation; out: text, geolocation</sub> | Joint | ICCV 2025 | [Code](https://github.com/IBM/terramind) · [Page](https://ibm.github.io/terramind/) |
| 2025&#8209;03 | **Panopticon**<br>[Panopticon: Advancing Any-Sensor Foundation Models for Earth Observation](https://arxiv.org/abs/2503.10845) | image, multispectral, SAR, hyperspectral → labels or embeddings | Joint | CVPR 2025 | [Code](https://github.com/Panopticon-FM/panopticon) |
| 2025&#8209;03 | **DOFA-CLIP (GeoLangBind)**<br>[DOFA-CLIP: Multimodal Vision-Language Foundation Models for Earth Observation](https://arxiv.org/abs/2503.06312) | text, image, multispectral → labels or embeddings<br><sub>shown only, in: SAR, hyperspectral, elevation, thermal</sub> | Alignment |  | [Code](https://github.com/xiong-zhitong/DOFA-CLIP) |
| 2025&#8209;03 | **Copernicus-FM**<br>[Towards a Unified Copernicus Foundation Model for Earth Vision](https://arxiv.org/abs/2503.11849) | multispectral, SAR, atmospheric composition → labels or embeddings<br><sub>shown only, in: elevation</sub> | Joint | ICCV 2025 | [Code](https://github.com/zhu-xlab/Copernicus-FM) |
| 2025&#8209;02 | **Galileo**<br>[Galileo: Learning Global & Local Features of Many Remote Sensing Modalities](https://arxiv.org/abs/2502.09356) | multispectral, SAR, elevation, climate grid → labels or embeddings<br><sub>shown only, in: night lights</sub> | Joint | ICML 2025 | [Code](https://github.com/nasaharvest/galileo) |
| 2024&#8209;12 | **EarthDial**<br>[EarthDial: Turning Multi-sensory Earth Observations to Interactive Dialogues](https://arxiv.org/abs/2412.15190) | text, image, multispectral, SAR, thermal → text<br><sub>shown only, in: hyperspectral</sub> | Connector | CVPR | [Code](https://github.com/hiyamdebary/EarthDial) |
| 2024&#8209;12 | **AnySat**<br>[AnySat: One Earth Observation Model for Many Resolutions, Scales, and Modalities](https://arxiv.org/abs/2412.14123) | image, multispectral, SAR → labels or embeddings | Joint | CVPR 2025 | [Code](https://github.com/gastruc/AnySat) |
| 2024&#8209;05 | **MMEarth**<br>[MMEarth: Exploring Multi-Modal Pretext Tasks For Geospatial Representation Learning](https://arxiv.org/abs/2405.02771) | multispectral → labels or embeddings<br><sub>shown only, in: SAR, elevation, climate grid</sub> | Joint | ECCV 2024 | [Code](https://github.com/vishalned/MMEarth-train) · [Page](https://vishalned.github.io/mmearth) |
| 2024&#8209;04 | **OmniSat**<br>[OmniSat: Self-Supervised Modality Fusion for Earth Observation](https://arxiv.org/abs/2404.08351) | image, multispectral, SAR → labels or embeddings | Joint | ECCV 2024 | [Code](https://github.com/gastruc/OmniSat) |
| 2024&#8209;04 | **msGFM**<br>[Bridging Remote Sensors with Multisensor Geospatial Foundation Models](https://arxiv.org/abs/2404.01260) | image, multispectral, SAR, elevation → multispectral | Joint | CVPR | [Code](https://github.com/boranhan/Geospatial_Foundation_Models) |
| 2024&#8209;03 | **DOFA**<br>[Neural Plasticity-Inspired Multimodal Foundation Model for Earth Observation](https://arxiv.org/abs/2403.15356) | image, multispectral, SAR → labels or embeddings<br><sub>shown only, in: hyperspectral</sub> | Joint |  | [Code](https://github.com/zhu-xlab/DOFA) |
| 2024&#8209;01 | **OFA-Net**<br>[One for All: Toward Unified Foundation Models for Earth Vision](https://arxiv.org/abs/2401.07527) | image, multispectral → labels or embeddings<br><sub>shown only, in: SAR, hyperspectral</sub> | Joint | IGARSS |  |
| 2024&#8209;01 | **EarthGPT**<br>[EarthGPT: A Universal Multi-modal Large Language Model for Multi-sensor Image Comprehension in Remote Sensing Domain](https://arxiv.org/abs/2401.16822) | text, image → text<br><sub>shown only, in: SAR, thermal</sub> | Connector | TGRS | [Code](https://github.com/wivizhang/EarthGPT) |
| 2023&#8209;12 | **SkySense**<br>[SkySense: A Multi-Modal Remote Sensing Foundation Model Towards Universal Interpretation for Earth Observation Imagery](https://arxiv.org/abs/2312.10115) | image, multispectral, SAR → labels or embeddings | Joint | CVPR 2024 |  |
| 2023&#8209;12 | **FoMo-Net**<br>[FoMo: Multi-Modal, Multi-Scale and Multi-Task Remote Sensing Foundation Models for Forest Monitoring](https://arxiv.org/abs/2312.10114) | multispectral, SAR, image, elevation → labels or embeddings<br><sub>shown only, in: LiDAR, hyperspectral</sub> | Joint | AAAI 2025 | [Code](https://github.com/RolnickLab/FoMo-Bench) |
| 2023&#8209;04 | **Presto**<br>[Lightweight, Pre-trained Transformers for Remote Sensing Timeseries](https://arxiv.org/abs/2304.14065) | multispectral, SAR, elevation, climate grid → labels or embeddings | Joint |  |  |

<!-- END models:domain:earth -->

#### Robots and driving

<!-- BEGIN models:domain:embodied -->

| Date | Model | Input → output | Integration | Venue | Links |
|:--|:--|:--|:--|:--|:--|
| 2026&#8209;12 | **TouchWAM** ⚡<br>[TouchWAM: Unification Unlocks Scale for Tactile Dexterous World Action Models](https://arxiv.org/abs/2612.09653) | video, text, robot state, touch → action<br><sub>shown only, out: video, touch</sub> | Joint |  | [Code](https://github.com/PhanesAI/TouchWAM) |
| 2026&#8209;10 | **GPT-6 Astra** ⚡<br>[GPT-6 Astra Is a Native Visuo-Tactile Policy for Contact-Rich Manipulation](https://arxiv.org/abs/2610.26846) | image, touch, robot state, text → action | Not disclosed |  | [Code](https://github.com/PIER-Lab/TacTalent) · [Page](https://tactalent.github.io/) |
| 2026&#8209;07 | **ViTacWorld**<br>[ViTacWorld: Scaling Visuo-Tactile World Models for Contact-Rich Robot Manipulation](https://arxiv.org/abs/2607.22530) | video, touch, robot state → video, touch<br><sub>shown only, in: text</sub> | Connector |  | [Page](https://vitacworld.github.io/) |
| 2026&#8209;07 | **N0-TWAM** ⚡<br>[N0-TWAM: Scaling Tactile-Native World-Action Model for Contact-Rich Manipulation](https://arxiv.org/abs/2607.23783) | video, text, robot state, touch → action<br><sub>shown only, out: video, touch</sub> | Joint |  | [Code](https://github.com/neoteai/N0-TWAM) |
| 2026&#8209;06 | **TAP-VLA** ⚡<br>[TAP-VLA: Tactile Annotation Prompting for Vision Language Action Models](https://arxiv.org/abs/2606.29089) | image, touch, text, robot state → action | Connector |  |  |
| 2026&#8209;04 | **Modular Sensory Stream** ⚡<br>[Modular Sensory Stream for Integrating Physical Feedback in Vision-Language-Action Models](https://arxiv.org/abs/2604.23272) | image, text, touch, force, robot state → action | Connector | CoRL 2026 | [Page](https://jiminlx.github.io/MoSS) |
| 2026&#8209;03 | **HapticVLA** ⚡<br>[HapticVLA: Contact-Rich Manipulation via Vision-Language-Action Model without Inference-Time Tactile Sensing](https://arxiv.org/abs/2603.15257) | image, text, robot state → action<br><sub>shown only, in: touch</sub> | Connector | IROS 2026 | [Code](https://github.com/Advanced-Robotic-Manipulation/crab) · [Page](https://advanced-robotic-manipulation.github.io/websites/hapticvla/) |
| 2026&#8209;02 | **Visuo-Tactile World Model**<br>[Visuo-Tactile World Models](https://arxiv.org/abs/2602.06001) | image, touch, robot state → image<br><sub>shown only, out: touch</sub> | Joint |  |  |
| 2026&#8209;01 | **TaF-VLA** ⚡<br>[TaF-VLA: Tactile-Force Alignment in Vision-Language-Action Models for Force-aware Manipulation](https://arxiv.org/abs/2601.20321) | image, touch, text → action<br><sub>shown only, in: force</sub> | Connector | T-RO |  |
| 2025&#8209;09 | **TA-VLA** ⚡<br>[TA-VLA: Elucidating the Design Space of Torque-aware Vision-Language-Action Models](https://arxiv.org/abs/2509.07962) | image, text, force, robot state → action<br><sub>shown only, out: force</sub> | Connector | CoRL 2025 | [Page](https://zzongzheng0918.github.io/Torque-Aware-VLA.github.io/) |
| 2025&#8209;09 | **MLA** ⚡<br>[MLA: A Multisensory Language-Action Model for Multimodal Understanding and Forecasting in Robotic Manipulation](https://arxiv.org/abs/2509.26642) | image, point cloud, touch, text, robot state → action<br><sub>shown only, out: image, point cloud</sub> | Connector | ICRA 2026 | [Code](https://github.com/ZhuoyangLiu2005/MLA) · [Page](https://sites.google.com/view/open-mla) |
| 2025&#8209;08 | **OmniVTLA** ⚡<br>[OmniVTLA: Vision-Tactile-Language-Action Models with Semantic-Aligned Tactile Sensing](https://arxiv.org/abs/2508.08706) | image, touch, text, robot state → action | Connector | RA-L 2026 | [Page](https://readerek.github.io/Objtac.github.io) |
| 2025&#8209;07 | **VLA-Touch** ⚡<br>[VLA-Touch: Enhancing Vision-Language-Action Models with Dual-Level Tactile Feedback](https://arxiv.org/abs/2507.17294) | image, touch, text, robot state → action | Tools |  | [Code](https://github.com/jxbi1010/VLA-Touch) |
| 2025&#8209;07 | **Tactile-VLA** ⚡<br>[Tactile-VLA: Unlocking Vision-Language-Action Model's Physical Knowledge for Tactile Generalization](https://arxiv.org/abs/2507.09160) | image, text, touch, robot state → action, force<br><sub>shown only, out: text</sub> | Connector |  |  |
| 2025&#8209;05 | **VTLA** ⚡<br>[VTLA: Vision-Tactile-Language-Action Model with Preference Learning for Insertion Manipulation](https://arxiv.org/abs/2505.09577) | image, touch, text → action | Connector |  | [Page](https://sites.google.com/view/vtla) |
| 2025&#8209;05 | **ForceVLA** ⚡<br>[ForceVLA: Enhancing VLA Models with a Force-aware MoE for Contact-rich Manipulation](https://arxiv.org/abs/2505.22159) | image, text, force, robot state → action | Connector | NeurIPS 2025 | [Page](https://sites.google.com/view/forcevla2025/) |
| 2025&#8209;03 | **TLA** ⚡<br>[TLA: Tactile-Language-Action Model for Contact-Rich Manipulation](https://arxiv.org/abs/2503.08548) | touch, text → action | Connector | CoRL | [Page](https://sites.google.com/view/tactile-language-action/) |
| 2025&#8209;03 | **PointVLA** ⚡<br>[PointVLA: Injecting the 3D World into Vision-Language-Action Models](https://arxiv.org/abs/2503.07511) | image, point cloud, text → action | Connector |  |  |
| 2025&#8209;02 | **VLAS** ⚡<br>[VLAS: Vision-Language-Action Model With Speech Instructions For Customized Robot Manipulation](https://arxiv.org/abs/2502.13508) | image, speech, text → action, text | Connector | ICLR 2025 | [Code](https://github.com/whichwhichgone/VLAS) |
| 2025&#8209;01 | **FuSe** ⚡<br>[Beyond Sight: Finetuning Generalist Robot Policies with Heterogeneous Sensors via Language Grounding](https://arxiv.org/abs/2501.04693) | image, touch, sound, text → action<br><sub>shown only, in: robot state</sub> | Connector | ICRA | [Code](https://github.com/fuse-model/FuSe) · [Page](https://fuse-model.github.io/) |
| 2024&#8209;10 | **π0** ⚡<br>[π0: A Vision-Language-Action Flow Model for General Robot Control](https://arxiv.org/abs/2410.24164) | image, text, robot state → action | Connector | RSS 2025 | [Code](https://github.com/Physical-Intelligence/openpi) |
| 2024&#8209;06 | **OpenVLA** ⚡<br>[OpenVLA: An Open-Source Vision-Language-Action Model](https://arxiv.org/abs/2406.09246) | image, text → action | Connector | CoRL 2024 | [Code](https://github.com/openvla/openvla) · [Page](https://openvla.github.io/) |
| 2024&#8209;06 | **ManiWAV** ⚡<br>[ManiWAV: Learning Robot Manipulation from In-the-Wild Audio-Visual Data](https://arxiv.org/abs/2406.19464) | image, sound → action | Joint | CoRL 2024 | [Page](https://maniwav.github.io/) |
| 2024&#8209;03 | **3D-VLA**<br>[3D-VLA: A 3D Vision-Language-Action Generative World Model](https://arxiv.org/abs/2403.09631) | image, depth, point cloud, text → text, image, point cloud, action<br><sub>shown only, out: depth</sub> | Connector | ICML | [Code](https://github.com/UMass-Embodied-AGI/3D-VLA) |
| 2023&#8209;12 | **LMDrive** ⚡<br>[LMDrive: Closed-Loop End-to-End Driving with Large Language Models](https://arxiv.org/abs/2312.07488) | image, LiDAR, text → action | Connector | CVPR 2024 | [Code](https://github.com/opendilab/LMDrive) · [Page](https://hao-shao.com/projects/lmdrive.html) |
| 2023&#8209;12 | **DriveMLM** ⚡<br>[DriveMLM: Aligning Multi-Modal Large Language Models with Behavioral Planning States for Autonomous Driving](https://arxiv.org/abs/2312.09245) | image, LiDAR, text → text, action | Connector | Visual Intelligence | [Code](https://github.com/opengvlab/drivemlm) |
| 2023&#8209;11 | **LEO**<br>[An Embodied Generalist Agent in 3D World](https://arxiv.org/abs/2311.12871) | image, 3D scene, point cloud, text → text, action | Connector | ICML 2024 | [Code](https://github.com/embodied-generalist/embodied-generalist) · [Page](https://embodied-generalist.github.io) |
| 2023&#8209;09 | **MUTEX** ⚡<br>[MUTEX: Learning Unified Policies from Multimodal Task Specifications](https://arxiv.org/abs/2309.14320) | text, speech, image, video, robot state → action | Joint | CoRL 2023 | [Page](https://ut-austin-rpl.github.io/MUTEX/) |
| 2023&#8209;07 | **RT-2** ⚡<br>[RT-2: Vision-Language-Action Models Transfer Web Knowledge to Robotic Control](https://arxiv.org/abs/2307.15818) | image, text → action<br><sub>shown only, out: text</sub> | Connector | CoRL 2023 | [Page](https://robotics-transformer.github.io/) |
| 2023&#8209;03 | **PaLM-E**<br>[PaLM-E: An Embodied Multimodal Language Model](https://arxiv.org/abs/2303.03378) | image, text, robot state, 3D scene → text | Connector | ICML 2023 |  |
| 2022&#8209;12 | **See-Hear-Feel** ⚡<br>[See, Hear, and Feel: Smart Sensory Fusion for Robotic Manipulation](https://arxiv.org/abs/2212.03858) | image, sound, touch → action | Joint | CoRL 2022 | [Code](https://github.com/JunzheJosephZhu/see_hear_feel) · [Page](https://ai.stanford.edu/~rhgao/see_hear_feel/) |

<!-- END models:domain:embodied -->

#### Molecules, proteins and science

<!-- BEGIN models:domain:science -->

| Date | Model | Input → output | Integration | Venue | Links |
|:--|:--|:--|:--|:--|:--|
| 2026&#8209;08 | **MM-Spectrum**<br>[MM-Spectrum: Multimodal Multi-spectral Molecular Structural Elucidation with a Stable MoE Framework](https://arxiv.org/abs/2608.27286) | NMR, spectrum, mass spectrum → molecule | Joint | ICML 2026 | [Code](https://github.com/HHHTTY/MM-Spectrum) |
| 2026&#8209;07 | **Monkey King Bang**<br>[Monkey King Bang: A Unified Scientific Multimodal Foundation Model](https://arxiv.org/abs/2607.20557) | text, image, molecule, protein, DNA or RNA, climate grid, CT, MRI, OCT, X-ray, fundus or skin image, endoscopy video, pathology slide, ultrasound → text, molecule, DNA or RNA, climate grid | Connector |  | [Code](https://github.com/Shanghai-Academy-of-AI-For-Science/MKB) · [Page](https://huggingface.co/sais-org/MKB) |
| 2026&#8209;06 | **BioMatrix**<br>[BioMatrix: Towards a Comprehensive Biological Foundation Model Spanning the Modality Matrix of Sequences, Structures, and Language](https://arxiv.org/abs/2606.22138) | text, molecule, protein → text, molecule, protein | Joint |  | [Code](https://github.com/QizhiPei/BioMatrix) |
| 2026&#8209;05 | **SeisModal**<br>[MULTISEISMO: A Multimodal Seismic Dataset and Model for Cross-Modal Seismic Understanding](https://arxiv.org/abs/2605.26320) | text, image, seismogram → text | Connector |  |  |
| 2025&#8209;10 | **AION-1**<br>[AION-1: Omnimodal Foundation Model for Astronomical Sciences](https://arxiv.org/abs/2510.17960) | telescope image, stellar spectrum, table → stellar spectrum<br><sub>shown only, out: telescope image, table</sub> | Joint | NeurIPS 2025 | [Code](https://github.com/PolymathicAI/AION) |
| 2025&#8209;08 | **Intern-S1**<br>[Intern-S1: A Scientific Multimodal Foundation Model](https://arxiv.org/abs/2508.15763) | text, image, molecule, protein, microscopy → text, molecule<br><sub>shown only, in: video, time series</sub> | Joint |  | [Code](https://github.com/InternLM/Intern-S1) · [Page](https://chat.intern-ai.org.cn/) |
| 2025&#8209;05 | **cadrille**<br>[cadrille: Multi-modal CAD Reconstruction with Reinforcement Learning](https://arxiv.org/abs/2505.22914) | text, image, point cloud → CAD | Connector | ICLR 2026 | [Code](https://github.com/col14m/cadrille) |
| 2025&#8209;04 | **TxGemma**<br>[TxGemma: Efficient and Agentic LLMs for Therapeutics](https://arxiv.org/abs/2504.06196) | text, molecule, protein, DNA or RNA → text, molecule | Connector |  | [Code](https://github.com/google-gemini/gemma-cookbook) |
| 2025&#8209;03 | **UniGenX**<br>[UniGenX: a unified generative foundation model that couples sequence, structure and function to accelerate scientific design across proteins, molecules and materials](https://arxiv.org/abs/2503.06687) | molecule, protein, crystal, text → molecule, protein, crystal | Joint |  |  |
| 2025&#8209;02 | **NatureLM**<br>[Nature Language Model: Deciphering the Language of Nature for Scientific Discovery](https://arxiv.org/abs/2502.07527) | text, molecule, protein, DNA or RNA, crystal → text, molecule, protein, DNA or RNA, crystal | Joint |  | [Code](https://github.com/microsoft/SFM) |
| 2024&#8209;11 | **AstroM3**<br>[AstroM3: A self-supervised multimodal model for astronomy](https://arxiv.org/abs/2411.08842) | light curve, stellar spectrum, table → labels or embeddings | Alignment |  |  |
| 2024&#8209;10 | **MAMMAL**<br>[MAMMAL: Molecular Aligned Multi-Modal Architecture and Language](https://arxiv.org/abs/2410.22367) | protein, molecule, single-cell data → protein<br><sub>shown only, in: text; out: molecule</sub> | Joint | npj drug discovery | [Code](https://github.com/BiomedSciAI/biomed-multi-alignment) · [Page](https://huggingface.co/ibm/biomed.omics.bl.sm.ma-ted-458m) |
| 2024&#8209;10 | **InstructBioMol**<br>[Advancing biomolecular understanding and design following human instructions](https://arxiv.org/abs/2410.07919) | text, molecule, protein → text, molecule, protein | Connector | Nature Machine Intelligence | [Code](https://github.com/HICAI-ZJU/InstructBioMol) |
| 2024&#8209;09 | **ChemDFM-X**<br>[ChemDFM-X: Towards Large Multimodal Model for Chemistry](https://arxiv.org/abs/2409.13194) | text, molecule, image, mass spectrum, spectrum, chemical reaction → text, molecule | Connector | Science China Information Sciences | [Code](https://github.com/OpenDFM/ChemDFM-X) |
| 2024&#8209;08 | **ProteinGPT**<br>[ProteinGPT: Multimodal LLM for Protein Property Prediction and Structure Understanding](https://arxiv.org/abs/2408.11363) | protein, protein structure, text → text | Connector | ICLR 2025 | [Code](https://github.com/OviaLabs/ProteinGPT) |
| 2024&#8209;08 | **ChemVLM**<br>[ChemVLM: Exploring the Power of Multimodal Large Language Models in Chemistry Area](https://arxiv.org/abs/2408.07246) | image, text, molecule → text, molecule | Connector | AAAI | [Code](https://github.com/lijunxian111/ChemVlm) · [Page](https://huggingface.co/AI4Chem/ChemVLM-26B) |
| 2024&#8209;06 | **Tx-LLM**<br>[Tx-LLM: A Large Language Model for Therapeutics](https://arxiv.org/abs/2406.06316) | text, molecule, protein, DNA or RNA → text, molecule | Connector |  |  |
| 2024&#8209;06 | **ESM3**<br>[Simulating 500 million years of evolution with a language model](https://doi.org/10.1126/science.ads0018) | protein, protein structure, text → protein, protein structure | Joint | Science 2025 | [Code](https://github.com/evolutionaryscale/esm) |
| 2024&#8209;04 | **ChatNT**<br>[A multimodal conversational agent for DNA, RNA and protein tasks](https://doi.org/10.1038/s42256-025-01047-1) | DNA or RNA, protein, text → text | Connector | Nature Machine Intelligence 2025 | [Code](https://github.com/instadeepai/nucleotide-transformer) |
| 2024&#8209;03 | **MolBind**<br>[MolBind: Multimodal Alignment of Language, Molecules, and Proteins](https://arxiv.org/abs/2403.08167) | text, molecule, protein → labels or embeddings | Alignment |  |  |
| 2024&#8209;02 | **BioT5+**<br>[BioT5+: Towards Generalized Biological Understanding with IUPAC Integration and Multi-task Tuning](https://arxiv.org/abs/2402.17810) | text, molecule, protein, chemical reaction → text, molecule<br><sub>shown only, out: protein</sub> | Joint | ACL Findings 2024 | [Code](https://github.com/QizhiPei/BioT5) |
| 2023&#8209;11 | **nach0**<br>[nach0: Multimodal Natural and Chemical Languages Foundation Model](https://arxiv.org/abs/2311.12410) | text, molecule, chemical reaction → text, molecule, chemical reaction | Joint | Chemical Science | [Code](https://github.com/insilicomedicine/nach0) · [Page](https://huggingface.co/insilicomedicine/nach0_base) |
| 2023&#8209;11 | **MultiMat**<br>[Multimodal Foundation Models for Material Property Prediction and Discovery](https://arxiv.org/abs/2312.00111) | crystal, density of states, charge density → labels or embeddings<br><sub>shown only, in: text</sub> | Alignment | Newton | [Code](https://github.com/vmoro1/multimat) |
| 2023&#8209;10 | **BioT5**<br>[BioT5: Enriching Cross-modal Integration in Biology with Chemical Knowledge and Natural Language Associations](https://arxiv.org/abs/2310.07276) | text, molecule, protein → text, molecule | Joint | EMNLP 2023 | [Code](https://github.com/QizhiPei/BioT5) |
| 2023&#8209;10 | **BioBridge**<br>[BioBridge: Bridging Biomedical Foundation Models via Knowledge Graphs](https://arxiv.org/abs/2310.03320) | protein, molecule, text → labels or embeddings<br><sub>shown only, in: knowledge graph</sub> | Alignment | ICLR 2024 | [Code](https://github.com/ryanwangzf/biobridge) |
| 2023&#8209;08 | **GIT-Mol**<br>[GIT-Mol: A Multi-modal Large Language Model for Molecular Science with Graph, Image, and Text](https://arxiv.org/abs/2308.06911) | molecule, image, text → text, molecule | Connector | Comput. Biol. Med. 2024 | [Code](https://github.com/LingQiong-AI-Lab/GIT-Mol) |
| 2023&#8209;08 | **BioMedGPT (Luo et al.)**<br>[BioMedGPT: Open Multimodal Generative Pre-trained Transformer for BioMedicine](https://arxiv.org/abs/2308.09442) | text, molecule, protein → text | Connector |  | [Code](https://github.com/PharMolix/OpenBioMed) |
| 2023&#8209;07 | **Prot2Text**<br>[Prot2Text: Multimodal Protein's Function Generation with GNNs and Transformers](https://arxiv.org/abs/2307.14367) | protein, protein structure, text → text | Connector | AAAI 2024 | [Code](https://github.com/hadi-abdine/Prot2Text) |
| 2023&#8209;06 | **MolFM**<br>[MolFM: A Multimodal Molecular Foundation Model](https://arxiv.org/abs/2307.09484) | molecule, text, knowledge graph → text, molecule | Joint |  | [Code](https://github.com/PharMolix/OpenBioMed) |
| 2023&#8209;01 | **Text+Chem T5**<br>[Unifying Molecular and Textual Representations via Multi-task Language Modelling](https://arxiv.org/abs/2301.12586) | text, molecule, chemical reaction → text, molecule, chemical reaction | Connector | ICML 2023 | [Code](https://github.com/gt4sd/multitask_text_and_chemistry_t5) |
| 2022&#8209;11 | **Galactica**<br>[Galactica: A Large Language Model for Science](https://arxiv.org/abs/2211.09085) | text, formula, molecule, protein → text, formula<br><sub>shown only, in: code; out: code, molecule</sub> | Joint |  | [Code](https://github.com/paperswithcode/galai) |

<!-- END models:domain:science -->

#### Body and ambient sensing

<!-- BEGIN models:domain:sensing -->

| Date | Model | Input → output | Integration | Venue | Links |
|:--|:--|:--|:--|:--|:--|
| 2026&#8209;12 | **Universal Brain Model**<br>[Universal Brain Model: scaling a single architecture across recording devices](https://arxiv.org/abs/2612.34411) | EEG, MEG, intracranial signal, fMRI, fNIRS → labels or embeddings | Joint |  | [Code](https://github.com/facebookresearch/universal-brain) |
| 2026&#8209;11 | **OmniSenMo**<br>[OmniSenMo: A Unified Multisensory Language Model for Generalizable Human Motion Estimation, Understanding, and Prediction](https://arxiv.org/abs/2611.30176) | text, video, depth, LiDAR, mmWave radar, WiFi → text, body motion | Connector |  | [Page](https://ch3ngguo.github.io/omnisenmo/) |
| 2026&#8209;09 | **SleepFM-2**<br>[Learning transferable human physiology from two million hours of sleep with SleepFM-2](https://arxiv.org/abs/2609.06849) | EEG, ECG, EMG, other physiological signal, IMU, wearable signal → labels or embeddings | Joint |  |  |
| 2026&#8209;07 | **Omni-Sleep**<br>[Omni-Sleep: A Sleep Foundation Model via Hierarchical Contrastive Learning of CNS-ANS Dynamics](https://arxiv.org/abs/2607.07720) | EEG, ECG, other physiological signal, EMG → labels or embeddings | Alignment | MICCAI | [Code](https://github.com/AutoBrain-sleep/OmniSleep) |
| 2026&#8209;06 | **BrainJanus**<br>[BrainJanus: A Unified Model for Understanding and Generation across Brain, Vision, and Language](https://arxiv.org/abs/2606.30319) | fMRI, image, text → text, image, fMRI | Connector | ICML 2026 | [Code](https://github.com/HaitaoWuTJU/BrainJanus) |
| 2026&#8209;04 | **AromaGen**<br>[AromaGen: Interactive Generation of Rich Olfactory Experiences with Multimodal Language Models](https://arxiv.org/abs/2604.01650) | text, speech → odor mixture<br><sub>shown only, in: image</sub> | Tools |  |  |
| 2026&#8209;02 | **SleepLM**<br>[SleepLM: Natural-Language Intelligence for Human Sleep](https://arxiv.org/abs/2602.23605) | EEG, ECG, EMG, other physiological signal, text → text | Alignment | ICML 2026 | [Code](https://github.com/yang-ai-lab/SleepLM) · [Page](https://yang-ai-lab.github.io/SleepLM) |
| 2026&#8209;02 | **sleep2vec**<br>[sleep2vec: Unified Cross-Modal Alignment for Heterogeneous Nocturnal Biosignals](https://arxiv.org/abs/2602.13857) | EEG, ECG, EMG, other physiological signal → labels or embeddings | Alignment | ICLR |  |
| 2026&#8209;02 | **NOBEL**<br>[One Brain, Omni Modalities: Towards Unified Non-Invasive Brain Decoding with Large Language Models](https://arxiv.org/abs/2602.21522) | text, EEG, MEG, fMRI, image, video → text<br><sub>shown only, in: sound</sub> | Connector |  |  |
| 2026&#8209;02 | **Brain-OF**<br>[Brain-OF: An Omnifunctional Foundation Model for fMRI, EEG and MEG](https://arxiv.org/abs/2602.23410) | fMRI, EEG, MEG → labels or embeddings | Joint | NeurIPS 2026 | [Page](https://hanningguo.github.io/BrainOF) |
| 2025&#8209;07 | **TRIBE**<br>[TRIBE: TRImodal Brain Encoder for whole-brain fMRI response prediction](https://arxiv.org/abs/2507.22229) | video, sound, text → fMRI | Joint |  | [Code](https://github.com/facebookresearch/algonauts-2025) |
| 2025&#8209;06 | **SensorLM**<br>[SensorLM: Learning the Language of Wearable Sensors](https://arxiv.org/abs/2506.09108) | wearable signal, IMU, other physiological signal, text → text | Alignment | NeurIPS 2025 |  |
| 2025&#8209;06 | **PhysioWave**<br>[PhysioWave: A Multi-Scale Wavelet-Transformer for Physiological Signal Representation](https://arxiv.org/abs/2506.10351) | ECG, EMG, EEG, wearable signal → labels or embeddings | Other | NeurIPS 2025 | [Code](https://github.com/ForeverBlue816/PhysioWave) |
| 2025&#8209;06 | **LSM-2**<br>[LSM-2: Learning from Incomplete Wearable Sensor Data](https://arxiv.org/abs/2506.05321) | wearable signal, IMU, other physiological signal → labels or embeddings | Joint |  |  |
| 2025&#8209;05 | **HoloLLM**<br>[HoloLLM: Multisensory Foundation Model for Language-Grounded Human Sensing and Reasoning](https://arxiv.org/abs/2505.17645) | text, video, depth, LiDAR, mmWave radar, WiFi, RFID, near infrared, sound, ultra-wideband → text | Connector | NeurIPS 2025 | [Code](https://github.com/NTUMARS/HoloLLM) |
| 2025&#8209;04 | **PhysioOmni**<br>[Towards Robust Multimodal Physiological Foundation Models: Handling Arbitrary Missing Modalities](https://arxiv.org/abs/2504.19596) | EEG, ECG, EMG, other physiological signal → labels or embeddings | Joint |  | [Code](https://github.com/935963004/PhysioOmni) |
| 2024&#8209;12 | **NormWear**<br>[Toward Foundation Model for Multivariate Wearable Sensing of Physiological Signals](https://arxiv.org/abs/2412.09758) | text, wearable signal, ECG, EEG, other physiological signal, IMU, EMG, heart and lung sound → labels or embeddings | Joint | ACM Trans. Comput. Heal. 2026 | [Code](https://github.com/Mobile-Sensing-and-UbiComp-Laboratory/NormWear) |
| 2024&#8209;11 | **wav2sleep**<br>[wav2sleep: A Unified Multi-Modal Approach to Sleep Stage Classification from Physiological Signals](https://arxiv.org/abs/2411.04644) | ECG, wearable signal, other physiological signal → labels or embeddings | Joint | ML4H@NeurIPS | [Code](https://github.com/joncarter1/wav2sleep) |
| 2024&#8209;11 | **MMBind**<br>[MMBind: Unleashing the Potential of Distributed and Heterogeneous Data for Multimodal Learning in IoT](https://arxiv.org/abs/2411.12126) | IMU, body motion, depth, mmWave radar, WiFi, image → labels or embeddings<br><sub>shown only, in: sound</sub> | Alignment | SenSys | [Code](https://github.com/nesl/multimodal-bind) |
| 2024&#8209;10 | **X-Fi**<br>[X-Fi: A Modality-Invariant Foundation Model for Multimodal Human Sensing](https://arxiv.org/abs/2410.10167) | image, depth, LiDAR, mmWave radar, WiFi, RFID → body motion | Joint | ICLR 2025 | [Code](https://github.com/NTUMARS/X-Fi) |
| 2024&#8209;10 | **LSM**<br>[Scaling Wearable Foundation Models](https://arxiv.org/abs/2410.13638) | wearable signal, IMU, other physiological signal → wearable signal, IMU, other physiological signal | Joint | ICLR |  |
| 2024&#8209;08 | **Brant-X**<br>[Brant-X: A Unified Physiological Signal Alignment Framework](https://arxiv.org/abs/2409.00122) | EEG, ECG, EMG, other physiological signal → labels or embeddings | Alignment | KDD 2024 | [Code](https://github.com/zjunet/Brant-X) |
| 2024&#8209;07 | **NeuroBind**<br>[NeuroBind: Towards Unified Multimodal Representations for Neural Signals](https://arxiv.org/abs/2407.14020) | text, EEG, fMRI, intracranial signal → text, image<br><sub>shown only, in: image</sub> | Alignment |  |  |
| 2024&#8209;07 | **IoT-LM**<br>[IoT-LM: Large Multisensory Language Models for the Internet of Things](https://arxiv.org/abs/2407.09801) | text, image, video, sound, IMU, GPS track, depth, gaze, body motion, LiDAR, capacitance → text<br><sub>shown only, in: thermal</sub> | Connector |  | [Code](https://github.com/Multi-IoT/MultiIoT) |
| 2024&#8209;07 | **Babel**<br>[Babel: A Scalable Pre-trained Model for Multi-Modal Sensing via Expandable Modality Alignment](https://arxiv.org/abs/2407.17777) | video, body motion, IMU, LiDAR, mmWave radar, WiFi → labels or embeddings<br><sub>shown only, in: depth, text</sub> | Alignment | SenSys 2025 |  |
| 2024&#8209;05 | **SleepFM**<br>[SleepFM: Multi-modal Representation Learning for Sleep Across Brain Activity, ECG and Respiratory Signals](https://arxiv.org/abs/2405.17766) | EEG, ECG, other physiological signal → labels or embeddings<br><sub>shown only, in: EMG</sub> | Alignment | ICML 2024 | [Code](https://github.com/rthapa84/sleepfm-codebase) |
| 2024&#8209;04 | **UMBRAE**<br>[UMBRAE: Unified Multimodal Brain Decoding](https://arxiv.org/abs/2404.07202) | fMRI, text → text, image<br><sub>shown only, in: image</sub> | Connector | ECCV 2024 | [Page](https://weihaox.github.io/UMBRAE) |
| 2024&#8209;03 | **MindEye2**<br>[MindEye2: Shared-Subject Models Enable fMRI-To-Image With 1 Hour of Data](https://arxiv.org/abs/2403.11207) | fMRI → image, text | Connector | ICML 2024 | [Code](https://github.com/MedARC-AI/MindEyeV2) |
| 2023&#8209;11 | **TENT**<br>[TENT: Connect Language Models with IoT Sensors for Zero-Shot Activity Recognition](https://arxiv.org/abs/2311.08245) | text, video, LiDAR, mmWave radar → labels or embeddings | Alignment | TMC |  |
| 2023&#8209;05 | **BIOT**<br>[BIOT: Cross-data Biosignal Learning in the Wild](https://arxiv.org/abs/2305.10351) | EEG, ECG, IMU → labels or embeddings | Joint |  | [Code](https://github.com/ycq091044/BIOT) |

<!-- END models:domain:sensing -->

### Agentic systems

A language model that reaches other modalities through tools, programs or other models.

#### Model coordination

Several models or agents share the work.

<!-- BEGIN models:agentic:coordination -->

| Date | Model | Input → output | Venue | Links |
|:--|:--|:--|:--|:--|
| 2026&#8209;05 | **AOP-Agent**<br>[Agentic Active Omni-Modal Perception for Multi-Hop Audio-Visual Reasoning](https://arxiv.org/abs/2605.28192) | text, video, sound → text |  |  |
| 2025&#8209;11 | **Agent-Omni**<br>[Agent-Omni: Test-Time Multimodal Reasoning via Model Coordination for Understanding Anything](https://arxiv.org/abs/2511.02834) | text, image, sound, video, speech → text<br><sub>shown only, in: music</sub> |  | [Code](https://github.com/huawei-lin/Agent-Omni) |
| 2025&#8209;10 | **AudioToolAgent**<br>[AudioToolAgent: An Agentic Framework for Audio-Language Models](https://arxiv.org/abs/2510.02995) | text, sound, speech, music → text |  | [Code](https://github.com/GLJS/AudioToolAgent) |
| 2025&#8209;08 | **MAGUS**<br>[A Unified Multi-Agent Framework for Universal Multimodal Understanding and Generation](https://arxiv.org/abs/2508.10494) | text, image, sound, video, speech, music → text, image, sound, video<br><sub>shown only, out: speech, music</sub> |  |  |
| 2025&#8209;06 | **MAM**<br>[MAM: Modular Multi-Agent Framework for Multi-Modal Medical Diagnosis via Role-Specialized Collaboration](https://arxiv.org/abs/2506.19835) | text, X-ray, CT, MRI, pathology slide, heart and lung sound, sound, video → text | ACL Findings 2025 | [Code](https://github.com/yczhou001/MAM) |
| 2025&#8209;05 | **OWL**<br>[OWL: Optimized Workforce Learning for General Multi-Agent Assistance in Real-World Task Automation](https://arxiv.org/abs/2505.23885) | text, web or GUI, document → text, code, GUI action<br><sub>shown only, in: image, sound, video, table</sub> | NeurIPS 2025 | [Code](https://github.com/camel-ai/owl) |
| 2025&#8209;05 | **Daily-Omni Agent**<br>[Daily-Omni: Towards Audio-Visual Reasoning with Temporal Alignment across Modalities](https://arxiv.org/abs/2505.17862) | text, video, sound, speech → text |  | [Code](https://github.com/Lliar-liar/Daily-Omni) |
| 2025&#8209;05 | **AudioGenie**<br>[AudioGenie: A Training-Free Multi-Agent Framework for Diverse Multimodality-to-Multiaudio Generation](https://arxiv.org/abs/2505.22053) | text, image, video → sound, speech, music | ACM MM | [Page](https://audiogenie.github.io/) |
| 2024&#8209;11 | **Magentic-One**<br>[Magentic-One: A Generalist Multi-Agent System for Solving Complex Tasks](https://arxiv.org/abs/2411.04468) | text, image, document, table, web or GUI → text, code, GUI action<br><sub>shown only, in: speech, video</sub> |  | [Code](https://github.com/microsoft/autogen) · [Page](https://aka.ms/magentic-one) |
| 2024&#8209;04 | **MMAC-Copilot**<br>[MMAC-Copilot: Multi-modal Agent Collaboration Operating Copilot](https://arxiv.org/abs/2404.18074) | text, image, web or GUI → text, GUI action<br><sub>shown only, in: video; out: code</sub> |  |  |
| 2023&#8209;06 | **REFLECT**<br>[REFLECT: Summarizing Robot Experiences for Failure Explanation and Correction](https://arxiv.org/abs/2306.15724) | text, RGB-D, sound, robot state → text | CoRL 2023 | [Code](https://github.com/real-stanford/reflect) · [Page](https://robot-reflect.github.io/) |
| 2022&#8209;04 | **Socratic Models**<br>[Socratic Models: Composing Zero-Shot Multimodal Reasoning with Language](https://arxiv.org/abs/2204.00598) | text, image, video, speech → text<br><sub>shown only, in: sound; out: device control</sub> | ICLR | [Page](https://socraticmodels.github.io/) |

<!-- END models:agentic:coordination -->

#### Tool calling

The language model calls prepared tools.

<!-- BEGIN models:agentic:tools -->

| Date | Model | Input → output | Venue | Links |
|:--|:--|:--|:--|:--|
| 2026&#8209;12 | **PhysGuide**<br>[PhysGuide: Steering Robotic Actions through Active Physical Perception](https://arxiv.org/abs/2612.13239) | text, image, touch, robot state → device control<br><sub>shown only, out: text</sub> |  |  |
| 2026&#8209;10 | **Two-tool omni agent (toolset pruning)**<br>[Efficient Agentic Audio-Visual Question Answering through Toolset Pruning and Modality Consolidation](https://arxiv.org/abs/2610.38960) | text, video, sound → text |  |  |
| 2026&#8209;09 | **Omni-IO Skills**<br>[Omni-IO Skills: Harnessing Your Agent Omni-Native](https://arxiv.org/abs/2609.31847) | text, image, sound, video, document → text, image, sound, video, document, 3D mesh, code<br><sub>shown only, in: code, 3D mesh</sub> |  | [Code](https://github.com/Omni-Verses/Omni-IO-Skill) |
| 2026&#8209;05 | **ToolMol**<br>[ToolMol: Evolutionary Agentic Framework for Multi-objective Drug Discovery](https://arxiv.org/abs/2605.12784) | text, molecule, protein → molecule<br><sub>shown only, out: text</sub> |  |  |
| 2026&#8209;01 | **MultiMedia-Agent**<br>[A Versatile Multimodal Agent for Multimedia Content Generation](https://arxiv.org/abs/2601.03250) | text, image, video, sound → text, video, sound, image<br><sub>shown only, out: music, speech</sub> |  |  |
| 2025&#8209;12 | **OmniAgent**<br>[Active Perception Agent for Omnimodal Audio-Video Understanding](https://arxiv.org/abs/2512.23646) | text, video, sound, speech → text |  | [Page](https://kd-tao.github.io/OmniAgent/) |
| 2025&#8209;10 | **Audio-Maestro**<br>[Audio-Maestro: Enhancing Large Audio-Language Models with Tool-Augmented Reasoning](https://arxiv.org/abs/2510.11454) | text, sound, speech, music → text |  | [Code](https://github.com/gary920209/Audio-Maestro) |
| 2025&#8209;09 | **Earth-Agent**<br>[Earth-Agent: Unlocking the Full Landscape of Earth Observation with Agents](https://arxiv.org/abs/2509.23141) | text, image, multispectral, thermal → text<br><sub>shown only, in: SAR, hyperspectral</sub> | ICLR 2026 | [Code](https://github.com/opendatalab/Earth-Agent) |
| 2025&#8209;08 | **M3-Agent** ⚡<br>[Seeing, Listening, Remembering, and Reasoning: A Multimodal Agent with Long-Term Memory](https://arxiv.org/abs/2508.09736) | text, video, sound, speech → text | ICLR 2026 | [Code](https://github.com/bytedance-seed/m3-agent) · [Page](https://m3-agent.github.io/) |
| 2025&#8209;05 | **ThinkGeo agents**<br>[ThinkGeo: Evaluating Tool-Augmented Agents for Remote Sensing Tasks](https://arxiv.org/abs/2505.23752) | text, image, SAR → text |  | [Code](https://github.com/mbzuai-oryx/ThinkGeo) |
| 2025&#8209;05 | **Generative Muscle Stimulation**<br>[Generative Muscle Stimulation: Providing Users with Physical Assistance by Constraining Multimodal-AI with Embodied Knowledge](https://arxiv.org/abs/2505.10648) | text, image, body motion → muscle stimulation<br><sub>shown only, in: speech, GPS track; out: speech</sub> | CHI 2026 |  |
| 2025&#8209;05 | **ContextAgent**<br>[ContextAgent: Context-Aware Proactive LLM Agents with Open-World Sensory Perceptions](https://arxiv.org/abs/2505.14668) | text, video, speech → text<br><sub>shown only, in: sound</sub> | NeurIPS 2025 | [Code](https://github.com/openaiotlab/ContextAgent) |
| 2025&#8209;03 | **MM-StoryAgent**<br>[MM-StoryAgent: Immersive Narrated Storybook Video Generation with a Multi-Agent Paradigm across Text, Image and Audio](https://arxiv.org/abs/2503.05242) | text → text, image, music, sound, video<br><sub>shown only, out: speech</sub> |  | [Code](https://github.com/x-plug/mm_storyagent) |
| 2025&#8209;03 | **MedAgent-Pro**<br>[MedAgent-Pro: Towards Evidence-based Multi-modal Medical Diagnosis via Reasoning Agentic Workflow](https://arxiv.org/abs/2503.18968) | text, fundus or skin image, ultrasound, X-ray, CT, MRI, microscopy → text | ICLR 2026 | [Code](https://github.com/jinlab-imvr/MedAgent-Pro) |
| 2025&#8209;02 | **OctoTools**<br>[OctoTools: An Agentic Framework with Extensible Tools for Complex Reasoning](https://arxiv.org/abs/2502.11271) | text, image, pathology slide, X-ray, CT, MRI → text<br><sub>shown only, in: table; out: code</sub> | ACL 2026 | [Code](https://github.com/octotools/octotools) · [Page](https://octotools.github.io/) |
| 2024&#8209;10 | **Audio-Agent**<br>[Audio-Agent: Leveraging LLMs For Audio Generation, Editing and Composition](https://arxiv.org/abs/2410.03335) | text, video → sound |  |  |
| 2024&#8209;06 | **RS-Agent**<br>[RS-Agent: Automating Remote Sensing Tasks through Intelligent Agent](https://arxiv.org/abs/2406.07089) | text, image, SAR → text, image | Science China Information Sciences | [Code](https://github.com/IntelliSensing/RS-Agent) |
| 2024&#8209;06 | **OmAgent**<br>[OmAgent: A Multi-modal Agent Framework for Complex Video Understanding with Task Divide-and-Conquer](https://arxiv.org/abs/2406.16620) | text, video, speech → text, code<br><sub>shown only, in: image</sub> | EMNLP 2024 | [Code](https://github.com/om-ai-lab/OmAgent) |
| 2024&#8209;05 | **MMCTAgent**<br>[MMCTAgent: Multi-modal Critical Thinking Agent Framework for Complex Visual Reasoning](https://arxiv.org/abs/2405.18358) | text, image, video, speech → text |  |  |
| 2024&#8209;04 | **GeoLLM-Engine**<br>[GeoLLM-Engine: A Realistic Environment for Building Geospatial Copilots](https://arxiv.org/abs/2404.15500) | text, image, map vector → text, image<br><sub>shown only, in: SAR</sub> | CVPR Workshop 2024 |  |
| 2024&#8209;01 | **DoraemonGPT**<br>[DoraemonGPT: Toward Understanding Dynamic Scenes with Large Language Models (Exemplified as A Video Agent)](https://arxiv.org/abs/2401.08392) | text, video → text<br><sub>shown only, in: speech; out: video</sub> | ICML 2024 | [Code](https://github.com/z-x-yang/DoraemonGPT) |
| 2023&#8209;10 | **MusicAgent**<br>[MusicAgent: An AI Agent for Music Understanding and Generation with Large Language Models](https://arxiv.org/abs/2310.11954) | <sub>shown only, in: text, music, sheet music, sound; out: text, music, sheet music, sound</sub> | EMNLP 2023 | [Code](https://github.com/microsoft/muzic) |
| 2023&#8209;10 | **MM-VID** ⚡<br>[MM-VID: Advancing Video Understanding with GPT-4V(ision)](https://arxiv.org/abs/2310.19773) | text, video, speech → text<br><sub>shown only, out: speech</sub> |  | [Page](https://multimodal-vid.github.io/) |
| 2023&#8209;10 | **ControlLLM**<br>[ControlLLM: Augment Language Models with Tools by Searching on Graphs](https://arxiv.org/abs/2310.17796) | text, image → text, image<br><sub>shown only, in: video, sound; out: video, sound</sub> | ECCV 2024 | [Code](https://github.com/OpenGVLab/ControlLLM) |
| 2023&#8209;06 | **AssistGPT**<br>[AssistGPT: A General Multi-modal Assistant that can Plan, Execute, Inspect, and Learn](https://arxiv.org/abs/2306.08640) | text, image, video → text<br><sub>shown only, in: speech, sound</sub> |  | [Page](https://showlab.github.io/assistgpt/) |
| 2023&#8209;05 | **InternGPT**<br>[InternGPT: Solving Vision-Centric Tasks by Interacting with ChatGPT Beyond Language](https://arxiv.org/abs/2305.05662) | text, image, pointing → image<br><sub>shown only, in: video; out: text, video</sub> |  | [Code](https://github.com/OpenGVLab/InternGPT) |
| 2023&#8209;04 | **ChemCrow**<br>[ChemCrow: Augmenting large-language models with chemistry tools](https://arxiv.org/abs/2304.05376) | text, molecule, chemical reaction → text, molecule, chemical reaction, device control | Nature Machine Intelligence 2024 | [Code](https://github.com/ur-whitelab/chemcrow-public) |
| 2023&#8209;04 | **ChatVideo**<br>[ChatVideo: A Tracklet-centric Multimodal and Versatile Video Understanding System](https://arxiv.org/abs/2304.14407) | <sub>shown only, in: text, video, sound, speech; out: text</sub> |  |  |
| 2023&#8209;04 | **Chameleon (plug-and-play)**<br>[Chameleon: Plug-and-Play Compositional Reasoning with Large Language Models](https://arxiv.org/abs/2304.09842) | text, image, table → text, code | NeurIPS 2023 | [Page](https://chameleon-llm.github.io) |
| 2023&#8209;04 | **AudioGPT**<br>[AudioGPT: Understanding and Generating Speech, Music, Sound, and Talking Head](https://arxiv.org/abs/2304.12995) | <sub>shown only, in: text, speech, sound, music, image, sheet music; out: text, speech, sound, music, video</sub> | AAAI | [Code](https://github.com/AIGC-Audio/AudioGPT) |
| 2023&#8209;03 | **Visual ChatGPT**<br>[Visual ChatGPT: Talking, Drawing and Editing with Visual Foundation Models](https://arxiv.org/abs/2303.04671) | <sub>shown only, in: text, image, depth, sketch and strokes; out: text, image, depth, sketch and strokes</sub> |  | [Code](https://github.com/chenfei-wu/TaskMatrix) |
| 2023&#8209;03 | **TaskMatrix.AI**<br>[TaskMatrix.AI: Completing Tasks by Connecting Foundation Models with Millions of APIs](https://arxiv.org/abs/2303.16434) | <sub>shown only, in: text, image, speech, video, music; out: text, image, layout, slides and office files, GUI action, speech, device control</sub> | Intelligent Computing | [Code](https://github.com/chenfei-wu/TaskMatrix) |
| 2023&#8209;03 | **MM-REACT**<br>[MM-REACT: Prompting ChatGPT for Multimodal Reasoning and Action](https://arxiv.org/abs/2303.11381) | <sub>shown only, in: text, image, video; out: text</sub> |  | [Code](https://github.com/microsoft/MM-REACT) · [Page](https://multimodal-react.github.io/) |
| 2023&#8209;03 | **Matcha (Chat with the Environment)**<br>[Chat with the Environment: Interactive Multimodal Perception Using Large Language Models](https://arxiv.org/abs/2303.08268) | text, image, sound, force → text, device control | IROS 2023 | [Code](https://github.com/xf-zhao/Matcha-agent) · [Page](https://matcha-agent.github.io) |
| 2023&#8209;03 | **HuggingGPT**<br>[HuggingGPT: Solving AI Tasks with ChatGPT and its Friends in Hugging Face](https://arxiv.org/abs/2303.17580) | text, image → text, image, speech<br><sub>shown only, in: speech, sound, video, table, document; out: sound, video</sub> | NeurIPS 2023 | [Code](https://github.com/microsoft/JARVIS) |

<!-- END models:agentic:tools -->

#### Code execution

The language model writes and runs programs.

<!-- BEGIN models:agentic:code -->

| Date | Model | Input → output | Venue | Links |
|:--|:--|:--|:--|:--|
| 2026&#8209;12 | **TouchMem**<br>[TouchMem: Improving Embodied Coding Agents with Tactile Memory](https://arxiv.org/abs/2612.01109) | text, RGB-D, touch, robot state → code, device control<br><sub>shown only, in: force</sub> |  |  |
| 2026&#8209;12 | **ToaSt** ⚡<br>[ToaSt: Touch as a State for Agentic Robot Manipulation](https://arxiv.org/abs/2612.10533) | text, image, touch, robot state → code, device control |  | [Page](https://jaewony-agilab.github.io/ToaSt/) |
| 2026&#8209;12 | **OmniSyntax**<br>[OmniSyntax: Code as a Unified Multimodal Representation for Agents](https://arxiv.org/abs/2612.15424) | text, image, video, sound, table, robot state, 3D scan → text, code<br><sub>shown only, out: device control</sub> |  | [Page](https://banyuanhao.github.io/OmniSyntax-Page/) |
| 2026&#8209;12 | **Omni-Agent**<br>[Omni-Agent: Harnessing Agents for Any Modality](https://arxiv.org/abs/2612.35524) | text, image, sound, video → text<br><sub>shown only, in: CT, MRI, other physiological signal, seismogram, point cloud, speech, ECG, EEG, 3D mesh, multispectral, vibration, weather radar</sub> |  | [Code](https://github.com/Omni-Verses/Omni-Agent) · [Page](https://omni-verses.github.io/Omni-Agent) |
| 2026&#8209;11 | **OmniHarness-RSI**<br>[OmniHarness-RSI: Modality-Aware Harness Evolution for Omnimodal Understanding](https://arxiv.org/abs/2611.32951) | text, video, sound, speech → text, code |  |  |
| 2026&#8209;08 | **OmniScientist**<br>[OmniScientist: An Omni-Modal Omni-Discipline AI Scientist](https://arxiv.org/abs/2608.13558) | - → text, document<br><sub>shown only, in: text, image, sound, video, table, formula, knowledge graph, seismogram, X-ray, pathology slide, telescope image, point cloud, spectrum, gravitational-wave strain, CT, heart and lung sound, polysomnography, DNA or RNA, hyperspectral, animal sound, GPS track, 3D mesh, LiDAR, simulation field, electron microscopy, trajectory; out: code, chart with data</sub> |  | [Code](https://github.com/Omni-Scientist/OmniScientist) · [Page](https://omni-scientist.github.io/) |
| 2026&#8209;05 | **Sandboxed coding agents (Code-X)**<br>[Sandboxed Coding Agents are Competitive Omni-modal Task Solvers](https://arxiv.org/abs/2606.00579) | text, image, video, sound, speech, document → text, code, video<br><sub>shown only, in: table, music, animal sound, point cloud, telescope image; out: sound, image, table</sub> |  | [Code](https://github.com/Dongping-Chen/OmniCoding) |
| 2026&#8209;05 | **NeuroAgent**<br>[NeuroAgent: LLM Agents for Multimodal Neuroimaging Analysis and Research](https://arxiv.org/abs/2605.06584) | text, MRI, fMRI, PET, table → text, code |  |  |
| 2025&#8209;07 | **PyVision**<br>[PyVision: Agentic Vision with Dynamic Tooling](https://arxiv.org/abs/2507.07998) | text, image → text, code, image<br><sub>shown only, in: video</sub> |  | [Code](https://github.com/agents-x-project/PyVision) · [Page](https://agent-x.space/pyvision/) |
| 2025&#8209;05 | **Alita**<br>[Alita: Generalist Agent Enabling Scalable Agentic Reasoning with Minimal Predefinition and Maximal Self-Evolution](https://arxiv.org/abs/2505.20286) | text, image, pathology slide → text, code<br><sub>shown only, in: video, document, sound</sub> |  | [Code](https://github.com/CharlesQ9/Alita) |
| 2024&#8209;10 | **VoxelPrompt**<br>[VoxelPrompt: A Vision Agent for End-to-End Medical Image Analysis](https://arxiv.org/abs/2410.08397) | text, MRI, CT → text, code |  |  |
| 2024&#8209;06 | **PHIA**<br>[Transforming Wearable Data into Personal Health Insights using Large Language Model Agents](https://arxiv.org/abs/2406.06464) | text, wearable signal, table → text, code | Nature Communications 2026 | [Code](https://github.com/yahskapar/personal-health-insights-agent) |
| 2024&#8209;03 | **WavCraft**<br>[WavCraft: Audio Editing and Generation with Large Language Models](https://arxiv.org/abs/2403.09527) | text, sound → sound<br><sub>shown only, in: speech, music; out: speech, music, code</sub> |  | [Code](https://github.com/JinhuaLiang/WavCraft) |
| 2024&#8209;02 | **Data Interpreter**<br>[Data Interpreter: An LLM Agent For Data Science](https://arxiv.org/abs/2402.18679) | text, table, image, web or GUI → text, code, image<br><sub>shown only, out: chart with data</sub> | ACL | [Code](https://github.com/FoundationAgents/MetaGPT) |
| 2023&#8209;07 | **WavJourney**<br>[WavJourney: Compositional Audio Creation with Large Language Models](https://arxiv.org/abs/2307.14335) | text → speech, sound, music, code | TASLP | [Code](https://github.com/Audio-AGI/WavJourney) · [Page](https://audio-agi.github.io/WavJourney_demopage/) |
| 2023&#8209;03 | **ViperGPT**<br>[ViperGPT: Visual Inference via Python Execution for Reasoning](https://arxiv.org/abs/2303.08128) | text, image, video → text, code | ICCV 2023 | [Code](https://github.com/cvlab-columbia/viper) · [Page](https://viper.cs.columbia.edu/) |
| 2022&#8209;09 | **Code as Policies**<br>[Code as Policies: Language Model Programs for Embodied Control](https://arxiv.org/abs/2209.07753) | text → code, device control<br><sub>shown only, in: image, speech; out: speech</sub> | ICRA 2023 | [Code](https://github.com/google-research/google-research/tree/master/code_as_policies) · [Page](https://code-as-policies.github.io) |

<!-- END models:agentic:code -->

#### Trained tool use

The model was trained to use its tools.

<!-- BEGIN models:agentic:trained -->

| Date | Model | Input → output | Venue | Links |
|:--|:--|:--|:--|:--|
| 2026&#8209;12 | **ParaOmniAgent**<br>[ParaOmniAgent: Towards Native Omnimodal Agent with Active Tool Use and Parallel Collaboration](https://arxiv.org/abs/2612.10424) | text, video, sound, image → text |  | [Code](https://github.com/KD-TAO/ParaOmniAgent) · [Page](https://kd-tao.github.io/ParaOmniAgent/) |
| 2026&#8209;07 | **Omni-Decision**<br>[Omni-Decision: Evidence-Ledger Planning for Omni-Modal Agents](https://arxiv.org/abs/2607.11433) | text, image, video, sound, web or GUI → text, code |  | [Code](https://github.com/MBJinX/OmniDecision) · [Page](https://mbjinx.github.io/omnidecision_web/) |
| 2026&#8209;06 | **OmniAgent (active perception)**<br>[Native Active Perception as Reasoning for Omni-Modal Understanding](https://arxiv.org/abs/2606.19341) | text, video, sound → text<br><sub>shown only, in: speech</sub> | ICML 2026 | [Code](https://github.com/harryhsing/omniagent) |
| 2026&#8209;02 | **OmniRAG-Agent**<br>[OmniRAG-Agent: Agentic Omnimodal Reasoning for Low-Resource Long Audio-Video Question Answering](https://arxiv.org/abs/2602.03707) | text, image, sound, video → text |  | [Code](https://github.com/jackefn/OmniRAG-Agent) |
| 2026&#8209;02 | **OmniAtlas**<br>[OmniGAIA: Towards Native Omni-Modal AI Agents](https://arxiv.org/abs/2602.22897) | text, image, video, sound → text, code |  | [Code](https://github.com/RUC-NLPIR/OmniGAIA) |
| 2024&#8209;07 | **MMedAgent**<br>[MMedAgent: Learning to Use Medical Tools with Multi-modal Agent](https://arxiv.org/abs/2407.02483) | text, X-ray, CT, MRI, pathology slide, microscopy → text<br><sub>shown only, in: ultrasound, gross pathology</sub> | EMNLP 2024 | [Code](https://github.com/Wangyixinxin/MMedAgent) |
| 2024&#8209;01 | **MLLM-Tool**<br>[MLLM-Tool: A Multimodal Large Language Model For Tool Agent Learning](https://arxiv.org/abs/2401.10727) | text, image, video, sound → text | WACV 2025 | [Code](https://github.com/Chenyu-Wang567/MLLM-Tool) |
| 2023&#8209;09 | **ModelScope-Agent**<br>[ModelScope-Agent: Building Your Customizable Agent System with Open-source Large Language Models](https://arxiv.org/abs/2309.00986) | text → text<br><sub>shown only, in: image; out: image, speech, video</sub> | EMNLP 2023 | [Code](https://github.com/modelscope/ms-agent) · [Page](https://modelscope.cn/studios/damo/ModelScopeGPT/summary) |
| 2023&#8209;05 | **GPT4Tools**<br>[GPT4Tools: Teaching Large Language Model to Use Tools via Self-instruction](https://arxiv.org/abs/2305.18752) | text, image → text, image<br><sub>shown only, in: depth, sketch and strokes; out: depth, sketch and strokes, 3D asset</sub> | NeurIPS 2023 | [Code](https://github.com/AILab-CVC/GPT4Tools) |

<!-- END models:agentic:trained -->

## Benchmarks

"What it controls" states how the benchmark checks that an input is needed or used.

### Benchmarks for text, vision and audio

<!-- BEGIN benchmarks:Text, vision and audio -->

| Date | Benchmark | Input | Size | Output | What it controls | Links |
|:--|:--|:--|:--|:--|:--|:--|
| 2025&#8209;12 | **JointAVBench**<br>[JointAVBench: A Benchmark for Joint Audio-Visual Reasoning Evaluation](https://arxiv.org/abs/2512.12772) | video, audio | 2,853 questions | choice | video or audio removed |  |
| 2025&#8209;12 | **FysicsWorld**<br>[FysicsWorld: A Unified Full-Modality Benchmark for Any-to-Any Understanding, Generation, and Reasoning](https://arxiv.org/abs/2512.12756) | image, video, audio | 3,268 samples | any of the four | questions solved from one input removed | [Code](https://github.com/Fysics-AI/FysicsWorld) |
| 2025&#8209;10 | **OmniVideoBench**<br>[OmniVideoBench: Towards Audio-Visual Understanding Evaluation for Omni MLLMs](https://arxiv.org/abs/2510.10689) | video, audio | 1,000 questions | choice | questions solved from one input removed | [Code](https://github.com/NJU-LINK/OmniVideoBench) · [Page](https://omnivideobench.github.io/omnivideobench_home/) |
| 2025&#8209;10 | **UNO-Bench**<br>[UNO-Bench: A Unified Benchmark for Exploring the Compositional Law Between Uni-modal and Omni-modal in Omni Models](https://arxiv.org/abs/2510.18915) | image, video, audio | 3,730 questions | choice, open | inputs removed; captions instead | [Code](https://github.com/meituan-longcat/UNO-Bench) · [Page](https://meituan-longcat.github.io/UNO-Bench/) |
| 2025&#8209;10 | **XModBench**<br>[XModBench: Benchmarking Cross-Modal Capabilities and Consistency in Omni-Language Models](https://arxiv.org/abs/2510.15148) | image, video, audio | 61,320 questions | choice | same question in six modality directions | [Code](https://github.com/XingruiWang/XModBench) · [Page](https://xingruiwang.github.io/projects/XModBench/) |
| 2025&#8209;06 | **IntentBench**<br>[HumanOmniV2: From Understanding to Omni-Modal Reasoning with Context](https://arxiv.org/abs/2506.21277) | video, audio | 2,689 questions | choice | questions checked against text-only answers | [Code](https://github.com/HumanMLLM/HumanOmniV2) |
| 2025&#8209;05 | **Daily-Omni**<br>[Daily-Omni: Towards Audio-Visual Reasoning with Temporal Alignment across Modalities](https://arxiv.org/abs/2505.17862) | video, audio | 1,197 questions | choice | video, audio or both removed | [Code](https://github.com/Lliar-liar/Daily-Omni) |
| 2025&#8209;02 | **WorldSense**<br>[WorldSense: Evaluating Real-world Omnimodal Understanding for Multimodal LLMs](https://arxiv.org/abs/2502.04326) | video, audio | 3,172 questions | choice | inputs removed; subtitles or captions instead |  |
| 2024&#8209;12 | **AV-Odyssey**<br>[AV-Odyssey Bench: Can Your Multimodal LLMs Really Understand Audio-Visual Information?](https://arxiv.org/abs/2412.02611) | image, video, audio | 4,555 questions | choice | questions solved by one-modality models removed | [Code](https://github.com/AV-Odyssey/AV-Odyssey) · [Page](https://av-odyssey.github.io/) |
| 2024&#8209;09 | **OmniBench**<br>[OmniBench: Towards The Future of Universal Omni-Language Models](https://arxiv.org/abs/2409.15272) | image, audio | 1,142 questions | choice | image or audio removed | [Page](https://m-a-p.ai/OmniBench) |
| 2024&#8209;05 | **Video-MME**<br>[Video-MME: The First-Ever Comprehensive Evaluation Benchmark of Multi-modal LLMs in Video Analysis](https://arxiv.org/abs/2405.21075) | video, audio | 2,700 questions | choice | subtitles or audio added to the frames | [Code](https://github.com/MME-Benchmarks/Video-MME) · [Page](https://video-mme.github.io/home_page.html) |

<!-- END benchmarks:Text, vision and audio -->

### Benchmarks for further modalities

<!-- BEGIN benchmarks:Further modalities -->

| Date | Benchmark | Input | Size | Output | What it controls | Links |
|:--|:--|:--|:--|:--|:--|:--|
| 2026&#8209;08 | **BrainBench**<br>[BrainBench: Benchmarking Large Language Models for Comprehensive EEG Understanding](https://arxiv.org/abs/2608.04156) | EEG, physiological signals | 172 tasks | report, files | free code or structured agent | [Code](https://github.com/xiaobaben/BrainBench) |
| 2026&#8209;07 | **VVM-Bench**<br>[Generalize LMMs to Versatile Visual Modalities via Fabricated Modality Synthesis](https://arxiv.org/abs/2607.10308) | 6 kinds of images |  | text | modalities absent from training | [Code](https://github.com/Hunter-Will/VVM-Tuning) |
| 2026&#8209;03 | **UniM**<br>[UniM: A Unified Any-to-Any Interleaved Multimodal Benchmark](https://arxiv.org/abs/2603.05075) | 7, with 3D and code | 31K instances | any, interleaved |  |  |
| 2026&#8209;03 | **Olfactory Perception**<br>[Benchmark for Assessing Olfactory Perception of Large Language Models](https://arxiv.org/abs/2604.00002) | odor molecule, as text | 1,010 questions | text | compound name or SMILES string | [Code](https://github.com/Satarifard/Olfactory-Perception-benchmark) |
| 2026&#8209;02 | **ThermEval**<br>[ThermEval: A Structured Benchmark for Evaluation of Vision-Language Models on Thermal Imagery](https://arxiv.org/abs/2602.14989) | thermal image | 55K questions | text | color map changed | [Code](https://github.com/AyushShrivstava/ThermEval_KDD) |
| 2026&#8209;01 | **TSRBench**<br>[TSRBench: A Comprehensive Multi-task Multi-modal Time Series Reasoning Benchmark for Generalist Models](https://arxiv.org/abs/2601.18744) | time series | 4,125 problems | text | series as numbers or as a plot | [Page](https://tsrbench.github.io/) |
| 2025&#8209;05 | **General-Bench**<br>[On Path to Multimodal Generalist: General-Level and General-Bench](https://arxiv.org/abs/2505.04620) | 5 main, others rare | 325,800 instances | any |  | [Code](https://github.com/path2generalist/General-Level) · [Page](https://generalist.top/) |
| 2021&#8209;07 | **MultiBench**<br>[MultiBench: Multiscale Benchmarks for Multimodal Representation Learning](https://arxiv.org/abs/2107.07502) | 10, with force and tables | 15 datasets | labels | noisy and missing modalities | [Code](https://github.com/pliang279/MultiBench) · [Page](https://cmu-multicomp-lab.github.io/multibench/) |

<!-- END benchmarks:Further modalities -->

### Benchmarks for single fields

<!-- BEGIN benchmarks:Domain-specific signals -->

| Date | Benchmark | Input | Size | Output | What it controls | Links |
|:--|:--|:--|:--|:--|:--|:--|
| 2026&#8209;05 | **AgentRx**<br>[AgentRx: A Benchmark Study of LLM Agents for Multimodal Clinical Prediction Tasks](https://arxiv.org/abs/2605.10286) | records, X-ray, reports, notes | 4,925 test cases | risk of two outcomes | sources added step by step | [Code](https://github.com/nyuad-cai/AgentRX) |
| 2026&#8209;05 | **SpecX**<br>[SpecX: A Large-Scale Benchmark for Multi-Modal Spectroscopy and Cross-Paradigm Evaluation](https://arxiv.org/abs/2605.18791) | 8 types of molecular spectra | 1.7M molecules | structure, spectra, text | single spectra or several together |  |
| 2025&#8209;11 | **GEO-Bench-2**<br>[GEO-Bench-2: From Performance to Capability, Rethinking Evaluation in Geospatial AI](https://arxiv.org/abs/2511.15658) | optical, radar, elevation | 19 datasets | labels, maps, boxes | radar added to optical (three datasets) |  |
| 2025&#8209;03 | **Copernicus-Bench**<br>[Towards a Unified Copernicus Foundation Model for Earth Vision](https://arxiv.org/abs/2503.11849) | optical, radar, atmosphere | 15 tasks | labels, maps, values |  | [Code](https://github.com/zhu-xlab/Copernicus-FM) |
| 2023&#8209;06 | **ObjectFolder Benchmark**<br>[The ObjectFolder Benchmark: Multisensory Learning with Neural and Real Objects](https://arxiv.org/abs/2306.00956) | image, touch, impact sound | 10 tasks, 1,100 objects | labels, shape, action | each sense alone and combined | [Page](https://objectfolder.stanford.edu) |
| 2023&#8209;05 | **MM-Fi**<br>[MM-Fi: Multi-Modal Non-Intrusive 4D Human Dataset for Versatile Wireless Sensing](https://arxiv.org/abs/2305.10345) | image, depth, LiDAR, radar, WiFi | 320K frames | body pose, action | single sensors and four combinations | [Code](https://github.com/ybhbingo/MMFi_dataset) · [Page](https://ntu-aiot-lab.github.io/mm-fi) |
| 2019&#8209;03 | **nuScenes**<br>[nuScenes: A multimodal dataset for autonomous driving](https://arxiv.org/abs/1903.11027) | camera, LiDAR, radar | 1,000 scenes | 3D boxes, tracks | camera or LiDAR alone; no fusion result | [Code](https://github.com/nutonomy/nuscenes-devkit) |

<!-- END benchmarks:Domain-specific signals -->

### Benchmarks for agents and interaction

<!-- BEGIN benchmarks:Agentic and interactive use -->

| Date | Benchmark | Input | Size | Output | What it controls | Links |
|:--|:--|:--|:--|:--|:--|:--|
| 2026&#8209;12 | **DuplexWorld-Omni**<br>[DuplexWorld-Omni: Live benchmarking of full-duplex audio-visual agents on everyday tasks](https://arxiv.org/abs/2612.14354) | live video and speech | 360 tasks | speech, tool calls | distractors; vision or audio removed | [Code](https://github.com/duplexworld/duplexworld-benchmark) · [Page](https://duplexworld.github.io/omni) |
| 2026&#8209;09 | **EEGAgentBench**<br>[EEGAgentBench: Benchmarking LLM Agents on Short- and Long-Horizon EEG Analysis](https://arxiv.org/abs/2609.31632) | EEG | 6 applications | labels, events | fixed set of 10 tools |  |
| 2026&#8209;09 | **Omni2Web**<br>[Omni2Web: Benchmarking Audiovisual Website Development](https://arxiv.org/abs/2609.23417) | screen recording, speech | 918 instances | web page code | sound shifted; correct instructions given |  |
| 2026&#8209;02 | **OmniGAIA**<br>[OmniGAIA: Towards Native Omni-Modal AI Agents](https://arxiv.org/abs/2602.22897) | image, video, audio, web | 360 tasks | open | direct input or perception tools | [Code](https://github.com/RUC-NLPIR/OmniGAIA) |
| 2025&#8209;03 | **OmniMMI**<br>[OmniMMI: A Comprehensive Multi-modal Interaction Benchmark in Streaming Video Contexts](https://arxiv.org/abs/2503.22952) | video stream, audio | 2,290 questions | text | same question at several times | [Code](https://github.com/OmniMMI/M4) · [Page](https://omnimmi.github.io/) |
| 2024&#8209;04 | **OSWorld**<br>[OSWorld: Benchmarking Multimodal Agents for Open-Ended Tasks in Real Computer Environments](https://arxiv.org/abs/2404.07972) | screen of a computer | 369 tasks | GUI actions | screenshot or accessibility tree | [Code](https://github.com/xlang-ai/OSWorld) · [Page](https://os-world.github.io) |

<!-- END benchmarks:Agentic and interactive use -->

## Datasets

Public training data that pair modalities. The pairs and labels can be *recorded* together, written by *people*, generated by a *model*, or produced by a *program*.

### Common modalities

<!-- BEGIN datasets:Common modalities -->

| Date | Dataset | Modalities | Size | Where pairs and labels come from | Links |
|:--|:--|:--|:--|:--|:--|
| 2022&#8209;10 | **LAION-5B**<br>[LAION-5B: An open large-scale dataset for training next generation image-text models](https://arxiv.org/abs/2210.08402) | text, image | 5.85B pairs | people | [Page](https://laion.ai/laion-5b-a-new-era-of-open-large-scale-multi-modal-datasets/) |
| 2021&#8209;06 | **GigaSpeech**<br>[GigaSpeech: An Evolving, Multi-domain ASR Corpus with 10,000 Hours of Transcribed Audio](https://arxiv.org/abs/2106.06909) | text, speech | 10,000 h | people | [Code](https://github.com/SpeechColab/GigaSpeech) |
| 2023&#8209;03 | **WavCaps**<br>[WavCaps: A ChatGPT-Assisted Weakly-Labelled Audio Captioning Dataset for Audio-Language Multimodal Research](https://arxiv.org/abs/2303.17395) | text, sound | 403,050 clips | people (partly), model | [Code](https://github.com/XinhaoMei/WavCaps) |
| 2023&#8209;04 | **VALOR-1M**<br>[VALOR: Vision-Audio-Language Omni-Perception Pretraining Model and Dataset](https://arxiv.org/abs/2304.08345) | text, video, sound | 1M videos | recorded, people | [Page](https://casia-iva-group.github.io/projects/VALOR) |
| 2023&#8209;05 | **VAST-27M**<br>[VAST: A Vision-Audio-Subtitle-Text Omni-Modality Foundation Model and Dataset](https://arxiv.org/abs/2305.18500) | text, video, sound | 27M clips | recorded, model | [Code](https://github.com/CASIA-IVA-Lab/VAST) |

<!-- END datasets:Common modalities -->

### Further sensing modalities

<!-- BEGIN datasets:Further sensing modalities -->

| Date | Dataset | Modalities | Size | Where pairs and labels come from | Links |
|:--|:--|:--|:--|:--|:--|
| 2021&#8209;10 | **Ego4D**<br>[Ego4D: Around the World in 3,000 Hours of Egocentric Video](https://arxiv.org/abs/2110.07058) | text, video, sound, gaze, IMU, 3D scans | 3,670 h | recorded, people | [Code](https://github.com/facebookresearch/Ego4d) · [Page](https://ego4d-data.org/) |
| 2023&#8209;05 | **MM-Fi**<br>[MM-Fi: Multi-Modal Non-Intrusive 4D Human Dataset for Versatile Wireless Sensing](https://arxiv.org/abs/2305.10345) | image, depth, LiDAR, radar, WiFi | 320K frames | recorded, people, model | [Code](https://github.com/ybhbingo/MMFi_dataset) · [Page](https://ntu-aiot-lab.github.io/mm-fi) |
| 2024&#8209;02 | **TVL**<br>[A Touch, Vision, and Language Dataset for Multimodal Alignment](https://arxiv.org/abs/2402.13232) | text, image, touch | 44K pairs | recorded, people (partly), model | [Code](https://github.com/Max-Fu/tvl) · [Page](https://tactile-vlm.github.io) |
| 2025&#8209;11 | **New York Smells**<br>[New York Smells: A Large Multimodal Dataset for Olfaction](https://arxiv.org/abs/2511.20544) | image, electronic nose, depth | 7,000 pairs | recorded, people (partly), model | [Page](https://smell.cs.columbia.edu) |
| 2023&#8209;06 | **Cap3D**<br>[Scalable 3D Captioning with Pretrained Models](https://arxiv.org/abs/2306.07279) | text, image, 3D objects | 660K pairs | model, program | [Code](https://github.com/crockwell/cap3d) · [Page](https://huggingface.co/datasets/tiange/Cap3D) |

<!-- END datasets:Further sensing modalities -->

### Single fields

<!-- BEGIN datasets:Single fields -->

| Date | Dataset | Modalities | Size | Where pairs and labels come from | Links |
|:--|:--|:--|:--|:--|:--|
| 2019&#8209;01 | **MIMIC-CXR-JPG**<br>[MIMIC-CXR-JPG, a large publicly available database of labeled chest radiographs](https://arxiv.org/abs/1901.07042) | labels, chest X-ray | 377,110 images | people, program |  |
| 2025&#8209;04 | **TerraMesh**<br>[TerraMesh: A Planetary Mosaic of Multimodal Earth Observation Data](https://arxiv.org/abs/2504.11172) | optical, SAR, elevation, land cover | 9M samples | recorded, model (partly), program (partly) | [Page](https://huggingface.co/datasets/ibm-esa-geospatial/TerraMesh) |
| 2025&#8209;04 | **SARLANG-1M**<br>[SARLANG-1M: A Benchmark for Vision-Language Modeling in SAR Image Understanding](https://arxiv.org/abs/2504.03254) | text, SAR | 1M pairs | recorded (partly), people (partly), model, program | [Code](https://github.com/Jimmyxichen/SARLANG-1M) |
| 2024&#8209;03 | **DROID**<br>[DROID: A Large-Scale In-The-Wild Robot Manipulation Dataset](https://arxiv.org/abs/2403.12945) | text, video, depth, robot actions | 76K episodes | recorded, people | [Page](https://droid-dataset.github.io/) |
| 2024&#8209;12 | **M3-20M**<br>[M3-20M: A Large-Scale Multi-Modal Molecule Dataset for AI-driven Drug Design and Discovery](https://arxiv.org/abs/2412.06847) | text, SMILES, 2D graph, 3D structure | 20M molecules | model, program | [Code](https://github.com/bz99bz/M-3) |

<!-- END datasets:Single fields -->

### Instructions and dialogues

<!-- BEGIN datasets:Instructions and dialogues -->

| Date | Dataset | Modalities | Size | Where pairs and labels come from | Links |
|:--|:--|:--|:--|:--|:--|
| 2024&#8209;09 | **OmniInstruct**<br>[OmniBench: Towards The Future of Universal Omni-Language Models](https://arxiv.org/abs/2409.15272) | text, image, sound | 84.5K samples | recorded, program | [Page](https://m-a-p.ai/OmniBench) |
| 2023&#8209;09 | **MosIT**<br>[NExT-GPT: Any-to-Any Multimodal LLM](https://arxiv.org/abs/2309.05519) | text, image, video, sound | 5K dialogues | people (partly), model | [Code](https://github.com/NExT-GPT/NExT-GPT) · [Page](https://next-gpt.github.io/) |
| 2024&#8209;02 | **AnyInstruct**<br>[AnyGPT: Unified Multimodal LLM with Discrete Sequence Modeling](https://arxiv.org/abs/2402.12226) | text, image, speech, music | 108K dialogues | model | [Code](https://github.com/OpenMOSS/AnyGPT) · [Page](https://junzhan2000.github.io/AnyGPT.github.io/) |

<!-- END datasets:Instructions and dialogues -->

## Surveys and related lists

<!-- BEGIN surveys -->

| Date | Survey | Organized by | Venue | Links |
|:--|:--|:--|:--|:--|
| 2026&#8209;05 | [Toward Native Multimodal Modeling: A Roadmap](https://arxiv.org/abs/2605.25343) | stage of fusion | EMNLP | [Code](https://github.com/NMM-Roadmap/Awesome-NMM-List) · [Page](https://nmm-roadmap.github.io/) |
| 2026&#8209;05 | [Audio-Visual Intelligence in Large Foundation Models](https://arxiv.org/abs/2605.04045) | audio-visual tasks |  | [Code](https://github.com/JavisVerse/Awesome-AVI) · [Page](https://javisverse.github.io/) |
| 2025&#8209;10 | [Representation Potentials of Foundation Models for Multimodal Alignment: A Survey](https://arxiv.org/abs/2510.05184) | type of evidence | EMNLP 2025 | [Code](https://github.com/Jianglin954/Representation-Alignment-Survey) |
| 2025&#8209;05 | [Unified Multimodal Understanding and Generation Models: Advances, Challenges, and Opportunities](https://arxiv.org/abs/2505.02567) | generation paradigm |  | [Code](https://github.com/ATH-MaaS/Awesome-Unified-Multimodal-Models) |
| 2024&#8209;12 | [From Specific-MLLMs to Omni-MLLMs: A Survey on MLLMs Aligned with Multi-modalities](https://arxiv.org/abs/2412.11694) | model components | ACL Findings 2025 | [Code](https://github.com/threegold116/Awesome-Omni-MLLMs) |
| 2024&#8209;06 | [Generalist Multimodal AI: A Review of Architectures, Challenges and Opportunities](https://arxiv.org/abs/2406.05496) | architecture properties |  |  |

<!-- END surveys -->

Lists with a neighboring focus: [Awesome-Multimodal-Large-Language-Models](https://github.com/BradyFU/Awesome-Multimodal-Large-Language-Models) (vision-language models), [Awesome-Unified-Multimodal-Models](https://github.com/showlab/Awesome-Unified-Multimodal-Models) (understanding and generation in one model), [Awesome_Think_With_Images](https://github.com/zhaochen0110/Awesome_Think_With_Images) (reasoning with visual tools).

## Toolkits

| Toolkit | Use |
|:--|:--|
| [lmms-eval](https://github.com/EvolvingLMMs-Lab/lmms-eval) | Evaluation on text, image, video and audio tasks |
| [VLMEvalKit](https://github.com/open-compass/VLMEvalKit) | Evaluation of large multimodal models on many benchmarks |
| [UltraEval-Audio](https://github.com/OpenBMB/UltraEval-Audio) | Evaluation of speech recognition, speech synthesis, audio codecs and audio language models |
| [vLLM-Omni](https://github.com/vllm-project/vllm-omni) | Inference with omni-modality models |
| [ms-swift](https://github.com/modelscope/ms-swift) | Fine-tuning and post-training of language and multimodal models |

## Contributing

Is a work missing, or is a modality, venue or link wrong? Open an [issue](https://github.com/Omni-Verses/awesome-omni/issues) or a pull request. The tables are built from the CSV files in [`data/`](data), so one line in a file is enough; see [CONTRIBUTING.md](CONTRIBUTING.md).

The modality labels were assigned from the papers with the help of language models and have not been double-annotated by people. Corrections from authors are especially welcome.

## Citation

```bibtex
@misc{wu2026omni,
  title  = {What Makes a Model Omni? A Modality-Centric Survey of Omni-Modal Intelligence},
  author = {Wu, Shengqiong},
  year   = {2026},
  note   = {Preprint in preparation},
  url    = {https://github.com/Omni-Verses/awesome-omni}
}
```

## License

The code is released under the [MIT License](LICENSE). The list and the data files are released under [CC BY 4.0](LICENSE-DATA). Images are not covered by either; their sources and licenses are in [IMAGE_CREDITS.md](IMAGE_CREDITS.md).
