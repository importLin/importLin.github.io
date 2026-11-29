---
permalink: /
title: "About me"
author_profile: true
redirect_from: 
  - /about/
  - /about.html
---

I am a Ph.D. student at the Graduate School of Informatics, Chiba University, advised by Assoc. Prof. [Shoko Imaizumi](https://msp.chiba-u.net/shoko_imaizumi/), and expect to graduate in 2028.

I work on **privacy-preserving visual recognition that survives lossy compression**: a video is encrypted before it leaves the device, an AI model can still recognize it without decrypting it, and this keeps working after the video is compressed to save bandwidth. [See how it works ↓](#research)

I am now extending this work to vision-language models, and I am interested in visual anonymization, adversarial examples, and AI security more broadly. My research is supported by [JST BOOST](https://www.jst.go.jp/jisedai/boost-s/en/about/index.html).

## Research {#research}

A video is encrypted with a secret key before it leaves the device, so the server sees only noise. An AI model whose parameters are transformed with the same key can still read it directly, without decrypting it and without retraining. Unlike earlier encryption methods, ours keeps working after the lossy compression, such as H.264, that every video goes through to save bandwidth (ICIP 2026).

<figure class="research-card">
  <a href="{{ '/images/research-overview.webp' | relative_url }}" target="_blank" rel="noopener">
    <img src="{{ '/images/research-overview.webp' | relative_url }}"
         width="1720" height="1786"
         alt="Diagram of the method. Step 1: a video is encrypted with a secret key, so the server sees only noise. Step 2: a Video Transformer whose parameters are transformed with the same key recognizes the encrypted video directly. Under H.264 compression, earlier encryption fails and the video cannot be recovered, while the compression-friendly encryption still works and decrypts to the original video.">
  </a>
  <figcaption>How it works, and what changes under lossy compression. Click to enlarge in a new tab.</figcaption>
</figure>

Alongside compression, I have worked on two other constraints of deploying this in practice:

- **Attacks.** Per-block independent keys that resist jigsaw-puzzle-solver attacks, with no loss in classification accuracy (*Information*, 2024).
- **Many users, many keys.** Adapting a model to a new key by training only about 1% of its parameters with LoRA, instead of fine-tuning the whole model.

**What I'm doing now.** I am extending this work from classification models to vision-language models (VLMs), with early results showing that a VLM can answer questions about encrypted images. Alongside this, I am building up my background in AI security.

**Interests.** Beyond my thesis, I am interested in visual anonymization (hiding identity while keeping content useful) and in adversarial examples, particularly as a way to keep unauthorized models from extracting information from images.

## News

<ul class="news-list">
{% for item in site.data.news limit: 5 %}
  <li>
    <span class="news-date">{{ item.date }}</span>
    <span class="news-body">{{ item.content | markdownify | remove_first: '<p>' | remove: '</p>' }}</span>
  </li>
{% endfor %}
</ul>

## Publication

### Journal Articles

- **Haiwei Lin**, Shoko Imaizumi, and Hitoshi Kiya, “[Privacy-Preserving ConvMixer Without Any Accuracy Degradation Using Compressible Encrypted Images](https://www.mdpi.com/2078-2489/15/11/723),” Information, vol.15, no.11, 723, November 2024.

### Conference Papers

- **Haiwei Lin**, Shoko Imaizumi, and Hitoshi Kiya, “[CFE-PPAR: Compression-Friendly Encryption for Privacy-Preserving Action Recognition Leveraging Video Transformers](https://ieeexplore.ieee.org/document/11630024),” in Proc. of IEEE International Conference on Image Processing, pp.1-6, Tampere, Finland, 13th-17th September, 2026. (**ICIP 2026**) [[arXiv](https://arxiv.org/abs/2605.05692)]

- **Haiwei Lin**, Shoko Imaizumi, and Hitoshi Kiya, “[Effective Fine-Tuning of Vision Transformers with Low-Rank Adaptation for Privacy-Preserving Image Classification](https://arxiv.org/abs/2507.11943),” in Proc. of IEEE Global Conference on Consumer Electronics, Osaka, Japan, 26th September, 2025. (**GCCE 2025 Oral**)

### Conference Papers (Japanese)

- **Haiwei Lin**, Shoko Imaizumi, and Hitoshi Kiya, “LoRA-ViT in key-based domain adaptation for learnable image encryption,” 電子情報通信学会 EMM研究会, vol.126, no.112 (EMM2026-51), pp.212-217, 札幌市, 2026年7月14日.（**口頭発表**）

- **Lin Haiwei**, 今泉祥子, 貴家仁志, “Video Transformerを⽤いた圧縮可能暗号化によるプライバシー保護⾏動認識,” 電子情報通信学会 信号処理シンポジウム, no.A6-3, 6 pages, 水戸市, 2025年11月27日.（**口頭発表**）

- **Lin Haiwei**, 今泉祥子, 貴家仁志, “プライバシー保護を考慮したConvMixerのための安全性の強化,” 電子情報通信学会 信号処理シンポジウム, no.A4-1, 6 pages, 京都市, 2023年11月8日.（**口頭発表**）

- **Lin Haiwei**, 今泉祥子, 貴家仁志, “プライバシー保護を考慮したVision Transformerのための画像暗号化法の拡張,” 電子情報通信学会 SIP研究会, vol.123, no.152 (SIP2023-46), pp.1-6, 吹田市, 2023年8月7日.（**口頭発表**）

{% if site.data.photos and site.data.photos.size > 0 %}

## Photos

<ul class="photo-grid">
{% for p in site.data.photos %}
  <li>
    <img src="{{ '/images/photos/' | append: p.file | relative_url }}"
         alt="{{ p.alt }}" loading="lazy">
    {% if p.caption %}<span class="photo-caption">{{ p.caption }}</span>{% endif %}
  </li>
{% endfor %}
</ul>
{% endif %}
