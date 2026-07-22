# Face Distance Estimator

## Project Overview

This project estimates the distance of a person's face from a webcam and calculates the horizontal deviation angle using a single monocular camera. The system is implemented using Python and OpenCV with Haar Cascade face detection.

## Features

* Real-time face detection
* Face width measurement in pixels
* Distance estimation using the pinhole camera model
* Horizontal deviation angle calculation
* Live webcam display with annotations

## Technologies Used

* Python
* OpenCV
* Haar Cascade Classifier

## Requirements

Install the required packages:

```bash
pip install -r requirements.txt
```

## How to Run

Run the following command:

```bash
python main.py
```

Press **Q** to exit the application.

## Distance Estimation Formula

Distance = (Real Face Width × Focal Length) / Face Width in Pixels

## Angle Estimation Formula

Angle = arctan((Face Center X − Image Center X) / Focal Length)

## Project Structure

```
FaceDistanceEstimatior/
│
├── main.py
├── requirements.txt
├── README.md
├── .gitignore
└── haarcascade_frontalface_default.xml
```

## Future Improvements

* Replace Haar Cascade with MediaPipe Face Detection.
* Improve camera calibration for higher accuracy.
* Support multiple face tracking.
* Display FPS and confidence score.

## Author

Anusridhanabal
