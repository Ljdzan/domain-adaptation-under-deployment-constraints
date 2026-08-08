# Method index

This index follows the mechanism-level taxonomy in the manuscript. **Ref.** is the numeric reference in the manuscript compiled on 2026-08-04; the bibliography key in parentheses is the stable identifier used by the source manuscript.

An em dash in the code column means that an author- or institution-maintained implementation was not verified during curation. It does not mean that no implementation exists.

## A. Statistical and adversarial feature alignment

| Method | Year | Ref. | Primary setting | Paper | Official code/project |
|---|---:|---:|---|---|---|
| Asymmetric Kernel Transform | 2011 | [8] (`ref6`) | Classical UDA | *What You Saw Is Not What You Get: Domain Adaptation Using Asymmetric Kernel Transforms* | - |
| TCA | 2011 | [9] (`ref7`) | Classical UDA | *Domain Adaptation via Transfer Component Analysis* | - |
| DAN | 2015 | [10] (`ref8`) | MMD-based UDA | [Learning Transferable Features with Deep Adaptation Networks](https://proceedings.mlr.press/v37/long15.html) | [thuml/DAN](https://github.com/thuml/DAN) |
| Deep CORAL | 2016 | [11] (`ref10`) | Moment matching | [Deep CORAL: Correlation Alignment for Deep Domain Adaptation](https://github.com/VisionLearningGroup/CORAL) | [VisionLearningGroup/CORAL](https://github.com/VisionLearningGroup/CORAL) |
| DANN | 2016 | [12] (`ref11`) | Adversarial UDA | [Domain-Adversarial Training of Neural Networks](https://jmlr.org/papers/v17/15-239.html) | [GRAAL-Research experiment code](https://github.com/GRAAL-Research/domain_adversarial_neural_network) (shallow implementation) |
| ADDA | 2017 | [13] (`ref12`) | Adversarial UDA | [Adversarial Discriminative Domain Adaptation](https://openaccess.thecvf.com/content_cvpr_2017/html/Tzeng_Adversarial_Discriminative_Domain_CVPR_2017_paper.html) | - |
| CDAN | 2018 | [14] (`ref13`) | Conditional adversarial UDA | [Conditional Adversarial Domain Adaptation](https://proceedings.neurips.cc/paper/2018/hash/ab88b15733f543179858600245108dd8-Abstract.html) | [thuml/CDAN](https://github.com/thuml/CDAN) |
| MCD | 2018 | [15] (`ref14`) | Classifier-discrepancy UDA | [Maximum Classifier Discrepancy for Unsupervised Domain Adaptation](https://openaccess.thecvf.com/content_cvpr_2018/html/Saito_Maximum_Classifier_Discrepancy_CVPR_2018_paper.html) | [mil-tokyo/MCD_DA](https://github.com/mil-tokyo/MCD_DA) |
| DIRT-T | 2018 | [16] (`ref15`) | Decision-boundary refinement | [A DIRT-T Approach to Unsupervised Domain Adaptation](https://arxiv.org/abs/1802.08735) | - |
| DSN | 2016 | [17] (`ref78`) | Shared/private representations | *Domain Separation Networks* | - |
| OT for DA | 2016 | [18] (`ref16`) | Optimal-transport UDA | *Optimal Transport for Domain Adaptation* | - |
| DeepJDOT | 2018 | [19] (`ref17`) | Deep optimal transport | [DeepJDOT: Deep Joint Distribution Optimal Transport for Unsupervised Domain Adaptation](https://arxiv.org/abs/1803.10081) | [bbdamodaran/deepJDOT](https://github.com/bbdamodaran/deepJDOT) |
| AdaBN | 2018 | [104] (`ref101`) | Normalization-statistics adaptation | *Adaptive Batch Normalization for Practical Domain Adaptation* | - |
| GFK | 2012 | [106] (`ref95`) | Subspace/geodesic alignment | *Geodesic Flow Kernel for Unsupervised Domain Adaptation* | - |
| Subspace Alignment | 2013 | [107] (`ref96`) | Subspace alignment | *Unsupervised Visual Domain Adaptation Using Subspace Alignment* | - |
| CORAL | 2016 | [108] (`ref97`) | Covariance alignment | *Return of Frustratingly Easy Domain Adaptation* | - |
| RTN | 2016 | [109] (`ref98`) | Residual transfer | *Unsupervised Domain Adaptation with Residual Transfer Networks* | [thuml/Xlearn](https://github.com/thuml/Xlearn) (archived/obsolete collection) |
| MADA | 2018 | [110] (`ref99`) | Multi-adversarial UDA | [Multi-Adversarial Domain Adaptation](https://ojs.aaai.org/index.php/AAAI/article/view/11767) | [thuml/MADA](https://github.com/thuml/MADA) |
| DA Faster R-CNN | 2018 | [111] (`ref102`) | Object detection | [Domain Adaptive Faster R-CNN for Object Detection in the Wild](https://openaccess.thecvf.com/content_cvpr_2018/html/Chen_Domain_Adaptive_Faster_CVPR_2018_paper.html) | [yuhuayc/da-faster-rcnn](https://github.com/yuhuayc/da-faster-rcnn) |
| FCNs in the Wild | 2018 | [112] (`ref103`) | Semantic segmentation | *Fully Convolutional Adaptation Networks for Semantic Segmentation* | - |
| SSRT | 2022 | [113] (`ref106`) | Transformer UDA | [Safe Self-Refinement for Transformer-Based Domain Adaptation](https://openaccess.thecvf.com/content/CVPR2022/html/Sun_Safe_Self-Refinement_for_Transformer-Based_Domain_Adaptation_CVPR_2022_paper.html) | [tsun/SSRT](https://github.com/tsun/SSRT) |
| DRCN | 2016 | [114] (`ref100`) | Reconstruction-classification UDA | [Deep Reconstruction-Classification Networks for Unsupervised Domain Adaptation](https://arxiv.org/abs/1607.03516) | [ghif/drcn](https://github.com/ghif/drcn) |
| ADVENT | 2019 | [115] (`ref104`) | Output-space segmentation UDA | [ADVENT: Adversarial Entropy Minimization for Domain Adaptation in Semantic Segmentation](https://openaccess.thecvf.com/content_CVPR_2019/html/Vu_ADVENT_Adversarial_Entropy_Minimization_for_Domain_Adaptation_in_Semantic_Segmentation_CVPR_2019_paper.html) | [valeoai/ADVENT](https://github.com/valeoai/ADVENT) |
| CaCo | 2022 | [116] (`ref105`) | Category contrast | [Category Contrast for Unsupervised Domain Adaptation in Visual Tasks](https://openaccess.thecvf.com/content/CVPR2022/html/Huang_Category_Contrast_for_Unsupervised_Domain_Adaptation_in_Visual_Tasks_CVPR_2022_paper.html) | [jxhuang0508/CaCo](https://github.com/jxhuang0508/CaCo) |
| CFA | 2022 | [117] (`ref107`) | Test-time class-conditional alignment | [Robustifying Vision Transformer without Retraining from Scratch by Test-Time Class Conditional Feature Alignment](https://www.ijcai.org/proceedings/2022/141) | [kojima-takeshi188/CFA](https://github.com/kojima-takeshi188/CFA) |
| Hierarchical masked dual-adversarial DA | 2025 | [118] (`ref20`) | Multi-source remote sensing | *Unsupervised Domain Adaptation with Hierarchical Masked Dual-Adversarial Network for End-to-End Classification of Multisource Remote Sensing Data* | - |

## B. Pixel-level and generative transformation

| Method | Year | Ref. | Primary setting | Paper | Official code/project |
|---|---:|---:|---|---|---|
| CycleGAN | 2017 | [21] (`ref21`) | Unpaired translation | [Unpaired Image-to-Image Translation Using Cycle-Consistent Adversarial Networks](https://openaccess.thecvf.com/content_ICCV_2017/html/Zhu_Unpaired_Image-To-Image_Translation_ICCV_2017_paper.html) | [pytorch-CycleGAN-and-pix2pix](https://github.com/junyanz/pytorch-CycleGAN-and-pix2pix) |
| CyCADA | 2018 | [22] (`ref22`) | Task-aware translation DA | [CyCADA: Cycle-Consistent Adversarial Domain Adaptation](https://proceedings.mlr.press/v80/hoffman18a.html) | [jhoffman/cycada_release](https://github.com/jhoffman/cycada_release) |
| FDA | 2020 | [23] (`ref23`) | Fourier/style adaptation | [FDA: Fourier Domain Adaptation for Semantic Segmentation](https://openaccess.thecvf.com/content_CVPR_2020/html/Yang_FDA_Fourier_Domain_Adaptation_for_Semantic_Segmentation_CVPR_2020_paper.html) | [YanchaoYang/FDA](https://github.com/YanchaoYang/FDA) |
| 3C-GAN | 2020 | Not mapped | Source-free generation | [Model Adaptation: Unsupervised Domain Adaptation Without Source Data](https://openaccess.thecvf.com/content_CVPR_2020/html/Li_Model_Adaptation_Unsupervised_Domain_Adaptation_Without_Source_Data_CVPR_2020_paper.html) | - |
| SimGAN | 2017 | [119] (`ref114`) | Simulated-to-real refinement | *Learning from Simulated and Unsupervised Images through Adversarial Training* | - |
| Domain Randomization | 2017 | [121] (`ref115`) | Simulation-to-real | *Domain Randomization for Transferring Deep Neural Networks from Simulation to the Real World* | - |
| DeepInversion | 2020 | [122] (`ref116`) | Source reconstruction/data-free transfer | [Dreaming to Distill: Data-Free Knowledge Transfer via DeepInversion](https://research.nvidia.com/publication/2020-06_dreaming-distill-data-free-knowledge-transfer-deepinversion) | [NVlabs/DeepInversion](https://github.com/NVlabs/DeepInversion) |
| Diffusion-guided SFDA | 2024 | [123] (`ref117`) | Source-free generation | [Source-Free Domain Adaptation with Diffusion-Guided Source Data Generation](https://arxiv.org/abs/2402.04929) | - |
| DDA / Back to the Source | 2023 | [124] (`ref118`) | Diffusion-driven TTA | [Back to the Source: Diffusion-Driven Adaptation to Test-Time Corruption](https://openaccess.thecvf.com/content/CVPR2023/html/Gao_Back_to_the_Source_Diffusion-Driven_Adaptation_To_Test-Time_Corruption_CVPR_2023_paper.html) | [shiyegao/DDA](https://github.com/shiyegao/DDA) |
| GDA | 2024 | [125] (`ref119`) | Diffusion-based robust TTA | [GDA: Generalized Diffusion for Robust Test-Time Adaptation](https://openaccess.thecvf.com/content/CVPR2024/html/Tsai_GDA_Generalized_Diffusion_for_Robust_Test-Time_Adaptation_CVPR_2024_paper.html) | - |
| SDA / Everything to the Synthetic | 2025 | [126] (`ref120`) | Synthetic-domain TTA | [Everything to the Synthetic: Diffusion-driven Test-time Adaptation via Synthetic-Domain Alignment](https://openaccess.thecvf.com/content/CVPR2025/html/Guo_Everything_to_the_Synthetic_Diffusion-Driven_Test-Time_Adaptation_via_Synthetic-Domain_Alignment_CVPR_2025_paper.html) | [SHI-Labs implementation](https://github.com/SHI-Labs/Diffusion-Driven-Test-Time-Adaptation-via-Synthetic-Domain-Alignment) |
| PDA | 2024 | [132] (`ref153`) | Progressive segmentation DA | [PDA: Progressive Domain Adaptation for Semantic Segmentation](https://www.sciencedirect.com/science/article/pii/S0950705123009292) | [seabearlmx/PDA](https://github.com/seabearlmx/PDA) |
| ML-FSDA | 2024 | [133] (`ref154`) | Frequency-aware segmentation DA | *Preserving Label-Related Domain-Specific Information for Cross-Domain Semantic Segmentation* | - |
| Frequency-adaptive optical-SAR hybrid | 2026 | [134] (`ref157`) | Cross-modal re-identification | *Frequency-Adaptive Disentanglement and Topological Graph Alignment for Cross-Modal Optical-SAR Ship Re-Identification* | - |

## C. Self-referential adaptation

### Source-free domain adaptation

| Method | Year | Ref. | Primary setting | Paper | Official code/project |
|---|---:|---:|---|---|---|
| SHOT | 2020 | [24] (`ref24`) | Closed-set SFDA | [Do We Really Need to Access the Source Data? Source Hypothesis Transfer for Unsupervised Domain Adaptation](https://proceedings.mlr.press/v119/liang20a.html) | [tim-learn/SHOT](https://github.com/tim-learn/SHOT) |
| Universal SFDA | 2020 | [25] (`ref25`) | Universal SFDA | [Universal Source-Free Domain Adaptation](https://openaccess.thecvf.com/content_CVPR_2020/html/Kundu_Universal_Source-Free_Domain_Adaptation_CVPR_2020_paper.html) | [val-iisc/usfda](https://github.com/val-iisc/usfda) (archived project redirect) |
| SFDA for semantic segmentation | 2021 | [26] (`ref26`) | Segmentation SFDA | [Source-Free Domain Adaptation for Semantic Segmentation](https://arxiv.org/abs/2103.16372) | - |
| Uncertainty-controlled SFDA | 2025 | [27] (`ref28`) | SFDA/uncertainty control | *Revisiting Source-Free Domain Adaptation: a New Perspective via Uncertainty Control* | - |
| LEAD | 2024 | [77] (`ref71`) | Universal SFDA | *LEAD: Learning Decomposition for Source-Free Universal Domain Adaptation* | - |
| GLC / Upcycling Models | 2023 | [137] (`ref123`) | Domain and category shift | [Upcycling Models under Domain and Category Shift](https://openaccess.thecvf.com/content/CVPR2023/html/Qu_Upcycling_Models_Under_Domain_and_Category_Shift_CVPR_2023_paper.html) | [ispc-lab/GLC](https://github.com/ispc-lab/GLC) |

### Test-time, continual, and streaming adaptation

| Method | Year | Ref. | Primary setting | Paper | Official code/project |
|---|---:|---:|---|---|---|
| Tent | 2020 | [28] (`ref29`) | Test-time entropy minimization | [Tent: Fully Test-Time Adaptation by Entropy Minimization](https://openreview.net/forum?id=uXl3bZLkr3c) | [DequanWang/tent](https://github.com/DequanWang/tent) |
| CoTTA | 2022 | [29] (`ref30`) | Continual TTA | [Continual Test-Time Domain Adaptation](https://openaccess.thecvf.com/content/CVPR2022/html/Wang_Continual_Test-Time_Domain_Adaptation_CVPR_2022_paper.html) | [qinenergy/cotta](https://github.com/qinenergy/cotta) |
| EATA | 2022 | [30] (`ref31`) | Efficient/reliable TTA | [Efficient Test-Time Model Adaptation without Forgetting](https://proceedings.mlr.press/v162/niu22a.html) | [mr-eggplant/EATA](https://github.com/mr-eggplant/EATA) |
| LAME | 2022 | [31] (`ref32`) | Parameter-free online TTA | [Parameter-Free Online Test-Time Adaptation](https://openaccess.thecvf.com/content/CVPR2022/html/Boudiaf_Parameter-Free_Online_Test-Time_Adaptation_CVPR_2022_paper.html) | [fiveai/LAME](https://github.com/fiveai/LAME) |
| SAR | 2025 | [32] (`ref33`) | Sharpness-aware TTA | [Adapt in the Wild: Test-Time Entropy Minimization with Sharpness and Feature Regularization](https://arxiv.org/abs/2509.04977) | [mr-eggplant/SAR](https://github.com/mr-eggplant/SAR) |
| EcoTTA | 2023 | [33] (`ref34`) | Memory-efficient continual TTA | [EcoTTA: Memory-Efficient Continual Test-Time Adaptation Via Self-Distilled Regularization](https://openaccess.thecvf.com/content/CVPR2023/html/Song_EcoTTA_Memory-Efficient_Continual_Test-Time_Adaptation_via_Self-Distilled_Regularization_CVPR_2023_paper.html) | - |
| MEMO | 2022 | [34] (`ref35`) | Adaptation and augmentation | [Memo: Test Time Robustness Via Adaptation and Augmentation](https://openreview.net/forum?id=XrGEkCOREX2) | [zhangmarvin/memo](https://github.com/zhangmarvin/memo) |
| TTT | 2020 | [35] (`ref36`) | Test-time self-supervision | *Test-Time Training with Self-Supervision for Generalization under Distribution Shifts* | - |
| SoTTA | 2023 | [36] (`ref37`) | Noisy-stream TTA | [SoTTA: Robust Test-Time Adaptation on Noisy Data Streams](https://proceedings.neurips.cc/paper_files/paper/2023/hash/2da53cd1abdae59150e35f4693834f32-Abstract-Conference.html) | [taeckyung/SoTTA](https://github.com/taeckyung/SoTTA) |
| RoTTA | 2023 | [37] (`ref38`) | Dynamic-scenario TTA | [Robust Test-Time Adaptation in Dynamic Scenarios](https://openaccess.thecvf.com/content/CVPR2023/html/Yuan_Robust_Test-Time_Adaptation_in_Dynamic_Scenarios_CVPR_2023_paper.html) | [BIT-DA/RoTTA](https://github.com/BIT-DA/RoTTA) |
| TTAC | 2022 | [38] (`ref39`) | Sequential anchored-clustering TTA | [Revisiting Realistic Test-Time Training: Sequential Inference and Adaptation by Anchored Clustering](https://proceedings.neurips.cc/paper_files/paper/2022/hash/6fcc2190f456464160921e98393bf50e-Abstract-Conference.html) | [Gorilla-Lab-SCUT/TTAC](https://github.com/Gorilla-Lab-SCUT/TTAC) |
| Conjugate pseudo-label TTA | 2022 | [39] (`ref40`) | Pseudo-label TTA | [Test-Time Adaptation via Conjugate Pseudo-Labels](https://proceedings.neurips.cc/paper_files/paper/2022/hash/28e9eff897f98372409b40ae1ed3ea4c-Abstract-Conference.html) | [locuslab/tta_conjugate](https://github.com/locuslab/tta_conjugate) |
| NOTE | 2022 | [40] (`ref41`) | Shift-agnostic regularization | *Improving Test-Time Adaptation via Shift-Agnostic Weight Regularization and Nearest Source Prototypes* | - |
| MSLC-TSD | 2023 | [41] (`ref42`) | Feature alignment/uniformity TTA | [Feature Alignment and Uniformity for Test Time Adaptation](https://openaccess.thecvf.com/content/CVPR2023/html/Wang_Feature_Alignment_and_Uniformity_for_Test_Time_Adaptation_CVPR_2023_paper.html) | [SakurajimaMaiii/TSD](https://github.com/SakurajimaMaiii/TSD) |
| Continual TTA framework | 2024 | [42] (`ref43`) | Discriminability/generalizability balance | *A Versatile Framework for Continual Test-Time Domain Adaptation: Balancing Discriminability and Generalizability* | - |
| Cross-device collaborative TTA | 2024 | [85] (`ref94`) | Distributed TTA | *Cross-Device Collaborative Test-Time Adaptation* | - |
| L-TTA | 2024 | [105] (`ref140`) | Lightweight stem-layer TTA | [L-TTA: Lightweight Test-Time Adaptation Using a Versatile Stem Layer](https://proceedings.neurips.cc/paper_files/paper/2024/hash/458d9f2dd5c7565af60143630dc62f10-Abstract-Conference.html) | [janus103/L_TTA](https://github.com/janus103/L_TTA) |
| TTT-MAE | 2022 | [136] (`ref122`) | Masked-autoencoder TTT | [Test-Time Training with Masked Autoencoders](https://yossigandelsman.github.io/ttt_mae/index.html) | [yossigandelsman/test_time_training_mae](https://github.com/yossigandelsman/test_time_training_mae) |
| Self-ensembling DA | 2018 | [138] (`ref83`) | Teacher-student consistency | [Self-Ensembling for Visual Domain Adaptation](https://arxiv.org/abs/1706.05208) | [Britefury/self-ensemble-visual-domain-adapt](https://github.com/Britefury/self-ensemble-visual-domain-adapt) |
| FOA | 2024 | [143] (`ref151`) | Forward-only TTA | [Test-Time Model Adaptation with Only Forward Passes](https://proceedings.mlr.press/v235/niu24a.html) | [mr-eggplant/FOA](https://github.com/mr-eggplant/FOA) |
| SNAP | 2025 | [144] (`ref152`) | Sparse-update/low-latency TTA | [SNAP: Low-Latency Test-Time Adaptation with Sparse Updates](https://papers.nips.cc/paper_files/paper/2025/hash/820e42f39773c6cbbd875553db45658f-Abstract-Conference.html) | [chahh9808/SNAP](https://github.com/chahh9808/SNAP) |

## D. Foundation-model interface adaptation

| Method/interface | Year | Ref. | Primary setting | Paper | Official code/project |
|---|---:|---:|---|---|---|
| CoCoOp | 2022 | [57] (`ref58`) | Conditional text prompting | [Conditional Prompt Learning for Vision-Language Models](https://openaccess.thecvf.com/content/CVPR2022/html/Zhou_Conditional_Prompt_Learning_for_Vision-Language_Models_CVPR_2022_paper.html) | [KaiyangZhou/CoOp](https://github.com/KaiyangZhou/CoOp) |
| VPT | 2022 | [58] (`ref59`) | Visual prompt tuning | [Visual Prompt Tuning](https://www.ecva.net/papers/eccv_2022/papers_ECCV/html/4175_ECCV_2022_paper.php) | [KMnP/vpt](https://github.com/KMnP/vpt) |
| LoRA | 2022 | [59] (`ref60`) | Low-rank interface tuning | [LoRA: Low-Rank Adaptation of Large Language Models](https://openreview.net/forum?id=nZeVKeeFYf9) | [microsoft/LoRA](https://github.com/microsoft/LoRA) |
| CLIP-Adapter | 2024 | [60] (`ref61`) | Feature adapters | [CLIP-Adapter: Better Vision-Language Models with Feature Adapters](https://link.springer.com/article/10.1007/s11263-023-01891-x) | [gaopengcuhk/CLIP-Adapter](https://github.com/gaopengcuhk/CLIP-Adapter) |
| TPT | 2022 | [61] (`ref62`) | Test-time prompt tuning | [Test-Time Prompt Tuning for Zero-Shot Generalization in Vision-Language Models](https://proceedings.neurips.cc/paper_files/paper/2022/hash/5bf2b802e24106064dc547ae9283bb0c-Abstract-Conference.html) | [azshue/TPT](https://github.com/azshue/TPT) |
| Multimodal reliability-bias TTA | 2024 | [63] (`refa2`) | Multimodal TTA | *Test-Time Adaptation Against Multi-Modal Reliability Bias* | - |
| TDA (Figure 5: CLIP-TTA) | 2024 | [68] (`ref64`) | Training-free VLM TTA/cache | [Efficient Test-Time Adaptation of Vision-Language Models](https://openaccess.thecvf.com/content/CVPR2024/html/Karmanov_Efficient_Test-Time_Adaptation_of_Vision-Language_Models_CVPR_2024_paper.html) | [kdiAAA/TDA](https://github.com/kdiAAA/TDA) |
| VPTTA | 2024 | [69] (`ref65`) | Prompt-based medical continual TTA | [Each Test Image Deserves a Specific Prompt: Continual Test-Time Adaptation for 2D Medical Image Segmentation](https://openaccess.thecvf.com/content/CVPR2024/html/Chen_Each_Test_Image_Deserves_A_Specific_Prompt_Continual_Test-Time_Adaptation_for_CVPR_2024_paper.html) | [Chen-Ziyang/VPTTA](https://github.com/Chen-Ziyang/VPTTA) |
| Noisy VLM TTA | 2025 | [70] (`ref66`) | Noisy test streams/VLM | *Noisy Test-Time Adaptation in Vision-Language Models* | - |
| Frozen multimodal FM SFDA | 2024 | [76] (`ref70`) | Source-free multimodal FM | *Source-Free Domain Adaptation with Frozen Multimodal Foundation Model* | - |
| DAPL | 2023 | [80] (`ref75`) | Prompt learning for DA | *Domain Adaptation via Prompt Learning* | - |
| AD-CLIP | 2023 | [81] (`ref76`) | Prompt-space DA | *AD-CLIP: Adapting Domains in Prompt Space Using CLIP* | - |
| PODA | 2023 | [89] (`ref72`) | Prompt-driven zero-shot DA | *PODA: Prompt-Driven Zero-Shot Domain Adaptation* | - |
| Domain-Agnostic Mutual Prompting | 2024 | [90] (`ref79`) | Unsupervised DA/prompting | *Domain-Agnostic Mutual Prompting for Unsupervised Domain Adaptation* | - |
| Unified language-driven ZSDA | 2024 | [91] (`ref80`) | Zero-shot DA | *Unified Language-Driven Zero-Shot Domain Adaptation* | - |
| PADCLIP | 2023 | [92] (`ref81`) | CLIP-based UDA | *PADCLIP: Pseudo-Labeling with Adaptive Debiasing in CLIP for Unsupervised Domain Adaptation* | - |
| Visual Domain Prompt | 2023 | [93] (`ref82`) | Continual TTA/visual prompts | *Decorate the Newcomers: Visual Domain Prompt for Continual Test-Time Adaptation* | - |
| VFM4UDASS | 2026 | [141] (`ref155`) | Foundation-model segmentation DA | [Rethinking Domain Adaptive Semantic Segmentation with Vision Foundation Models](https://doi.org/10.1109/TMM.2026.3687760) | [seabearlmx/VFM4UDASS](https://github.com/seabearlmx/VFM4UDASS) |
| CISC | 2026 | [142] (`ref156`) | Interface calibration/segmentation DA | [Cascaded Interaction and Selective Calibration for Unsupervised Domain Adaptive Semantic Segmentation in Urban Scenes](https://www.sciencedirect.com/science/article/pii/S0957417426008006) | [seabearlmx/CISC](https://github.com/seabearlmx/CISC) |
| R-TPT | 2025 | [145] (`ref125`) | Robust test-time prompt tuning | *R-TPT: Improving Adversarial Robustness of Vision-Language Models through Test-Time Prompt Tuning* | - |
| Black-box TPT | 2025 | [146] (`ref126`) | Black-box prompt tuning | *Black-Box Test-Time Prompt Tuning for Vision-Language Models* | - |

## Browse by deployment regime

The tables above use one dominant paradigm. The following cross-index highlights compound settings.

### Open, partial, and universal label spaces

| Method | Ref. | Setting |
|---|---:|---|
| PADA | [45] (`ref46`) | Partial DA |
| Open Set Domain Adaptation by Backpropagation | [46] (`ref47`) | Open-set DA |
| Geometric Anchor Correspondence Mining | [47] (`ref48`) | Universal DA |
| Learning to Detect Open Classes for Universal DA | [48] (`ref49`) | Universal DA |
| Open-set SFDA | [49] (`ref50`) | Open-set source-free DA |
| Universal SFDA | [25] (`ref25`) | Universal source-free DA |
| LEAD | [77] (`ref71`) | Universal source-free DA |
| OpenMax | [103] (`ref92`) | Open-set recognition baseline used as a cross-cutting anchor |

### Multi-source, federated, and semi-supervised settings

| Method | Ref. | Setting |
|---|---:|---|
| M3SDA | [75] (`ref69`) | Multi-source DA |
| CONTRAST | [97] (`ref93`) | Continual multi-source adaptation |
| Pseudo Target Domain | [98] (`ref128`) | Multi-source UDA |
| Subspace Identification | [99] (`ref129`) | Multi-source DA |
| FedBN | [86] (`ref130`) | Federated/non-IID feature shift |
| Federated normalization and regularization | [87] (`ref131`) | Federated domain generalization |
| Federated feature diversification and adaptation | [88] (`ref132`) | Federated domain generalization |
| MME | [74] (`ref77`) | Semi-supervised DA |

## Foundations and supporting resources

These works support the mechanisms or evaluation framework but are not listed as standalone DA methods in the four main tables.

| Role | Examples from the manuscript |
|---|---|
| Statistical/geometry foundations | MMD [73] (`ref68`), Sinkhorn distance [20] (`ref18`), unbalanced OT [102] (`ref91`) |
| Generative foundations | GAN [120] (`ref113`), DDPM [127] (`ref108`), score-based models [128] (`ref109`), latent diffusion [129] (`ref110`), DDIM [131] (`ref112`) |
| Foundation-model priors | CLIP [55] (`ref56`), MAE [135] (`ref121`), DINO [139] (`ref149`), SAM [140] (`ref150`) |
| Protocol/evaluation studies | On Pitfalls of TTA [43] (`ref44`), reliable UDA model selection [82] (`ref127`), UDA validation benchmark [83] (`ref136`), SKADA-Bench [149] (`ref146`), UDA-Bench [150] (`ref147`) |

## Known naming and mapping notes

- **3C-GAN:** displayed in Figure 5, but no bibliography key currently maps to its paper. It is therefore listed without a manuscript reference number.
- **EATA:** the canonical acronym for `ref31`; the index does not use the Figure 5 spelling `EATE`.
- **TDA / CLIP-TTA:** Figure 5 uses the descriptive label `CLIP-TTA`; `ref64` is the TDA paper.
- **DINO-FT:** treated as a fine-tuning baseline over the DINO prior. `ref149` is the DINO foundation paper, not a separate algorithm named DINO-FT.
- **CoCoOp:** `ref58` is CoCoOp. The current bibliography does not contain a separate CoOp entry.
