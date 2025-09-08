# Invisibility Cloak with OpenCV

This project creates a real-time "invisibility cloak" effect, inspired by the one in Harry Potter. Using **Python** and **OpenCV**, the program detects a specific color (red by default) in the video feed and replaces it with a pre-captured background, making the object or person appear to vanish.

---

## How It Works

The core of the program relies on these steps:

1.  **Background Capture**: The script first captures a few frames of the scene without the user to establish a clean background reference.
2.  **Color Detection**: Each video frame is converted from BGR to HSV color space, which is more effective for detecting specific colors.
3.  **Masking**: A mask is created to isolate the color of the "cloak" (red). This mask is then used to blend the pre-captured background with the live video feed.
4.  **Real-Time Display**: The final output, showing the "invisible" cloak, is displayed in a live video window.

---

## Requirements

You need **Python 3.7+** and the following libraries:

* OpenCV
* NumPy

Install them using the provided `requirements.txt` file.

---

## Usage

1.  Clone this repository or download the project files.
2.  Install the required packages: `pip install -r requirements.txt`
3.  Run the script: `python invisibility_cloak.py`
4.  Step **out of the camera's view** for a few seconds to let it capture the background.
5.  Step back into the frame wearing a **red cloth** to see the effect.

---

