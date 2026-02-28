# TikTok Mask Filter

A Python-based real-time face mask filter application using OpenCV. This project applies a custom overlay image to detected faces in a video stream from your webcam.

## Description

This application uses face detection via Haar Cascade classifiers to identify faces in a live video feed and overlays a custom filter image (PNG with alpha channel support) on top of detected faces in real-time.

## Features

- Real-time face detection using Haar Cascade classifiers
- Support for PNG images with transparency (alpha channel)
- Automatic resizing of filter to match detected face dimensions
- Alpha blending for seamless overlay integration
- Simple keyboard controls (press 'q' to quit)
- Horizontal frame flipping for mirror effect

## Requirements

- Python 3.6 or higher
- OpenCV (cv2)
- NumPy
- Webcam/Camera device

## Installation

1. Clone or download this repository
2. Install required dependencies:

```bash
pip install opencv-python numpy
```

## Usage

1. Prepare your filter image:
   - Create or obtain a PNG image with transparency (alpha channel)
   - Name it `Felyne Emote.png` or modify the filename in the code
   - Place it in the same directory as the script

2. Run the application:

```bash
python TiktokMaskFilter.py
```

3. Allow camera access when prompted
4. The application will display the video stream with the filter applied to detected faces
5. Press **'q'** to quit the application

## File Requirements

- **TiktokMaskFilter.py**: Main application script
- **Felyne Emote.png**: Filter image (PNG with alpha channel)
  - Recommended size: 100x100 to 300x300 pixels
  - Must have transparency support

## How It Works

1. Loads the Haar Cascade classifier for frontal face detection
2. Reads the filter image with alpha channel support
3. Captures video from the default webcam
4. For each frame:
   - Converts to grayscale for face detection
   - Detects faces using the cascade classifier
   - Resizes the filter to match each detected face
   - Applies alpha blending to overlay the filter
5. Displays the processed frame in real-time

## Technical Details

- **Face Detection**: Haar Cascade Classifier (`haarcascade_frontalface_default.xml`)
- **Alpha Blending**: Properly handles PNG transparency for smooth overlay
- **Performance**: Uses NumPy vectorization for efficient pixel operations

## Troubleshooting

| Issue | Solution |
|-------|----------|
| "Error: No se pudo cargar el clasificador de cascada" | OpenCV data files not found |
| "Error: No se pudo cargar la imagen del filtro" | `Felyne Emote.png` not found in the same directory |
| "Error: No se pudo acceder a la cámara" | Webcam not detected or already in use |
| No faces detected | Ensure good lighting and face is clearly visible |

## Author

**Monjaraz Briseno Luis Fernando**

Created: September 19, 2023

## License

This project is provided as-is for educational purposes.

## Notes

- The application uses DirectShow backend (`cv.CAP_DSHOW`) for Windows camera access
- Adjust `scaleFactor`, `minNeighbors`, and `minSize` parameters in `detectMultiScale()` for different detection sensitivities
- For better performance on slower systems, reduce the frame resolution or increase `minSize` value
