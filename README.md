# Eye-controlled-virtaul-mouse-with-voice-based-typing
Built a hands-free accessibility tool that controls the cursor via real-time eye and gaze tracking and enables text  entry through speech-to-text.  • Used OpenCV and MediaPipe for facial-landmark and eye tracking and integrated a speech-recognition engine for voice typing,  achieving command accuracy in real time.  

• Tech Used: Python ,  OpenCV,  MediaPipe,  Speech Recognition, PyAudio, PyAutoGUI
 

# Eye-Controlled Virtual Mouse with Voice-Based Typing  

An assistive computer vision and voice automation application that lets users control the mouse cursor using eye movements and type text using voice commands.

![Demo](demo.gif)

## Features
- **Eye-Tracking Cursor Control:** Real-time facial landmark and eye movement detection to move the mouse cursor hands-free.
- **Voice-Based Typing:** Speech-to-text input for hands-free typing.
- **Web Interface:** Flask-based web interface with user logs and interactive pages (`templates/` and `static/`).
- **Landmark Testing:** Dedicated script to verify facial landmark detection (`test_landmarks.py`).

## Project Structure
```text
eye_controlled_mouse/
├── app.py                     # Main web application
├── main.py                    # Core entry point
├── detect_eye_movement.py     # Eye movement detection logic
├── eye_tracking.py            # Eye tracking module
├── mouse-cursor-control.py    # Cursor control script
├── test_landmarks.py          # Facial landmark testing utility
├── utils.py                   # Helper functions
├── static/                    # Static assets (CSS/JS/images)
├── templates/                 # HTML templates
├── demo.gif                   # Project demo preview
└── .gitignore                 # Ignored files (venv, *.db, *.dat)


# Built By   
## Dhanush H N


