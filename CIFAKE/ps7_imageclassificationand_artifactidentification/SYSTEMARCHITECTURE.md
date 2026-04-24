# PS7 System Architecture

## Overview

PS7 is an AI image detection platform composed of training, inference, API serving, and user interface layers.

Main goals:

- Detect whether an input image is AI generated or real.
- Expose prediction results through backend endpoints or Gradio interface.
- Provide a user-friendly frontend for upload, prediction, and report download.

## High-level components

1. Training and evaluation layer
   - Notebook: [PS7_Backend/Final_CIFAKE_including_Evaluation.ipynb](PS7_Backend/Final_CIFAKE_including_Evaluation.ipynb)
   - Output model artifact: [PS7_Backend/final_inception_model.h5](PS7_Backend/final_inception_model.h5)

2. Backend inference layer
   - Runtime app: [PS7_Backend/app.py](PS7_Backend/app.py)
   - Supports Flask API mode and Gradio mode
   - Handles model loading, preprocessing, and prediction

3. Frontend presentation layer
   - Main upload flow: [PS7_Frontend/src/components/UploadView.tsx](PS7_Frontend/src/components/UploadView.tsx)
   - Uses Gradio client integration against Hugging Face Space

4. Hugging Face Space runtime
   - Space app: [ps7_backend_space/app.py](ps7_backend_space/app.py)
   - Space model: [ps7_backend_space/final_inception_model.h5](ps7_backend_space/final_inception_model.h5)

## End-to-end architecture diagram

```mermaid
flowchart LR
  A[Raw CIFAKE dataset and image sources] --> B[Final_CIFAKE_including_Evaluation.ipynb\nData prep, training, validation, evaluation]
  B --> C[Trained model artifact\nfinal_inception_model.h5]

  C --> D[PS7_Backend/app.py\nLocal runtime]
  C --> E[ps7_backend_space\nHugging Face Space runtime]

  D --> D1[Flask mode\nUSE_FLASK=1 PORT=5000]
  D --> D2[Gradio mode\nUSE_FLASK=0 PORT=7860]

  D1 --> F1[REST endpoints\nGET /health\nGET /model-status\nGET /debug\nPOST /predict]
  D2 --> F2[Local Gradio UI and API]

  E --> E1[Space app.py loads local model]
  E1 --> E2[Hugging Face Space endpoint\nkalyan9/ps7_backend]

  G[PS7_Frontend React app\nUploadView.tsx] --> H[Gradio client\nClient.connect + app.predict]
  H --> E2

  I[Optional frontend hosting\nVercel or Netlify] --> G

  J[run_ps7.bat] --> D
  J --> G

  K[End user uploads image] --> G
  E2 --> L[Prediction result\nlabel + confidence + details]
  F1 --> L
```

## Inference flow

### Local Flask API flow

1. Client uploads image to POST /predict.
2. Backend validates request and reads image bytes.
3. Image preprocessing:
   - Convert to RGB
   - Resize to 299x299
   - InceptionV3 preprocess_input
4. Model inference computes score.
5. Backend returns JSON:
   - success
   - prediction
   - confidence
   - raw_score

### Hugging Face Space flow

1. Frontend connects to Space using VITE_HF_SPACE_ID.
2. Frontend sends uploaded file using Gradio client.
3. Space app runs inference with local model.
4. Prediction label and confidence are returned to frontend.

## Backend endpoint catalog

In Flask mode (USE_FLASK=1) from [PS7_Backend/app.py](PS7_Backend/app.py):

- GET /
  - Service metadata and endpoint listing
- GET /health
  - Health status and timestamp
- GET /model-status
  - Model load status and error diagnostics
- GET /debug
  - Runtime diagnostics and environment details
- OPTIONS /predict
  - Preflight CORS handling
- POST /predict
  - Inference endpoint for image classification

## Data and model lifecycle

1. Research and train in notebook [PS7_Backend/Final_CIFAKE_including_Evaluation.ipynb](PS7_Backend/Final_CIFAKE_including_Evaluation.ipynb).
2. Export trained model as H5 file.
3. Place model in runtime backend and/or Space repository.
4. Deploy backend runtime.
5. Deploy frontend and configure backend target.

## Runtime modes and ports

Local backend supports two modes:

- Flask mode
  - USE_FLASK=1
  - Default practical port in launcher: 5000
- Gradio mode
  - USE_FLASK=0
  - Default port: 7860

## Batch launcher execution model

The launcher [run_ps7.bat](run_ps7.bat) provides:

- Dependency installation for backend and frontend
- Backend startup in Flask mode
- Backend startup in Gradio mode
- Frontend startup
- Combined startup in separate terminal windows

Combined mode starts:

- Backend at http://127.0.0.1:5000
- Frontend at http://127.0.0.1:5173

## Deployment architecture

### Frontend

- Host on Vercel or Netlify
- Configure VITE_HF_SPACE_ID for Space backend target

### Backend options

- Hugging Face Space with local model files in [ps7_backend_space](ps7_backend_space)
- Server deployment for Flask API using [PS7_Backend/app.py](PS7_Backend/app.py)

## Operational recommendations

- Keep notebook for model experimentation only.
- Keep production inference logic isolated in backend runtime files.
- Version model files carefully and track provenance.
- Validate model load status before exposing production traffic.
- Keep environment settings documented per deployment target.
