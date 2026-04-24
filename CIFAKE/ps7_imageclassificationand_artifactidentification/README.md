# PS7 AI Image Detection Project

This repository contains a complete AI image detection system with:

- A model and runtime backend in [PS7_Backend/app.py](PS7_Backend/app.py)
- A React frontend in [PS7_Frontend/src/components/UploadView.tsx](PS7_Frontend/src/components/UploadView.tsx)
- A deployable Hugging Face Space backend in [ps7_backend_space/app.py](ps7_backend_space/app.py)
- A training and evaluation notebook in [PS7_Backend/Final_CIFAKE_including_Evaluation.ipynb](PS7_Backend/Final_CIFAKE_including_Evaluation.ipynb)
- A one-click Windows launcher in [run_ps7.bat](run_ps7.bat)

## Project structure

- [PS7_Backend/app.py](PS7_Backend/app.py): Main backend app (supports Flask and Gradio mode)
- [PS7_Backend/final_inception_model.h5](PS7_Backend/final_inception_model.h5): Trained model used by backend
- [PS7_Backend/Final_CIFAKE_including_Evaluation.ipynb](PS7_Backend/Final_CIFAKE_including_Evaluation.ipynb): Training and evaluation workflow
- [PS7_Frontend](PS7_Frontend): React + Vite frontend
- [ps7_backend_space](ps7_backend_space): Hugging Face Space backend code and model
- [run_ps7.bat](run_ps7.bat): Windows batch launcher for setup and run
- [SYSTEMARCHITECTURE.md](SYSTEMARCHITECTURE.md): Component-level architecture and data flow

## Endpoints and interfaces

### Flask API mode endpoints

When backend runs in Flask mode (USE_FLASK=1), these endpoints are available:

- GET /
  - Service metadata and endpoint list.
- GET /health
  - Basic backend health status.
- GET /model-status
  - Current model loading status and any model load error.
- GET /debug
  - Runtime debug information including files and memory usage.
- OPTIONS /predict
  - CORS preflight support.
- POST /predict
  - Image inference endpoint.
  - Request: multipart/form-data with field name image.
  - Response: JSON with success, prediction, confidence, raw_score.

### Gradio mode interface

When backend runs in Gradio mode (USE_FLASK=0), the backend serves a UI and Gradio prediction API through the Gradio app in [PS7_Backend/app.py](PS7_Backend/app.py).

### Hugging Face Space backend

The Space backend is implemented in [ps7_backend_space/app.py](ps7_backend_space/app.py), and model file is stored directly in [ps7_backend_space/final_inception_model.h5](ps7_backend_space/final_inception_model.h5).

Frontend can call this Space using Gradio client integration.

## Notebook explanation

The notebook [PS7_Backend/Final_CIFAKE_including_Evaluation.ipynb](PS7_Backend/Final_CIFAKE_including_Evaluation.ipynb) is the experiment and model development file.

Typical notebook responsibilities:

- Dataset loading and preprocessing
- Model architecture definition and training with InceptionV3
- Validation and metrics analysis
- Exporting final model artifact used by runtime backend

### Training workflow used in the notebook

The notebook follows a two-stage transfer learning workflow with InceptionV3:

1. Load the CIFAKE dataset and create a train/validation/test split.
2. Preprocess images to 299x299 and apply `InceptionV3.preprocess_input`.
3. Build the classifier on top of `InceptionV3(weights='imagenet', include_top=False)`.
4. Freeze the pretrained base model and train the custom classification head first.
5. Unfreeze selected upper layers of InceptionV3 and fine-tune with a lower learning rate.
6. Track validation metrics with callbacks such as early stopping, checkpoints, and learning rate reduction.
7. Evaluate final performance on validation and test data.
8. Export the final model artifact used by the runtime backend.

### Why InceptionV3 was used

We used InceptionV3 because it is a strong pretrained convolutional backbone for image classification. The model was initialized with ImageNet weights and then fine-tuned for the CIFAKE real-vs-AI-generated classification task.

Recommended workflow:

1. Use notebook for model research and improvements.
2. Export stable model as final_inception_model.h5.
3. Keep runtime inference code in [PS7_Backend/app.py](PS7_Backend/app.py).
4. Deploy runtime code and exported model.

## Setup instructions

### Prerequisites

- Windows 10 or 11
- Python 3.11+
- Node.js 18+
- npm

### Option 1: Use batch file (recommended)

1. Open Command Prompt or PowerShell.
2. Go to project root.
3. Run [run_ps7.bat](run_ps7.bat) by double-click or command line.
4. Choose an option from menu:
   - 1 installs backend and frontend dependencies
   - 2 runs backend Flask mode
   - 3 runs backend Gradio mode
   - 4 runs frontend only
   - 5 runs backend Flask + frontend together

### Option 2: Manual commands

Backend:

1. Open terminal in [PS7_Backend](PS7_Backend)
2. Install dependencies:
   - pip install -r requirements.txt
3. Run Flask mode:
   - set USE_FLASK=1
   - set PORT=5000
   - python app.py

Frontend:

1. Open terminal in [PS7_Frontend](PS7_Frontend)
2. Install dependencies:
   - npm install
3. Run dev server:
   - npm run dev

## Frontend environment settings

Frontend currently uses Hugging Face Space identifier for inference.

- Variable: VITE_HF_SPACE_ID
- Example value: kalyan9/ps7_backend

Define this in frontend environment config used by your deployment platform.

## Deployment notes

### Frontend deployment

Deploy [PS7_Frontend](PS7_Frontend) to Vercel or Netlify.

Set frontend variable:

- VITE_HF_SPACE_ID=kalyan9/ps7_backend

### Backend deployment options

- Render or similar server using Flask mode from [PS7_Backend/app.py](PS7_Backend/app.py)
- Hugging Face Space using [ps7_backend_space/app.py](ps7_backend_space/app.py)

## Troubleshooting

- If model fails to load:
  - Confirm model file exists in backend folder.
  - Check /model-status or /debug in Flask mode.
- If frontend cannot predict:
  - Verify Space is running.
  - Verify VITE_HF_SPACE_ID value.
- If batch file fails:
  - Ensure Python, pip, Node, npm are installed and available in PATH.

## Citations and acknowledgements

This project uses open-source datasets, pretrained weights, and libraries. The following sources should be acknowledged:

### Dataset

- CIFAKE real and AI-generated synthetic images dataset used in [PS7_Backend/Final_CIFAKE_including_Evaluation.ipynb](PS7_Backend/Final_CIFAKE_including_Evaluation.ipynb).

### Research paper and pretrained model

- Szegedy, C., Ioffe, S., Vanhoucke, V., and Alemi, A. - Inception-v3 / Inception family architecture paper.
- InceptionV3 pretrained weights from ImageNet via TensorFlow / Keras.

### Open-source libraries

- TensorFlow and Keras for model training and inference.
- NumPy and Pandas for numerical processing and data handling.
- scikit-learn for evaluation metrics.
- Matplotlib and Seaborn for plots and analysis.
- Flask and Gradio for backend serving.
- React, Vite, Tailwind CSS, and Framer Motion for the frontend.

### Acknowledgement note

Proper citation of datasets, research papers, and pretrained models is required when presenting or publishing this project. Open-source libraries are used under their respective licenses and should be documented in any report or deployment notes.

## Additional documents

- Architecture: [SYSTEMARCHITECTURE.md](SYSTEMARCHITECTURE.md)
- Space docs: [ps7_backend_space/README.md](ps7_backend_space/README.md)
