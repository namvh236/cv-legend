# Plan — Roadmap của `research-guide-loop`

> Đọc sau `overview.md`. Trạng thái hiện tại chi tiết: `working.md`. Quy trình xử lý 1 paper: `guide.md`.
> File này là **nguồn duy nhất** cho trạng thái từng paper (vì `papers.md` là read-only).

## Status legend

| Status | Ý nghĩa |
| --- | --- |
| `planned` | Có trong backlog, chưa bắt đầu |
| `in_progress` | Đang xử lý (chỉ 1 paper tại một thời điểm, trừ khi `decisions.md` nói khác) |
| `completed` | Có `results/<NN-group>/<slug>/<slug>.md` đạt Definition of Done (`guide.md` §5) |
| `blocked` | Không thể tiếp tục; lý do ghi ở `working.md` + `questions.md` |
| `unknown` | Không đủ thông tin để xác định |

## Phases & milestones

| Phase | Nội dung | Status | Evidence / ghi chú |
| --- | --- | --- | --- |
| Phase 0 | Bootstrap project context (overview, plan, working, results, decisions, questions, changelog, guide) | completed | Các file tồn tại; `changelog.md` 2026-10-06 |
| M1 | Guide đầu tiên (P1.1) hoàn thành theo chuẩn `prompt.md` mới (DEC-015) → kiểm chứng workflow trong `guide.md` end-to-end | completed | P1.1 và cả Section 1 được duyệt 2026-11-06 |
| Phase 1–20 | Xử lý lần lượt Section 1 → 20 của `papers.md` | in_progress | Đã bàn giao Section 1: 14/14; Section 2: 11/12; Section 3: 9/10; Section 4: 7/7; Section 5: 9/12. Milestone = mỗi section hoàn thành toàn bộ papers |
| Final | 154 folder guide duy nhất trong `results/` (155 entry, P7.5 = P18.2) | planned | — |

## Thứ tự xử lý

- DECISION (DEC-002): theo đúng thứ tự `papers.md`: Section 1 → 20, trong section theo số thứ tự.
- Paper tiếp theo = paper đầu tiên có status `planned` theo thứ tự trên (bỏ qua entry trùng đã `completed`).
- Paper `blocked` không chặn paper sau; ghi blocker rồi chuyển tiếp.

## Nhóm chủ đề (FACT: theo heading của `papers.md`)

| Nhóm | Sections |
| --- | --- |
| Vision nền tảng (CNN, detection/segmentation, ViT, SSL) | 1, 2, 5 |
| Attention/Transformer, NLP, building blocks | 3, 4 |
| Generative AI | 6 |
| Scaling, LLM, alignment, efficient training, open-weight | 7, 8, 11, 19 |
| Vision-language & multimodal | 9, 14, 20 |
| Retrieval, reasoning, agents | 10, 12 |
| DeepSeek series | 13, 14, 15, 16, 17 |
| Efficient sequence modeling | 18 |

## Ưu tiên hiện tại

1. Tiếp tục Section 5 với P5.10 BEiT (`beit`); kiểm cổng A trước Research. P5.7–P5.9 xong 2026-12-14 (xem changelog).

## Paper tracker

Output path: `../results/<NN-group>/<slug>/` (`<slug>.research.md`, `<slug>.md` + `<slug>.pdf` là tài liệu gộp duy nhất (DEC-021), `<slug>-merge-report.md`, `lint-report.md`, `figures/`, `_sources/` giữ hai bản nháp và `merge-map.json`); nguồn: `../papers/<NN-group>/<slug>/` (DEC-013, DEC-018, DEC-024); `<NN-group>` là section của `papers.md` (vd `01-cnn-deeplearning`, bảng đầy đủ ở `guide.md` §3 và `SECTION_DIRS` trong `scripts/fetch_papers.py`). Bản giao cuối: `../final_result/paper_explain/<NN-group>/<n>-<Tên>.pdf` và `../final_result/paper_original/<NN-group>/<n>-<Tên>.pdf`, cùng thứ tự theo năm xuất bản (DEC-032). Quy tắc slug và đánh số: `guide.md` §3.

### Section 1. CNN & Deep Learning — 1998 → 2017

