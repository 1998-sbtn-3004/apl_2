For realtime object detection, RF-DETR from Roboflow stands out as the top choice due to its transformer-based architecture delivering state-of-the-art accuracy at low latency, such as 54.7% mAP on COCO with 4.52ms on T4 GPU for the medium variant. Among YOLO models from Ultralytics, YOLOv11 and YOLOv12 offer excellent speed-accuracy trade-offs, with YOLOv11-N at 37.4% mAP and 2.49ms latency, and YOLOv12-N at 40.6% mAP with 1.64ms.[Roboflow Comparison][RF-DETR Benchmarks]

## YOLO Models

YOLOv11 provides real-time performance across variants, with the nano model achieving over 170 FPS on GPU for applications like delivery vehicle detection. YOLOv12 advances this with attention mechanisms like Area Attention, yielding 52.5% mAP for the medium variant at 4.86ms latency while maintaining high efficiency. YOLOv10 emphasizes end-to-end detection, running 1.8x faster than RT-DETR-R18 at similar accuracy with fewer parameters.[arxiv YOLOv10][Asian Journal of Research in Computer Science][DigitalOcean][Roboflow Comparison]

## Other Leading Models

RTMDet from OpenMMLab hits 52.8% AP on COCO at 300+ FPS on NVIDIA 3090, ideal for high-throughput scenarios via its lightweight backbone and dynamic label assignment. YOLO-NAS from Deci AI (now NVIDIA) excels in quantized INT8 mode for edge devices, offering superior accuracy-latency balance over YOLOv8.[arxiv RTMDet][Labellerr][Roboflow Comparison]

## Model Comparison

| Model | COCO mAP (Medium) | Latency (ms, T4/NV) | Strengths |
| :-- | :-- | :-- | :-- |
| RF-DETR-M | 54.7% | 4.52 (T4) | Domain adaptability, end-to-end [RF-DETR Benchmarks] |
| YOLOv11-M | 48.6% | 5.13 (T4) | Balanced, easy deployment [RF-DETR Benchmarks] |
| YOLOv12-M | 52.5% | 4.86 | Attention efficiency [Roboflow Comparison] |
| RTMDet-L | 51.2% | <3.3 (3090) | Extreme FPS [Roboflow Comparison] |
| YOLO-NAS | ~50% (est.) | Low (INT8) | Quantization-friendly [Labellerr] |

Select based on hardware: RF-DETR or YOLOv12 for GPUs, RTMDet for max speed, YOLO-NAS for edge.[Roboflow Comparison]
<span style="display:none">[hitechbpo][Ultralytics YOLOv11 Comparison][Roboflow YOLO guide][Ultralytics Models][ensun Object Detection][DigitalOcean Model Evaluation][Reddit][encord YOLO]</span>


[Roboflow Comparison]: https://blog.roboflow.com/best-object-detection-models/

[RF-DETR Benchmarks]: https://rfdetr.roboflow.com/1.3.0/learn/benchmarks/

[arxiv YOLOv10]: https://arxiv.org/abs/2405.14458

[Asian Journal of Research in Computer Science]: https://journalajrcos.com/index.php/AJRCOS/article/view/532

[DigitalOcean]: https://www.digitalocean.com/community/tutorials/yolov12-next-big-leap-in-object-detection

[arxiv RTMDet]: https://arxiv.org/abs/2212.07784

[Labellerr]: https://www.labellerr.com/blog/ultimate-yolo-nas-guide/

[Reddit]: https://www.reddit.com/r/computervision/comments/1jzuecp/which_is_the_best_model_to_for_object/

[encord YOLO]: https://encord.com/blog/yolo-object-detection-guide/

[hitechbpo]: https://www.hitechbpo.com/blog/top-object-detection-models.php

[Ultralytics YOLOv11 Comparison]: https://www.ultralytics.com/blog/comparing-ultralytics-yolo11-vs-previous-yolo-models

[Roboflow YOLO guide]: https://blog.roboflow.com/guide-to-yolo-models/

[Ultralytics Models]: https://docs.ultralytics.com/models/

[ensun Object Detection]: https://ensun.io/search/object-detection

[DigitalOcean Model Evaluation]: https://www.digitalocean.com/community/tutorials/best-object-detection-models-guide

