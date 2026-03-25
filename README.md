## 🎨 Color Detector

A real-time color detection application using Python and OpenCV. Detects and highlights multiple colors from a live webcam feed or static images using HSV color space processing.

---

## 📸 Demo

Point your webcam at any colored object — the app will draw a bounding box around it, label the color, and show the detected area in pixels.

---

## 🚀 Features

- 🎥 Real-time webcam color detection
- 🖼️ Static image color detection
- 🌈 Detects 8 colors: Red, Green, Blue, Yellow, Orange, Purple, Cyan, White
- 📦 Bounding boxes with color labels and pixel area
- 📸 Snapshot saving with `S` key
- 🔇 Noise filtering using morphological operations

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| Python 3.x | Core language |
| OpenCV | Image processing & webcam |
| NumPy | Array and mask operations |

---

## ⚙️ Installation

**1. Clone or download the project**
```bash
git clone https://github.com/your-username/color-detector.git
cd color-detector
```

**2. Install dependencies**
```bash
pip install opencv-python numpy
```

---

## ▶️ Usage

### Webcam Mode (default)
```bash
python colordetector.py
```

### Image Mode
```bash
python colordetector.py myimage.jpg
```

---

## ⌨️ Keyboard Controls

| Key | Action |
|-----|--------|
| `Q` | Quit the application |
| `S` | Save a snapshot of the current frame |

---

## 🧠 How It Works

```
Webcam/Image → Gaussian Blur → Convert to HSV → Color Mask
     → Morphological Cleanup → Contour Detection → Draw Annotations
```

1. **Gaussian Blur** — smooths the frame to reduce noise
2. **HSV Conversion** — converts BGR image to HSV color space for better color isolation
3. **Color Masking** — applies HSV range thresholds for each target color
4. **Morphological Ops** — erode + dilate to clean up the mask
5. **Contour Detection** — finds and filters blobs by minimum area
6. **Annotation** — draws bounding boxes, labels, and center dots

---

## 🎨 Detected Colors & HSV Ranges

| Color | Lower HSV | Upper HSV |
|-------|-----------|-----------|
| Red | (0, 120, 70) | (10, 255, 255) |
| Green | (36, 100, 100) | (86, 255, 255) |
| Blue | (94, 100, 100) | (130, 255, 255) |
| Yellow | (20, 100, 100) | (35, 255, 255) |
| Orange | (10, 100, 100) | (20, 255, 255) |
| Purple | (130, 50, 50) | (160, 255, 255) |
| Cyan | (80, 100, 100) | (94, 255, 255) |
| White | (0, 0, 200) | (180, 30, 255) |

---

## 🔧 Customization

**Webcam not detected?** Change the index in the code:
```python
cap = cv2.VideoCapture(0)  # Try 1 or 2 if 0 doesn't work
```

**Tune HSV ranges for your lighting:**
```python
import cv2
img = cv2.imread("test.jpg")
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
print(hsv[y, x])  # Replace y, x with pixel coordinates
```

**Adjust minimum detection area** (higher = ignore smaller objects):
```python
MIN_AREA = 1500  # increase to reduce false positives
```

---

## 📁 Project Structure

```
color-detector/
│
├── colordetector.py    # Main application file
└── README.md           # Project documentation
```

---

## 📋 Requirements

- Python 3.6+
- Webcam (for live mode)
- opencv-python >= 4.0
- numpy >= 1.20

---

## 🤝 Contributing

Pull requests are welcome! Feel free to:
- Add new colors to detect
- Improve HSV ranges for better accuracy
- Add new features like color percentage tracking