| ID | Paper | Output slug | Status | Ghi chú |
| --- | --- | --- | --- | --- |
| P1.1 | [Gradient-Based Learning Applied to Document Recognition](https://gwern.net/doc/ai/nn/cnn/1998-lecun.pdf) | `gradient-based-learning-applied-to-document-recognition` | completed | Viết lại 2026-11-25 (DEC-030/033): cổng A/B và kiểm dạy lại đạt; khôi phục ký hiệu và công thức từ PDF; lint 0 lỗi/55 cảnh báo có lý do; PDF 17 trang đã xem đủ; `final_result/paper_explain/01-cnn-deeplearning/1-LeNet.pdf` |
| P1.2 | [ImageNet Classification with Deep Convolutional Neural Networks (AlexNet)](https://papers.nips.cc/paper_files/paper/2012/file/c399862d3b9d6b76c8436e924a68c45b-Paper.pdf) | `alexnet` | completed | Viết lại 2026-11-25 (DEC-030/033): cổng A/B và kiểm dạy lại đạt; khôi phục công thức và thứ tự bảng; lint 0 lỗi/34 cảnh báo có lý do; PDF 17 trang đã xem đủ; `final_result/paper_explain/01-cnn-deeplearning/2-AlexNet.pdf` |
| P1.3 | [Very Deep Convolutional Networks for Large-Scale Image Recognition (VGG)](https://arxiv.org/pdf/1409.1556) | `vgg` | completed | Viết lại 2026-11-25 (DEC-030/033): cổng A/B và kiểm dạy lại đạt; đối chiếu HTML với PDF arXiv v6; lint 0 lỗi/16 cảnh báo có lý do; PDF 16 trang đã xem đủ; `final_result/paper_explain/01-cnn-deeplearning/4-VGG.pdf` |
| P1.4 | [Going Deeper with Convolutions (Inception / GoogLeNet)](https://arxiv.org/pdf/1409.4842) | `inception-googlenet` | completed | Viết lại 2026-11-25 (DEC-030/033): cổng A/B và kiểm dạy lại đạt; lint 0 lỗi/4 cảnh báo có lý do; đã xem đủ PDF 9 trang; `final_result/paper_explain/01-cnn-deeplearning/5-GoogLeNet.pdf` |
| P1.5 | [Deep Residual Learning for Image Recognition (ResNet)](https://arxiv.org/pdf/1512.03385) | `resnet` | completed | Viết lại 2026-11-25 (DEC-030/033): cổng A/B và kiểm dạy lại đạt; lint 0 lỗi/4 cảnh báo có lý do; đã xem đủ PDF 13 trang; `final_result/paper_explain/01-cnn-deeplearning/7-ResNet.pdf` |
| P1.6 | [Batch Normalization: Accelerating Deep Network Training by Reducing Internal Covariate Shift](https://arxiv.org/pdf/1502.03167) | `batch-normalization` | completed | Viết lại 2026-11-25 (DEC-030/033): hai cổng và kiểm dạy lại đạt; khôi phục hai thuật toán và một tham chiếu hình; lint 0 lỗi/0 cảnh báo; PDF 9 trang đã xem đủ; `final_result/paper_explain/01-cnn-deeplearning/6-BatchNorm.pdf` |
| P1.7 | [Dropout: A Simple Way to Prevent Neural Networks from Overfitting](https://jmlr.org/papers/volume15/srivastava14a/srivastava14a.pdf) | `dropout` | completed | Viết lại 2026-11-25 theo DEC-030/033: hai cổng và kiểm dạy lại đạt, PDF 10 trang đã QA, lint 0 lỗi/0 cảnh báo; `final_result/paper_explain/01-cnn-deeplearning/3-Dropout.pdf` |
| P1.8 | [Densely Connected Convolutional Networks (DenseNet)](https://arxiv.org/pdf/1608.06993) | `densenet` | completed | Viết lại 2026-11-25 (DEC-030/033): cổng A/B và kiểm dạy lại đạt; lint 0 lỗi/2 cảnh báo có lý do; đã xem đủ PDF 12 trang; `final_result/paper_explain/01-cnn-deeplearning/8-DenseNet.pdf` |
| P1.9 | [ResNeXt: Aggregated Residual Transformations for Deep Neural Networks](https://arxiv.org/pdf/1611.05431) | `resnext` | completed | 2026-11-30: cổng A/B và kiểm dạy lại đạt; lint 0 lỗi/12 cảnh báo có lý do; đã xem đủ PDF 12 trang, thay `final_result/paper_explain/01-cnn-deeplearning/9-ResNeXt.pdf` |
| P1.10 | [Squeeze-and-Excitation Networks (SENet)](https://arxiv.org/pdf/1709.01507) | `senet` | completed | 2026-11-30: cổng A/B và kiểm dạy lại đạt; lint 0 lỗi/12 cảnh báo có lý do; đã xem đủ PDF 12 trang, thay `final_result/paper_explain/01-cnn-deeplearning/11-SENet.pdf` |
| P1.11 | [MobileNets: Efficient Convolutional Neural Networks for Mobile Vision Applications](https://arxiv.org/pdf/1704.04861) | `mobilenets` | completed | 2026-11-30: cổng A/B và kiểm dạy lại đạt; lint 0 lỗi/29 cảnh báo có lý do; đã xem đủ PDF 13 trang, thay `final_result/paper_explain/01-cnn-deeplearning/10-MobileNet.pdf` |
| P1.12 | [MobileNetV2: Inverted Residuals and Linear Bottlenecks](https://arxiv.org/pdf/1801.04381) | `mobilenetv2` | completed | Viết lại 2026-11-30 (DEC-030/033): cổng A/B và kiểm dạy lại đạt; lint 0 lỗi/31 cảnh báo có lý do; đã xem đủ PDF 14 trang; `final_result/paper_explain/01-cnn-deeplearning/12-MobileNetV2.pdf` |
| P1.13 | [EfficientNet: Rethinking Model Scaling for Convolutional Neural Networks](https://arxiv.org/pdf/1905.11946) | `efficientnet` | completed | Viết lại 2026-11-30 (DEC-030/033): cổng A/B và kiểm dạy lại đạt; lint 0 lỗi/11 cảnh báo có lý do; đã xem đủ PDF 16 trang; `final_result/paper_explain/01-cnn-deeplearning/13-EfficientNet.pdf` |
| P1.14 | [A ConvNet for the 2020s (ConvNeXt)](https://arxiv.org/pdf/2201.03545) | `convnext` | completed | Viết lại 2026-11-30 (DEC-030/033): cổng A/B và kiểm dạy lại đạt; phục hồi bảng, số mũ và hình lộ trình; lint 0 lỗi/32 cảnh báo có lý do; đã xem đủ PDF 18 trang; `final_result/paper_explain/01-cnn-deeplearning/14-ConvNeXt.pdf` |

### Section 2. Object Detection & Segmentation — 2014 → 2023

| ID | Paper | Output slug | Status | Ghi chú |
| --- | --- | --- | --- | --- |
| P2.1 | [Rich Feature Hierarchies for Accurate Object Detection and Semantic Segmentation (R-CNN)](https://arxiv.org/pdf/1311.2524) | `r-cnn` | completed | Viết lại 2026-11-30 (DEC-030/033), chuẩn hoá `bounding box`: cổng A/B và kiểm dạy lại đạt; lint 0 lỗi/2 cảnh báo có lý do; đã xem đủ PDF 11 trang; `final_result/paper_explain/02-object-detection-segmentation/1-R-CNN.pdf` |
| P2.2 | [Fully Convolutional Networks for Semantic Segmentation (FCN)](https://arxiv.org/pdf/1411.4038) | `fcn` | planned | Thêm 2026-12-14: khởi nguồn semantic segmentation; Section 2 mở lại |
| P2.3 | [Fast R-CNN](https://arxiv.org/pdf/1504.08083) | `fast-r-cnn` | completed | Viết lại 2026-11-30 (DEC-030/033), chuẩn hoá `bounding box`: cổng A/B và kiểm dạy lại đạt; lint 0 lỗi/10 cảnh báo có lý do; đã xem đủ PDF 14 trang; `final_result/paper_explain/02-object-detection-segmentation/3-Fast R-CNN.pdf` |
| P2.4 | [Faster R-CNN: Towards Real-Time Object Detection with Region Proposal Networks](https://arxiv.org/pdf/1506.01497) | `faster-r-cnn` | completed | Viết lại 2026-11-30 (DEC-030/033), chuẩn hoá `bounding box`: cổng A/B và kiểm dạy lại đạt; lint 0 lỗi/7 cảnh báo có lý do; đã xem đủ PDF 14 trang; `final_result/paper_explain/02-object-detection-segmentation/4-Faster R-CNN.pdf` |
| P2.5 | [You Only Look Once: Unified, Real-Time Object Detection (YOLO)](https://arxiv.org/pdf/1506.02640) | `yolo` | completed | Viết lại 2026-12-01: cổng A/B và kiểm dạy lại đạt; lint 0 lỗi/1 cảnh báo có lý do; đã xem đủ PDF 11 trang; `final_result/paper_explain/02-object-detection-segmentation/6-YOLO.pdf` |
| P2.6 | [U-Net: Convolutional Networks for Biomedical Image Segmentation](https://arxiv.org/pdf/1505.04597) | `u-net` | completed | Viết lại 2026-12-01: cổng A/B và kiểm dạy lại đạt; lint 0 lỗi/14 cảnh báo có lý do; đã xem đủ PDF 13 trang; `final_result/paper_explain/02-object-detection-segmentation/5-U-Net.pdf` |
| P2.7 | [Feature Pyramid Networks for Object Detection (FPN)](https://arxiv.org/pdf/1612.03144) | `fpn` | completed | Viết lại 2026-12-01: cổng A/B và kiểm dạy lại đạt; lint 0 lỗi/1 cảnh báo có lý do; đã xem đủ PDF 13 trang; `final_result/paper_explain/02-object-detection-segmentation/7-FPN.pdf` |
| P2.8 | [Focal Loss for Dense Object Detection (RetinaNet)](https://arxiv.org/pdf/1708.02002) | `retinanet` | completed | Viết lại 2026-12-01: cổng A/B và kiểm dạy lại đạt; lint 0 lỗi/1 cảnh báo có lý do; đã xem đủ PDF 10 trang; `final_result/paper_explain/02-object-detection-segmentation/8-RetinaNet.pdf` |
| P2.9 | [Mask R-CNN](https://arxiv.org/pdf/1703.06870) | `mask-r-cnn` | completed | Viết lại 2026-12-01: cổng A/B và kiểm dạy lại đạt; lint 0 lỗi/11 cảnh báo có lý do; đã xem đủ PDF 16 trang; `final_result/paper_explain/02-object-detection-segmentation/9-Mask R-CNN.pdf` |
| P2.10 | [DeepLabv3+: Encoder-Decoder with Atrous Separable Convolution for Semantic Image Segmentation](https://arxiv.org/pdf/1802.02611) | `deeplabv3-plus` | completed | Viết lại 2026-12-01: cổng A/B và kiểm dạy lại đạt; lint 0 lỗi/5 cảnh báo có lý do; đã xem đủ PDF 15 trang; `final_result/paper_explain/02-object-detection-segmentation/10-DeepLabv3+.pdf` |
| P2.11 | [End-to-End Object Detection with Transformers (DETR)](https://arxiv.org/pdf/2005.12872) | `detr` | completed | Viết lại 2026-12-01: cổng A/B và kiểm dạy lại đạt; lint 0 lỗi/1 cảnh báo có lý do; đã xem đủ PDF 18 trang; `final_result/paper_explain/02-object-detection-segmentation/11-DETR.pdf` |
| P2.12 | [Segment Anything](https://arxiv.org/pdf/2304.02643) | `segment-anything` | completed | Viết lại 2026-12-01: cổng A/B và kiểm dạy lại đạt; lint 0 lỗi/6 cảnh báo có lý do; đã xem đủ PDF 18 trang; `final_result/paper_explain/02-object-detection-segmentation/12-Segment Anything.pdf` |

### Section 3. Attention → Transformer → NLP — 2014 → 2020

| ID | Paper | Output slug | Status | Ghi chú |
| --- | --- | --- | --- | --- |
| P3.1 | [Neural Machine Translation by Jointly Learning to Align and Translate](https://arxiv.org/pdf/1409.0473) | `neural-machine-translation-by-jointly-learning-to-align-and-translate` | completed | Viết lại 2026-12-01: cổng A/B và kiểm dạy lại đạt; lint 0 lỗi/0 cảnh báo; đã xem đủ PDF 11 trang; `final_result/paper_explain/03-attention-transformer-nlp/1-Bahdanau Attention.pdf` |
| P3.2 | [Attention Is All You Need](https://arxiv.org/pdf/1706.03762) | `attention-is-all-you-need` | completed | Viết lại 2026-12-01: cổng A/B và kiểm dạy lại đạt; lint 0 lỗi/8 cảnh báo có lý do; đã xem đủ PDF 15 trang; `final_result/paper_explain/03-attention-transformer-nlp/2-Transformer.pdf` |
| P3.3 | [Deep contextualized word representations (ELMo)](https://arxiv.org/pdf/1802.05365) | `elmo` | planned | Thêm 2026-12-14: mốc transfer learning trước BERT; Section 3 mở lại |
| P3.4 | [BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding](https://arxiv.org/pdf/1810.04805) | `bert` | completed | Viết lại 2026-12-01: cổng A/B và kiểm dạy lại đạt; lint 0 lỗi/5 cảnh báo có lý do; đã xem đủ PDF 15 trang; `final_result/paper_explain/03-attention-transformer-nlp/4-BERT.pdf` |
| P3.5 | [Language Models are Unsupervised Multitask Learners (GPT-2)](https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf) | `gpt-2` | completed | Viết lại 2026-12-01: cổng A/B và kiểm dạy lại đạt; lint 0 lỗi/1 cảnh báo có lý do; đã xem đủ PDF 10 trang; `final_result/paper_explain/03-attention-transformer-nlp/5-GPT-2.pdf` |
| P3.6 | [Language Models are Few-Shot Learners (GPT-3)](https://arxiv.org/pdf/2005.14165) | `gpt-3` | completed | Viết lại 2026-12-01: cổng A/B và kiểm dạy lại đạt; lint 0 lỗi/1 cảnh báo có lý do; đã xem đủ PDF 17 trang; `final_result/paper_explain/03-attention-transformer-nlp/8-GPT-3.pdf` |
| P3.7 | [Exploring the Limits of Transfer Learning with a Unified Text-to-Text Transformer (T5)](https://arxiv.org/pdf/1910.10683) | `t5` | completed | Viết lại 2026-12-01: cổng A/B và kiểm dạy lại đạt; lint 0 lỗi/1 cảnh báo có lý do; đã xem đủ PDF 18 trang; `final_result/paper_explain/03-attention-transformer-nlp/9-T5.pdf` |
| P3.8 | [Transformer-XL: Attentive Language Models Beyond a Fixed-Length Context](https://arxiv.org/pdf/1901.02860) | `transformer-xl` | completed | 2026-12-01: cổng A/B và kiểm dạy lại đạt; lint 0 lỗi/0 cảnh báo; đã xem đủ PDF 10 trang; `final_result/paper_explain/03-attention-transformer-nlp/6-Transformer-XL.pdf` |
| P3.9 | [XLNet: Generalized Autoregressive Pretraining for Language Understanding](https://arxiv.org/pdf/1906.08237) | `xlnet` | completed | 2026-12-01: cổng A/B và kiểm dạy lại đạt; lint 0 lỗi/0 cảnh báo; đã xem đủ PDF 9 trang; `final_result/paper_explain/03-attention-transformer-nlp/7-XLNet.pdf` |
| P3.10 | [ELECTRA: Pre-training Text Encoders as Discriminators Rather Than Generators](https://arxiv.org/pdf/2003.10555) | `electra` | completed | 2026-12-01: cổng A/B và kiểm dạy lại đạt; lint 0 lỗi/0 cảnh báo; đã xem đủ PDF 9 trang; `final_result/paper_explain/03-attention-transformer-nlp/10-ELECTRA.pdf` |

### Section 4. Optimization & Transformer Building Blocks — 2014 → 2023

| ID | Paper | Output slug | Status | Ghi chú |
| --- | --- | --- | --- | --- |
| P4.1 | [Adam: A Method for Stochastic Optimization](https://arxiv.org/pdf/1412.6980) | `adam` | completed | 2026-12-09: cổng A/B và dạy lại đạt; lint 0 lỗi; kiểm 12 trang; bàn giao `1-Adam.pdf`. |
| P4.2 | [Layer Normalization](https://arxiv.org/pdf/1607.06450) | `layer-normalization` | completed | 2026-12-09: cổng A/B và dạy lại đạt; lint 0 lỗi; kiểm 11 trang; bàn giao `2-Layer Normalization.pdf`. |
| P4.3 | [Decoupled Weight Decay Regularization (AdamW)](https://arxiv.org/pdf/1711.05101) | `adamw` | completed | 2026-12-09: cổng A/B và dạy lại đạt; lint 0 lỗi; kiểm 13 trang; bàn giao `3-AdamW.pdf`. |
| P4.4 | [RoFormer: Enhanced Transformer with Rotary Position Embedding (RoPE)](https://arxiv.org/pdf/2104.09864) | `rope` | completed | 2026-12-09: cổng A/B và dạy lại đạt; lint 0 lỗi; kiểm 11 trang; bàn giao `7-RoFormer.pdf`. |
| P4.5 | [GLU Variants Improve Transformer](https://arxiv.org/pdf/2002.05202) | `glu-variants-improve-transformer` | completed | 2026-12-10: cổng A/B và dạy lại đạt; lint 0 lỗi/0 cảnh báo; kiểm 10 trang; bàn giao `5-GLU Variants.pdf` (RoFormer nay là `7-RoFormer.pdf`). |
| P4.6 | [Root Mean Square Layer Normalization (RMSNorm)](https://arxiv.org/pdf/1910.07467) | `rmsnorm` | completed | 2026-12-10: cổng A/B và dạy lại đạt; sửa 7 chỗ bản trích xuất bằng errata (số bảng/hình, số 0 đệm, dòng hội nghị); lint 0 lỗi/1 cảnh báo có lý do; kiểm 12 trang; bàn giao `4-RMSNorm.pdf`. |
| P4.7 | [Grouped-Query Attention](https://arxiv.org/pdf/2305.13245) | `grouped-query-attention` | completed | 2026-12-10: cổng A/B và dạy lại đạt; lint 0 lỗi/2 cảnh báo có lý do; kiểm 10 trang; bàn giao `6-Grouped-Query Attention.pdf` (RoFormer đổi thành `7-RoFormer.pdf`). |

### Section 5. Vision Transformer & Self-Supervised Vision — 2020 → 2023

| ID | Paper | Output slug | Status | Ghi chú |
| --- | --- | --- | --- | --- |
| P5.1 | [An Image is Worth 16x16 Words: Transformers for Image Recognition at Scale (ViT)](https://arxiv.org/pdf/2010.11929) | `vit` | completed | 2026-12-14: cổng A/B và kiểm dạy lại đạt; errata E1–E3 đã áp và tạo lại `paper.md` (crop hình từ PDF đã có cấu hình sẵn); lint 0 lỗi/28 cảnh báo có lý do; PDF 15 trang đã xem đủ; `final_result/paper_explain/05-vit-self-supervised-vision/2-ViT.pdf` |
| P5.2 | [Swin Transformer: Hierarchical Vision Transformer Using Shifted Windows](https://arxiv.org/pdf/2103.14030) | `swin-transformer` | completed | 2026-12-14: cổng A/B và kiểm dạy lại đạt; errata E1–E6 đã áp vào converter và tạo lại `paper.md`, kiểm lại diff (bảng phiên âm trong research đối chiếu khớp); lint 0 lỗi/16 cảnh báo có lý do; PDF 13 trang đã xem đủ; `final_result/paper_explain/05-vit-self-supervised-vision/3-Swin Transformer.pdf` |
| P5.3 | [Momentum Contrast for Unsupervised Visual Representation Learning (MoCo)](https://arxiv.org/pdf/1911.05722) | `moco` | completed | 2026-12-14: cổng A/B và kiểm dạy lại đạt; không cần errata chặn nội dung; lint 0 lỗi/1 cảnh báo L-15 có lý do; PDF 13 trang đã xem đủ; `final_result/paper_explain/05-vit-self-supervised-vision/1-MoCo.pdf` |
| P5.4 | [A Simple Framework for Contrastive Learning of Visual Representations (SimCLR)](https://arxiv.org/pdf/2002.05709) | `simclr` | completed | 2026-12-14: cổng A/B và kiểm dạy lại đạt; errata E1–E3 (sai số hình phụ lục B.2/B.4) đã áp vào converter và tạo lại `paper.md`; lint 0 lỗi/53 cảnh báo có lý do; PDF 11 trang đã xem đủ; recheck cùng ngày: sửa ngữ cảnh augmentation giai đoạn fine-tune ở §6 + gloss lần dùng đầu, cổng B recheck đạt (research §7); `final_result/paper_explain/05-vit-self-supervised-vision/2-SimCLR.pdf` |
| P5.5 | [Bootstrap Your Own Latent (BYOL)](https://arxiv.org/pdf/2006.07733) | `byol` | completed | 2026-12-14: cổng A/B và kiểm dạy lại đạt; errata E-A1..E-A6 (rác HTML) đã áp vào converter và tạo lại `paper.md`; lint 0 lỗi/20 cảnh báo có lý do; PDF 12 trang đã xem đủ; recheck cùng ngày: sửa thuật ngữ negative pair ở §1, phân biệt baseline hình/bảng ở §6, gloss lần dùng đầu, cổng B recheck đạt (research §9); `final_result/paper_explain/05-vit-self-supervised-vision/3-BYOL.pdf` |
| P5.6 | [Emerging Properties in Self-Supervised Vision Transformers (DINO)](https://arxiv.org/pdf/2104.14294) | `dino` | completed | 2026-12-14: cổng A/B và kiểm dạy lại đạt; 46 errata sẵn có đã áp khi tạo lại `paper.md` (entry #24 tách 4 entry ngắn; dedup phụ lục 2061→1292 dòng; crop 13 hình); lint 0 lỗi/67 cảnh báo có lý do; PDF 15 trang đã xem đủ; recheck cùng ngày: sửa ô Pred. hàng 6, khẳng định truy hồi Paris mức khó, hiệu multi-crop suy ra và bối cảnh bảy chế độ Table 10, cổng B recheck đạt (research mục Recheck); `final_result/paper_explain/05-vit-self-supervised-vision/6-DINO.pdf` |
| P5.7 | [VICReg: Variance-Invariance-Covariance Regularization for Self-Supervised Learning](https://arxiv.org/pdf/2105.04906) | `vicreg` | completed | 2026-12-14: cổng A/B và kiểm dạy lại đạt; errata E1–E3 đã áp vào converter và tạo lại `paper.md` (E2 phải neo trên bản tiền-assemble); lint 0 lỗi/1 cảnh báo có lý do; PDF 12 trang đã xem đủ; `final_result/paper_explain/05-vit-self-supervised-vision/8-VICReg.pdf` |
| P5.8 | [Barlow Twins: Self-Supervised Learning via Redundancy Reduction](https://arxiv.org/pdf/2103.03230) | `barlow-twins` | completed | 2026-12-14: cổng A/B và kiểm dạy lại đạt; errata D1 (nhãn footnote thừa) đã áp vào converter và tạo lại `paper.md`; lint 0 lỗi/22 cảnh báo có lý do; PDF 13 trang đã xem đủ; `final_result/paper_explain/05-vit-self-supervised-vision/7-Barlow Twins.pdf` |
| P5.9 | [Masked Autoencoders Are Scalable Vision Learners (MAE)](https://arxiv.org/pdf/2111.06377) | `mae` | completed | 2026-12-14: cổng A/B và kiểm dạy lại đạt; errata E-A1, E-A2a–l, E-A3 (14 entry) đã áp vào converter và tạo lại `paper.md`; lint 0 lỗi/25 cảnh báo có lý do; PDF 14 trang đã xem đủ; `final_result/paper_explain/05-vit-self-supervised-vision/9-MAE.pdf` |
| P5.10 | [BEiT: BERT Pre-Training of Image Transformers](https://arxiv.org/pdf/2106.08254) | `beit` | planned |  |
| P5.11 | [iBOT: Image BERT Pre-Training with Online Tokenizer](https://arxiv.org/pdf/2111.07832) | `ibot` | planned |  |
| P5.12 | [DINOv2: Learning Robust Visual Features without Supervision](https://arxiv.org/pdf/2304.07193) | `dinov2` | planned | Thêm 2026-12-14: SSL scale-up trên data tuyển chọn |

### Section 6. Generative AI — 2013 → 2023

| ID | Paper | Output slug | Status | Ghi chú |
| --- | --- | --- | --- | --- |
| P6.1 | [Auto-Encoding Variational Bayes (VAE)](https://arxiv.org/pdf/1312.6114) | `vae` | planned |  |
| P6.2 | [Generative Adversarial Nets (GAN)](https://arxiv.org/pdf/1406.2661) | `gan` | planned |  |
| P6.3 | [Neural Discrete Representation Learning (VQ-VAE)](https://arxiv.org/pdf/1711.00937) | `vq-vae` | planned |  |
| P6.4 | [A Style-Based Generator Architecture for Generative Adversarial Networks (StyleGAN)](https://arxiv.org/pdf/1812.04948) | `stylegan` | planned | Thêm 2026-12-14: mốc GAN đỉnh cao sau GAN gốc |
| P6.5 | [Denoising Diffusion Probabilistic Models (DDPM)](https://arxiv.org/pdf/2006.11239) | `ddpm` | planned |  |
| P6.6 | [Denoising Diffusion Implicit Models (DDIM)](https://arxiv.org/pdf/2010.02502) | `ddim` | planned |  |
| P6.7 | [Taming Transformers for High-Resolution Image Synthesis (VQ-GAN)](https://arxiv.org/pdf/2012.09841) | `vq-gan` | planned | Thêm 2026-12-14: cầu nối VQ-VAE tới tokenizer ảnh hiện đại |
| P6.8 | [Zero-Shot Text-to-Image Generation (DALL-E)](https://arxiv.org/pdf/2102.12092) | `dall-e` | planned | Thêm 2026-12-14: text-to-image autoregressive đối trọng diffusion |
| P6.9 | [Diffusion Models Beat GANs on Image Synthesis](https://arxiv.org/pdf/2105.05233) | `diffusion-models-beat-gans-on-image-synthesis` | planned |  |
| P6.10 | [Classifier-Free Diffusion Guidance](https://arxiv.org/pdf/2207.12598) | `classifier-free-diffusion-guidance` | planned |  |
| P6.11 | [High-Resolution Image Synthesis with Latent Diffusion Models](https://arxiv.org/pdf/2112.10752) | `high-resolution-image-synthesis-with-latent-diffusion-models` | planned |  |
| P6.12 | [Photorealistic Text-to-Image Diffusion Models with Deep Language Understanding (Imagen)](https://arxiv.org/pdf/2205.11487) | `imagen` | planned |  |
| P6.13 | [DreamBooth: Fine Tuning Text-to-Image Diffusion Models for Subject-Driven Generation](https://arxiv.org/pdf/2208.12242) | `dreambooth` | planned |  |
| P6.14 | [Scalable Diffusion Models with Transformers (DiT)](https://arxiv.org/pdf/2212.09748) | `dit` | planned |  |
| P6.15 | [Adding Conditional Control to Text-to-Image Diffusion Models (ControlNet)](https://arxiv.org/pdf/2302.05543) | `controlnet` | planned |  |

### Section 7. Scaling → Foundation Models → LLM — 2020 → 2023

| ID | Paper | Output slug | Status | Ghi chú |
| --- | --- | --- | --- | --- |
| P7.1 | [Scaling Laws for Neural Language Models](https://arxiv.org/pdf/2001.08361) | `scaling-laws-for-neural-language-models` | planned |  |
| P7.2 | [Training Compute-Optimal Large Language Models (Chinchilla)](https://arxiv.org/pdf/2203.15556) | `chinchilla` | planned |  |
| P7.3 | [PaLM: Scaling Language Modeling with Pathways](https://arxiv.org/pdf/2204.02311) | `palm` | planned | Thêm 2026-12-14: mốc dense scaling 540B với Pathways |
| P7.4 | [LLaMA: Open and Efficient Foundation Language Models](https://arxiv.org/pdf/2302.13971) | `llama` | planned |  |
| P7.5 | [Mamba: Linear-Time Sequence Modeling with Selective State Spaces](https://arxiv.org/pdf/2312.00752) | `mamba` | planned | Trùng P18.2 → 1 guide chung (DEC-005) |

### Section 8. LLM Training, Alignment & Adaptation — 2021 → 2023

| ID | Paper | Output slug | Status | Ghi chú |
| --- | --- | --- | --- | --- |
| P8.1 | [Proximal Policy Optimization Algorithms (PPO)](https://arxiv.org/pdf/1707.06347) | `ppo` | planned | Thêm 2026-12-14: nền RL của RLHF sau này |
| P8.2 | [LoRA: Low-Rank Adaptation of Large Language Models](https://arxiv.org/pdf/2106.09685) | `lora` | planned |  |
| P8.3 | [Training Language Models to Follow Instructions with Human Feedback (InstructGPT)](https://arxiv.org/pdf/2203.02155) | `instructgpt` | planned |  |
| P8.4 | [Constitutional AI: Harmlessness from AI Feedback](https://arxiv.org/pdf/2212.08073) | `constitutional-ai` | planned | Thêm 2026-12-14: RLAIF đối trọng RLHF con người |
| P8.5 | [QLoRA: Efficient Finetuning of Quantized LLMs](https://arxiv.org/pdf/2305.14314) | `qlora` | planned |  |
| P8.6 | [Direct Preference Optimization: Your Language Model is Secretly a Reward Model (DPO)](https://arxiv.org/pdf/2305.18290) | `dpo` | planned |  |

### Section 9. Vision-Language & Multimodal AI — 2021 → 2023

| ID | Paper | Output slug | Status | Ghi chú |
| --- | --- | --- | --- | --- |
| P9.1 | [Scaling Up Visual and Vision-Language Representation Learning With Noisy Text Supervision (ALIGN)](https://arxiv.org/pdf/2102.05918) | `align` | planned | Thêm 2026-12-14: mốc nền contrastive cạnh CLIP, scale alt-text nhiễu |
| P9.2 | [Learning Transferable Visual Models From Natural Language Supervision (CLIP)](https://arxiv.org/pdf/2103.00020) | `clip` | planned |  |
| P9.3 | [BLIP: Bootstrapping Language-Image Pre-training](https://arxiv.org/pdf/2201.12086) | `blip` | planned |  |
| P9.4 | [Flamingo: a Visual Language Model for Few-Shot Learning](https://arxiv.org/pdf/2204.14198) | `flamingo` | planned | Thêm 2026-12-14: mốc few-shot với dữ liệu ảnh-text xen kẽ |
| P9.5 | [BLIP-2: Bootstrapping Language-Image Pre-training with Frozen Image Encoders and Large Language Models](https://arxiv.org/pdf/2301.12597) | `blip-2` | planned |  |
| P9.6 | [Sigmoid Loss for Language Image Pre-Training (SigLIP)](https://arxiv.org/pdf/2303.15343) | `siglip` | planned | Thêm 2026-12-14: sigmoid loss thay softmax contrastive của CLIP |
| P9.7 | [Visual Instruction Tuning (LLaVA)](https://arxiv.org/pdf/2304.08485) | `llava` | planned |  |
| P9.8 | [Florence-2: Advancing a Unified Representation for a Variety of Vision Tasks](https://arxiv.org/pdf/2311.06242) | `florence-2` | planned | Thêm 2026-12-14: grounding/detection/OCR thống nhất bằng prompt |

### Section 10. Retrieval-Augmented AI & Agents — 2020 → 2023

| ID | Paper | Output slug | Status | Ghi chú |
| --- | --- | --- | --- | --- |
| P10.1 | [REALM: Retrieval-Augmented Language Model Pre-Training](https://arxiv.org/pdf/2002.08909) | `realm` | planned |  |
| P10.2 | [Dense Passage Retrieval for Open-Domain Question Answering (DPR)](https://arxiv.org/pdf/2004.04906) | `dpr` | planned |  |
| P10.3 | [Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks (RAG)](https://arxiv.org/pdf/2005.11401) | `rag` | planned |  |
| P10.4 | [Chain-of-Thought Prompting Elicits Reasoning in Large Language Models](https://arxiv.org/pdf/2201.11903) | `chain-of-thought-prompting-elicits-reasoning-in-large-language-models` | planned |  |
| P10.5 | [Self-Consistency Improves Chain of Thought Reasoning in Language Models](https://arxiv.org/pdf/2203.11171) | `self-consistency-improves-chain-of-thought-reasoning-in-language-models` | planned |  |
| P10.6 | [ReAct: Synergizing Reasoning and Acting in Language Models](https://arxiv.org/pdf/2210.03629) | `react` | planned |  |
| P10.7 | [Toolformer: Language Models Can Teach Themselves to Use Tools](https://arxiv.org/pdf/2302.04761) | `toolformer` | planned |  |
| P10.8 | [Generative Agents: Interactive Simulacra of Human Behavior](https://arxiv.org/pdf/2304.03442) | `generative-agents` | planned | Thêm 2026-12-14: kiến trúc memory/reflection/planning cho agent |
| P10.9 | [Tree of Thoughts: Deliberate Problem Solving with Large Language Models](https://arxiv.org/pdf/2305.10601) | `tree-of-thoughts` | planned |  |
| P10.10 | [Reflexion: Language Agents with Verbal Reinforcement Learning](https://arxiv.org/pdf/2303.11366) | `reflexion` | planned |  |
| P10.11 | [Self-RAG: Learning to Retrieve, Generate, and Critique through Self-Reflection](https://arxiv.org/pdf/2310.11511) | `self-rag` | planned | Thêm 2026-12-14: truy hồi thích ứng thay pipeline RAG cố định |

### Section 11. AI Systems & Efficient Training — 2019 → 2023

| ID | Paper | Output slug | Status | Ghi chú |
| --- | --- | --- | --- | --- |
| P11.1 | [Megatron-LM: Training Multi-Billion Parameter Language Models Using Model Parallelism](https://arxiv.org/pdf/1909.08053) | `megatron-lm` | planned |  |
| P11.2 | [ZeRO: Memory Optimizations Toward Training Trillion Parameter Models](https://arxiv.org/pdf/1910.02054) | `zero` | planned |  |
| P11.3 | [FlashAttention: Fast and Memory-Efficient Exact Attention with IO-Awareness](https://arxiv.org/pdf/2205.14135) | `flashattention` | planned |  |
| P11.4 | [FlashAttention-2: Faster Attention with Better Parallelism and Work Partitioning](https://arxiv.org/pdf/2307.08691) | `flashattention-2` | planned |  |
| P11.5 | [GPT-4 Technical Report](https://arxiv.org/pdf/2303.08774) | `gpt-4-technical-report` | planned |  |
| P11.6 | [Mistral 7B](https://arxiv.org/pdf/2310.06825) | `mistral-7b` | planned |  |
| P11.7 | [Mixtral of Experts](https://arxiv.org/pdf/2401.04088) | `mixtral-of-experts` | planned |  |
| P11.8 | [OLMo: Accelerating the Science of Language Models](https://arxiv.org/pdf/2402.00838) | `olmo` | planned |  |
| P11.9 | [Gemma: Open Models Based on Gemini Research and Technology](https://arxiv.org/pdf/2403.08295) | `gemma` | planned |  |
| P11.10 | [Gemini 1.5: Unlocking Multimodal Understanding Across Millions of Tokens of Context](https://arxiv.org/pdf/2403.05530) | `gemini-1-5` | planned |  |
| P11.11 | [The Llama 3 Herd of Models](https://arxiv.org/pdf/2407.21783) | `the-llama-3-herd-of-models` | planned |  |
| P11.12 | [Qwen2.5 Technical Report](https://arxiv.org/pdf/2412.15115) | `qwen2-5-technical-report` | planned |  |
| P11.13 | [Gemma 2: Improving Open Language Models at a Practical Size](https://arxiv.org/pdf/2408.00118) | `gemma-2` | planned |  |
| P11.14 | [Gemma 3 Technical Report](https://arxiv.org/pdf/2503.19786) | `gemma-3-technical-report` | planned |  |
| P11.15 | [Qwen3 Technical Report](https://arxiv.org/pdf/2505.09388) | `qwen3-technical-report` | planned |  |

### Section 12. Scientific AI & Broader AI

| ID | Paper | Output slug | Status | Ghi chú |
| --- | --- | --- | --- | --- |
| P12.1 | [Highly Accurate Protein Structure Prediction with AlphaFold](https://www.nature.com/articles/s41586-021-03819-2.pdf) | `highly-accurate-protein-structure-prediction-with-alphafold` | planned |  |
| P12.2 | [The Bitter Lesson](http://www.incompleteideas.net/IncIdeas/BitterLesson.html) | `the-bitter-lesson` | planned | Essay HTML, không phải PDF — xem Q-004 |
| P12.3 | [Kimi k1.5: Scaling Reinforcement Learning with LLMs](https://arxiv.org/pdf/2501.12599) | `kimi-k1-5` | planned |  |
| P12.4 | [s1: Simple Test-Time Scaling](https://arxiv.org/pdf/2501.19393) | `s1` | planned |  |
| P12.5 | [DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning](https://arxiv.org/pdf/2501.12948) | `deepseek-r1` | planned |  |

### Section 13. DeepSeek — LLM & Code — 2024

| ID | Paper | Output slug | Status | Ghi chú |
| --- | --- | --- | --- | --- |
| P13.1 | [DeepSeek LLM: Scaling Open-Source Language Models with Longtermism](https://arxiv.org/pdf/2401.02954) | `deepseek-llm` | planned |  |
| P13.2 | [DeepSeek-Coder: When the Large Language Model Meets Programming — The Rise of Code Intelligence](https://arxiv.org/pdf/2401.14196) | `deepseek-coder` | planned |  |
| P13.3 | [DeepSeekMath: Pushing the Limits of Mathematical Reasoning in Open Language Models](https://arxiv.org/pdf/2402.03300) | `deepseekmath` | planned |  |
| P13.4 | [DeepSeek-Prover: Advancing Theorem Proving in LLMs through Large-Scale Synthetic Data](https://arxiv.org/pdf/2405.14333) | `deepseek-prover` | planned |  |

### Section 14. DeepSeek — Vision & Multimodal — 2024 → 2025

| ID | Paper | Output slug | Status | Ghi chú |
| --- | --- | --- | --- | --- |
| P14.1 | [DeepSeek-VL: Towards Real-World Vision-Language Understanding](https://arxiv.org/pdf/2403.05525) | `deepseek-vl` | planned |  |
| P14.2 | [DeepSeek-VL2: Mixture-of-Experts Vision-Language Models for Advanced Multimodal Understanding](https://arxiv.org/pdf/2412.10302) | `deepseek-vl2` | planned |  |
| P14.3 | [Janus: Decoupling Visual Encoding for Unified Multimodal Understanding and Generation](https://arxiv.org/pdf/2410.13848) | `janus` | planned |  |
| P14.4 | [JanusFlow: Harmonizing Autoregression and Rectified Flow for Unified Multimodal Understanding and Generation](https://arxiv.org/pdf/2411.07975) | `janusflow` | planned |  |
| P14.5 | [Janus-Pro: Unified Multimodal Understanding and Generation with Data and Model Scaling](https://arxiv.org/pdf/2501.17811) | `janus-pro` | planned |  |

### Section 15. DeepSeek — MoE & Efficient LLM Architecture — 2024 → 2025

| ID | Paper | Output slug | Status | Ghi chú |
| --- | --- | --- | --- | --- |
| P15.1 | [DeepSeekMoE: Towards Ultimate Expert Specialization in Mixture-of-Experts Language Models](https://arxiv.org/pdf/2401.06066) | `deepseekmoe` | planned | Thêm 2026-12-14: tiền lệ kiến trúc MoE cho V2/V3 |
| P15.2 | [DeepSeek-V2: A Strong, Economical, and Efficient Mixture-of-Experts Language Model](https://arxiv.org/pdf/2405.04434) | `deepseek-v2` | planned |  |
| P15.3 | [DeepSeek-V3 Technical Report](https://arxiv.org/pdf/2412.19437) | `deepseek-v3-technical-report` | planned |  |
| P15.4 | [DeepSeek-V3.2: Pushing the Frontier of Open Large Language Models](https://arxiv.org/pdf/2512.02556) | `deepseek-v3-2` | planned |  |
| P15.5 | [DeepSeek-Prover-V2: Advancing Formal Mathematical Reasoning via Reinforcement Learning for Subgoal Decomposition](https://arxiv.org/pdf/2504.21801) | `deepseek-prover-v2` | planned |  |
| P15.6 | [DeepSeekMath-V2: Towards Self-Verifiable Mathematical Reasoning](https://arxiv.org/pdf/2511.22570) | `deepseekmath-v2` | planned |  |

### Section 16. DeepSeek — AI Infrastructure & Training Systems — 2024 → 2025

| ID | Paper | Output slug | Status | Ghi chú |
| --- | --- | --- | --- | --- |
| P16.1 | [Fire-Flyer AI-HPC: A Cost-Effective Software-Hardware Co-Design for Deep Learning](https://arxiv.org/pdf/2408.14158) | `fire-flyer-ai-hpc` | planned |  |
| P16.2 | [Insights into DeepSeek-V3: Scaling Challenges and Reflections on Hardware for AI Architectures](https://arxiv.org/pdf/2505.09343) | `insights-into-deepseek-v3` | planned |  |

### Section 17. DeepSeek — Frontier Architecture — 2026

| ID | Paper | Output slug | Status | Ghi chú |
| --- | --- | --- | --- | --- |
| P17.1 | [DeepSeek-V4: Towards Highly Efficient Million-Token Context Intelligence](https://arxiv.org/pdf/2606.19348) | `deepseek-v4` | planned | Link đã xác minh (Q-005) |
| P17.2 | [DeepSeek-V4.1-Flash: Pushing the Limits of KV Cache Compression](https://arxiv.org/pdf/2609.19969) | `deepseek-v4-1-flash` | planned | Link đã xác minh (Q-005) |

### Section 18. Efficient Sequence Modeling — 2023 → 2025

| ID | Paper | Output slug | Status | Ghi chú |
| --- | --- | --- | --- | --- |
| P18.1 | [RWKV: Reinventing RNNs for the Transformer Era](https://arxiv.org/pdf/2305.13048) | `rwkv` | planned | Thêm 2026-12-14: RNN tuyến tính song song-hoá được, đối trọng SSM |
| P18.2 | [Mamba: Linear-Time Sequence Modeling with Selective State Spaces](https://arxiv.org/pdf/2312.00752) | `mamba` | planned | Trùng P7.5 → 1 guide chung (DEC-005) |
| P18.3 | [Mamba-2: Transformers are SSMs](https://arxiv.org/pdf/2405.21060) | `mamba-2` | planned |  |
| P18.4 | [Jamba: A Hybrid Transformer-Mamba Language Model](https://arxiv.org/pdf/2403.19887) | `jamba` | planned |  |

### Section 19. LLM Training & Open-Weight Ecosystem — 2024 → 2025

| ID | Paper | Output slug | Status | Ghi chú |
| --- | --- | --- | --- | --- |
| P19.1 | [Phi-3 Technical Report: A Highly Capable Language Model Locally on Your Phone](https://arxiv.org/pdf/2404.14219) | `phi-3-technical-report` | planned |  |
| P19.2 | [DataComp-LM: In search of the next generation of training sets for language models](https://arxiv.org/pdf/2406.11794) | `datacomp-lm` | planned | Thêm 2026-12-14: data-centric benchmark cho training set mở |
| P19.3 | [Phi-4 Technical Report](https://arxiv.org/pdf/2412.08905) | `phi-4-technical-report` | planned |  |
| P19.4 | [OLMo 2: The First Truly Open, Fully Transparent Language Model Family](https://arxiv.org/pdf/2501.00656) | `olmo-2` | planned |  |
| P19.5 | [Qwen2.5-Coder Technical Report](https://arxiv.org/pdf/2409.12186) | `qwen2-5-coder-technical-report` | planned |  |

### Section 20. Multimodal Foundation Models — 2024 → 2025

| ID | Paper | Output slug | Status | Ghi chú |
| --- | --- | --- | --- | --- |
| P20.1 | [Qwen-VL: A Versatile Vision-Language Model for Understanding, Localization, Text Reading, and Beyond](https://arxiv.org/pdf/2308.12966) | `qwen-vl` | planned | Thêm 2026-12-14: thế hệ đầu lineage Qwen2-VL/Qwen2.5-VL |
| P20.2 | [InternVL: Scaling up Vision Foundation Models and Aligning for Generic Visual-Linguistic Tasks](https://arxiv.org/pdf/2312.14238) | `internvl` | planned |  |
| P20.3 | [LLaVA-NeXT: Improved Reasoning, OCR, and World Knowledge](https://llava-vl.github.io/blog/2024-01-30-llava-next/) | `llava-next` | planned | Link đã sửa → blog post gốc (Q-014, DEC-025); không có paper arXiv, tải về `paper.html` |
| P20.4 | [Qwen2-VL: Enhancing Vision-Language Model's Perception of the World at Any Resolution](https://arxiv.org/pdf/2409.12191) | `qwen2-vl` | planned |  |
| P20.5 | [Molmo and PixMo: Open Weights and Open Data for State-of-the-Art Vision-Language Models](https://arxiv.org/pdf/2409.17146) | `molmo` | planned | Thêm 2026-12-14: open weights + open data đối trọng model đóng |
| P20.6 | [Qwen2.5-VL Technical Report](https://arxiv.org/pdf/2502.13923) | `qwen2-5-vl-technical-report` | planned |  |
| P20.7 | [MAmmoTH-VL: Eliciting Multimodal Reasoning with Instruction Tuning at Scale](https://aclanthology.org/2025.acl-long.680.pdf) | `mammoth-vl` | planned |  |

## Việc cần làm để đạt mục tiêu project

- [x] Phase 0: bootstrap context.
- [ ] M1: P1.1 guide hoàn thành theo `prompt.md` mới + rà `guide.md`.
- [ ] Section 1: 0/14 completed.
- [ ] Giải quyết/ghi nhận các open question có priority `high` trong `questions.md` trước khi tới paper liên quan.
- [ ] Hoàn thành Section 1 → 20.
