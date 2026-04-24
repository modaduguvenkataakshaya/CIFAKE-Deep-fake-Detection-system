---
title: ps7_backend
emoji: 🔍
colorFrom: indigo
colorTo: blue
sdk: gradio
sdk_version: 6.11.0
app_file: app.py
python_version: 3.11
pinned: false
---

# PS7 Backend Space

This Space runs AI image detection using your Keras model.

## Model configuration

Store the model file directly in this Space repository:

1. Add `final_inception_model.h5` to the Space root.
2. Commit and push (the repository already tracks `.h5` with Git LFS).
3. Optional: set `MODEL_PATH` if you want a different local filename.

The app loads the model lazily on the first prediction request.