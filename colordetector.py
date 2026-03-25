import cv2
import numpy as np

# ─────────────────────────────────────────────
#  HSV color ranges  (H: 0-179, S: 0-255, V: 0-255)
# ─────────────────────────────────────────────
COLOR_RANGES = {
    "Red": [
        (np.array([0, 120, 70]),   np.array([10, 255, 255])),
        (np.array([170, 120, 70]), np.array([180, 255, 255])),  # red wraps around
    ],
    "Green":  [(np.array([36, 100, 100]), np.array([86, 255, 255]))],
    "Blue":   [(np.array([94, 100, 100]), np.array([130, 255, 255]))],q
    "Yellow": [(np.array([20, 100, 100]), np.array([35, 255, 255]))],
    "Orange": [(np.array([10, 100, 100]), np.array([20, 255, 255]))],
    "Purple": [(np.array([130, 50, 50]),  np.array([160, 255, 255]))],
    "Cyan":   [(np.array([80, 100, 100]), np.array([94, 255, 255]))],
    "White":  [(np.array([0, 0, 200]),    np.array([180, 30, 255]))],
}

# Display color for bounding box (BGR)
BOX_COLORS = {
    "Red":    (0, 0, 255),
    "Green":  (0, 255, 0),
    "Blue":   (255, 0, 0),
    "Yellow": (0, 255, 255),
    "Orange": (0, 165, 255),
    "Purple": (128, 0, 128),
    "Cyan":   (255, 255, 0),
    "White":  (200, 200, 200),
}

MIN_AREA = 1500   # ignore tiny blobs (noise)


def get_mask(hsv_frame, color_name):
    """Return a combined binary mask for a given color name."""
    mask = None
    for (lower, upper) in COLOR_RANGES[color_name]:
        m = cv2.inRange(hsv_frame, lower, upper)
        mask = m if mask is None else cv2.bitwise_or(mask, m)
    return mask


def process_frame(frame):
    """Detect colors in a single BGR frame and annotate it."""
    # 1. Blur to reduce noise, then convert to HSV
    blurred = cv2.GaussianBlur(frame, (11, 11), 0)
    hsv     = cv2.cvtColor(blurred, cv2.COLOR_BGR2HSV)

    detected = []   # list of (color_name, cx, cy, area)

    for color_name in COLOR_RANGES:
        mask = get_mask(hsv, color_name)

        # Morphological ops to clean up the mask
        kernel = np.ones((5, 5), np.uint8)
        mask   = cv2.erode(mask,  kernel, iterations=2)
        mask   = cv2.dilate(mask, kernel, iterations=2)

        # Find contours
        contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL,
                                       cv2.CHAIN_APPROX_SIMPLE)

        for cnt in contours:
            area = cv2.contourArea(cnt)
            if area < MIN_AREA:
                continue

            # Bounding box
            x, y, w, h = cv2.boundingRect(cnt)
            cx, cy      = x + w // 2, y + h // 2
            box_color   = BOX_COLORS[color_name]

            # Draw rectangle + label
            cv2.rectangle(frame, (x, y), (x + w, y + h), box_color, 2)
            label = f"{color_name}  {area:.0f}px"
            cv2.putText(frame, label, (x, y - 10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, box_color, 2)

            # Draw center dot
            cv2.circle(frame, (cx, cy), 5, box_color, -1)

            detected.append((color_name, cx, cy, int(area)))

    # ── HUD: list detected colors top-left ──────────────────────────
    y_offset = 30
    seen = set()
    for (name, *_) in detected:
        if name not in seen:
            cv2.putText(frame, f"● {name}", (10, y_offset),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.65,
                        BOX_COLORS[name], 2)
            y_offset += 28
            seen.add(name)

    # Instructions
    cv2.putText(frame, "Press Q to quit | S to save snapshot",
                (10, frame.shape[0] - 10),
                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (220, 220, 220), 1)

    return frame, detected


# ─────────────────────────────────────────────
#  MODE 1 – Live webcam
# ─────────────────────────────────────────────
def run_webcam():
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("❌  Could not open webcam. Try run_on_image() instead.")
        return

    print("🎥  Webcam started. Press Q to quit, S to save a snapshot.")
    snap_count = 0

    while True:
        ret, frame = cap.read()
        if not ret:
            print("Failed to grab frame.")
            break

        annotated, detected = process_frame(frame)
        cv2.imshow("Color Detection", annotated)

        key = cv2.waitKey(1) & 0xFF
        if key == ord('q'):
            break
        elif key == ord('s'):
            fname = f"snapshot_{snap_count}.png"
            cv2.imwrite(fname, annotated)
            print(f"📸  Saved {fname}")
            snap_count += 1

    cap.release()
    cv2.destroyAllWindows()


# ─────────────────────────────────────────────
#  MODE 2 – Static image
# ─────────────────────────────────────────────
def run_on_image(image_path: str, save_result: bool = True):
    frame = cv2.imread(image_path)
    if frame is None:
        print(f"❌  Could not load image: {image_path}")
        return

    annotated, detected = process_frame(frame)

    print("\n📊  Detection Results:")
    print(f"{'Color':<10} {'Center X':>10} {'Center Y':>10} {'Area (px)':>12}")
    print("-" * 45)
    for (name, cx, cy, area) in detected:
        print(f"{name:<10} {cx:>10} {cy:>10} {area:>12,}")

    if save_result:
        out_path = "detected_" + image_path.split("/")[-1]
        cv2.imwrite(out_path, annotated)
        print(f"\n✅  Saved annotated image → {out_path}")

    cv2.imshow("Color Detection", annotated)
    print("\nPress any key to close…")
    cv2.waitKey(0)
    cv2.destroyAllWindows()


# ─────────────────────────────────────────────
#  ENTRY POINT
# ─────────────────────────────────────────────
if __name__ == "__main__":
    import sys

    if len(sys.argv) == 2:
        # python color_detection.py myimage.jpg
        run_on_image(sys.argv[1])
    else:
        # python color_detection.py   → webcam mode
        run_webcam()