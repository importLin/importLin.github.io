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

I am now extending this work to vision-language models, and I am moving toward AI security more broadly, in particular pseudonymization. My research is supported by [JST BOOST](https://www.jst.go.jp/jisedai/boost-s/en/about/index.html).

## Research {#research}

When a video is sent to a cloud AI service for analysis, everything in it becomes visible to the server: faces, homes, screens. Conventional encryption protects the video on the way there, but it has to be decrypted before a model can analyze it.

My work lets the model analyze the video **while it stays encrypted**. A video is encrypted with a secret key before it leaves the device, so the server sees only noise. An AI model whose parameters are transformed with the same key can still read it directly, **without decrypting it and without retraining**. The key also acts as **access control**: a model with the right key works as usual, and a model without it gets nothing.

Almost every video is compressed before it is sent, to save bandwidth. This compression is lossy: it throws away fine detail that viewers would barely notice. In an encrypted video, however, that detail is the content itself, so with earlier methods of this kind the model can no longer read the video once it has been compressed. **Ours keeps working after lossy compression** such as H.264 (ICIP 2026, [code](https://github.com/importLin/CFE)).

{% include research-card.html %}

**Holding up under attack.** Access control is only worth as much as what it survives. Giving every block its own independent key defeats jigsaw-puzzle-solver attacks, which reassemble a scrambled image, and costs no classification accuracy (*Information*, 2024).

**What I'm currently doing.** I am working to bring this approach to vision-language models (VLMs). Our preliminary results indicate that it carries over: a VLM whose parameters are transformed with the same key can answer questions about encrypted images. Alongside this, I am moving toward AI security, in particular pseudonymization: whatever is sensitive in an image is replaced with a stand-in before a model sees it, so the model can still do its job, and an authorized party can map a stand-in back to the original when something has to be audited.

**Anonymization and pseudonymization.** There are two ways of protecting who appears in a video:

- **Anonymization** removes identity for good, for example by blurring faces or replacing them with generated ones. Nobody can tell who was there, and it cannot be undone.
- **Pseudonymization** gives each person a stand-in that stays the same throughout the video. Viewers can follow what each person does without knowing who they are, and only an authorized party can link a stand-in back to the real person.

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

- **Haiwei Lin**, Shoko Imaizumi, and Hitoshi Kiya, “[CFE-PPAR: Compression-Friendly Encryption for Privacy-Preserving Action Recognition Leveraging Video Transformers](https://ieeexplore.ieee.org/document/11630024),” in Proc. of IEEE International Conference on Image Processing, pp.1-6, Tampere, Finland, 13th-17th September, 2026. (**ICIP 2026**) [[arXiv](https://arxiv.org/abs/2605.05692)] [[code](https://github.com/importLin/CFE)]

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
