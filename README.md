# CMPE 401 – Advanced Object Detection with YOLO
# Author - Gabriela Gomez

# CMPE 401 - Instructor-defined Project 1
**Design, Optimization, and Comparative Evaluation of Modern YOLO Models for Real-World Object Detection**

---

# 1. Project Overview
This project evaluates the performance of modern YOLO models (YOLO11n, YOLO11s, YOLOv8n, YOLOv5n) on the VisDrone dataset.  
Focus:
- Real-time detection
- Small object accuracy
- Model comparison

---

# 2. Dataset
VisDrone Dataset – small, dense, real-world scenes.  
Subset used: Image Detection   

Key Characteristics:
- High object density  
- Small object sizes  
- Complex urban environments  

---

# 3. Structured Experimental Design 

# Experiment 1 – Effect of Training Epochs
Information found in 

| Model    | Epochs | Img Size | mAP50 | mAP50-95 | Precision | Recall |
|----------|--------|----------|-------|----------|-----------|--------|
| YOLO11n  |   20   |    640   | 0.284 |  0.162   |   0.387   | 0.292  |
| YOLO11n  |   50   |    640   | 0.309 |  0.179   |   0.424   | 0.313  |

### YOLO11n – 50 Epochs Results
![YOLO11n 50 Epochs Results](plots/yolo11n_50_results.png)

### YOLO11n – 20 Epochs Results
![YOLO11n 20 Epochs Results](plots/yolo11n_20_results.png)

(Excel results file in /xsheets folder)
**Results Analysis:**  
Increasing the number of epochs from 20 to 50 improved all performance metrics.  
The mAP50 increased from 0.284 to 0.309, while precision improved from 0.387 to 0.424 and recall from 0.292 to 0.313.  

This indicates that the model benefited from longer training and achieved better convergence.  
The steady improvement in performance across epochs suggests that the 20-epoch model was undertrained, while the 50-epoch model provides a more optimal balance between accuracy and training time.

---

### Experiment 2 – Effect of Model Size

| Model    | Epochs | Img Size | mAP50 | mAP50-95 | Precision | Recall |
|----------|--------|----------|-------|----------|-----------|--------|
| YOLO11n  |   20   |    640   | 0.284 |  0.162   |   0.387   | 0.292  |
| YOLO11s  |   20   |    640   | 0.379 |  0.228   |   0.476   | 0.371  |

### YOLO11n – 20 Epochs Results
![YOLO11n 20 Epochs Results](plots/yolo11n_20_results.png)

### YOLO11s – 20 Epochs Results
![YOLO11s 20 Epochs Results](plots/yolo11s_20_results.png)

(Excel results file in /xsheets folder)
**Results Analysis:**  
YOLO11s outperforms YOLO11n across all metrics, showing that a larger model improves detection accuracy. This is due to its higher capacity to learn more complex features, especially for harder cases like small objects. However, this comes with increased computational cost, highlighting the trade-off between accuracy and efficiency.

---

# 4. Iterative Model Improvement (Part IV)

**Baseline:** YOLO11n, 20 epochs, 640 img size  
**Modification:** Increase epochs to 50  
**Evaluation:** Higher mAP, improved convergence  
**Conclusion:** Increasing training duration mitigates underfitting on the complex VisDrone dataset.

| Model              | Epochs | Img Size | mAP50 | mAP50-95 | Precision | Recall |
|--------------------|--------|----------|-------|----------|-----------|--------|
| YOLO11n (baseline) | 20     | 640      | 0.284 | 0.162    | 0.387     | 0.292  |
| YOLO11n (improved) | 50     | 640      | 0.309 | 0.179    | 0.424     | 0.313  |

(Excel results file in /xsheets folder)
### Observation
- Increasing epochs improved overall performance across all metrics  
- mAP, precision, and recall all increased after longer training  
- Loss curves show better convergence at 50 epochs  
- The model shows reduced underfitting with more training time

### Conclusion
Increasing training epochs improves YOLO11n performance on the VisDrone dataset.  
Longer training allows the model to learn more complex object patterns, leading to better detection accuracy.
---

## 5. Multi-Version YOLO Comparison (Part V)

|  Model  | Epochs | Img Size | mAP50 | mAP50-95 | Precision | Recall |
|---------|--------|----------|-------|----------|-----------|--------|
| YOLO11n |   10   |    640   | 0.252 |  0.142   |   0.352   | 0.276  |
| YOLO11s |   10   |    640   | 0.338 |  0.200   |   0.435   | 0.343  |
| YOLOv8n |   10   |    640   | 0.250 |  0.141   |   0.345   | 0.274  |
| YOLOv5n |   10   |    640   | 0.235 |  0.131   |   0.337   | 0.248  |

(Excel results file in /xsheets folder)

**Results Analysis:**  
- YOLO11s achieves the best overall performance across all metrics (mAP50, mAP50-95, precision, recall), due to its higher model capacity and stronger feature representation ability.
- YOLO11n is competitive but lower performance compared to YOLO11s.
- YOLOv8n performs similarly to YOLO11n in mAP50 but is slightly weaker in precision and recall, indicating less effective feature learning.
- YOLOv5n has the lowest performance, showing older models struggle more with small, dense objects in the VisDrone dataset.

Since all models were trained for the same 10 epochs, the differences in performance come from the model designs, not training time. This shows that the newer YOLO11 models perform better than older versions.
---

# 6. Loss Curves
The following plots show training and validation loss trends for different YOLO models.

![YOLO5n 10 Epochs Loss Curve](plots/yolo5n_10_results.png)
![YOLO8n 10 Epochs Loss Curve](plots/yolo8n_10results.png)
![YOLO11n 20 Epochs Loss Curve](plots/yolo11n_20results.png)
![YOLO11n 50 Epochs Loss Curve](plots/yolo11n_50results.png)
![YOLO11s 20 Epochs Loss Curve](plots/yolo11s_20results.png)

**Observation:**  
- Training loss decreases with epochs  
- Validation loss stabilizes with higher epochs, indicating better convergence  
- Some models may show slight overfitting with fewer data augmentation strategies
- Longer training (20 epochs) improves stability and reduces loss fluctuations.

---
# Git Clone 
git clone https://github.com/ggomezgabby/CMPE401-YOLO-PROJECT.git
cd CMPE401-YOLO-PROJECT

# YOLO11n training example
yolo train model=yolo11n.pt data=VisDrone.yaml epochs=50 imgsz=640

# Example: YOLO11n
yolo train model=yolo11n.pt data=VisDrone.yaml epochs=50 imgsz=640

---

# How to use it
1. Replace **empty table cells** with your actual mAP, precision, recall numbers.  
2. Add your **loss curve images** in a `plots/` folder and link them with 
3. Display images in your report using Markdown like this:

![YOLO11n Loss Curve](plots/yolo11n_20results.png)
