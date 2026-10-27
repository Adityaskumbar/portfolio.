# 🌿 PlantGuard – AI-Based Plant Disease Detection

## 📌 Project Overview

**PlantGuard** is an AI-powered plant disease detection system designed to identify plant diseases from leaf images using deep learning and image processing. The system allows users to capture or upload a plant leaf image through a mobile application and predicts the possible disease using a trained Convolutional Neural Network (CNN) model.

The application displays the predicted disease, plant information, and recommended solutions to help users take appropriate action. By enabling early disease identification, PlantGuard aims to support healthier plants and reduce crop losses.

## ✨ Features

- 🌱 **Plant Disease Detection:** Predicts plant diseases from leaf images using a trained deep learning model.
- 📸 **Image Upload:** Allows users to upload plant leaf images for analysis.
- 🤖 **AI-Based Classification:** Uses a trained CNN model to classify leaf images.
- 💊 **Treatment Recommendations:** Provides possible solutions and preventive measures for detected diseases.
- 📱 **Mobile Application:** Offers a user-friendly interface built with React Native and Expo.
- 📷 **ESP32-CAM Integration:** Supports plant image capture using an ESP32-CAM.
- 🔥 **Firebase Integration:** Supports backend services and data management.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Model development and backend logic |
| TensorFlow / Keras | Deep learning and image classification |
| CNN | Plant disease classification |
| React Native | Mobile application development |
| Expo | Mobile app development and testing |
| Firebase | Backend and data management |
| ESP32-CAM | Plant image capture |
| Git and GitHub | Version control and project hosting |

## ⚙️ How It Works

1. The user captures or uploads an image of a plant leaf.
2. The image is processed and prepared for the trained AI model.
3. The model analyzes the image and predicts the corresponding disease class.
4. The application displays the predicted plant disease.
5. The user receives relevant information and recommended treatment or preventive measures.

## 🚀 Getting Started

### Prerequisites

- Python installed on your computer
- Node.js and npm
- Expo-compatible mobile device or emulator
- Firebase project, if required by the application
- ESP32-CAM hardware, if using camera integration

### Installation

**1. Clone the repository**

```bash
git clone https://github.com/Adityaskumbar/plantguard.git
```

**2. Open the project folder**

```bash
cd plantguard
```

**3. Install the mobile application dependencies**

Navigate to the directory containing `package.json` and run:

```bash
npm install
```

**4. Start the Expo application**

```bash
npx expo start
```

Follow the Expo instructions to run the application on a mobile device or emulator.

**5. Set up the AI model**

Place the trained model file `plant_disease_model.h5` and the corresponding `class_indices.json` in the locations expected by the model-loading code. Install the Python dependencies required by your model and backend scripts.

**Note:** Exact Python setup commands depend on the project's current dependency files and model-serving implementation.

## 📂 Important Project Files

- `plant_disease_model.h5` — Trained plant disease classification model.
- `class_indices.json` — Maps model output indices to class labels.
- `create_db.py` — Database setup script, if used by the application.
- `package.json` — Mobile application dependencies and scripts.

## 🎯 Applications

- Agricultural disease identification
- Home gardening and plant care
- Early detection of plant health problems
- Educational projects involving AI and agriculture
- Smart agriculture and IoT-based monitoring

## 🔮 Future Enhancements

- Support for more plant species and disease classes.
- Real-time disease detection using ESP32-CAM.
- Improved disease classification accuracy with diverse datasets.
- Weather-based disease risk alerts.
- Multilingual support for farmers.
- Integration with additional smart agriculture sensors.

## ⚠️ Disclaimer

PlantGuard provides AI-generated predictions and general treatment recommendations. Predictions may be inaccurate due to image quality, lighting, or limitations in the training dataset. Users should verify serious plant health issues with an agricultural expert before applying treatments.

## 👨‍💻 Project Repository

**GitHub:** https://github.com/Adityaskumbar/plantguard

## 📄 License

A license can be added to this project to specify the terms under which others may use, modify, and distribute the software.
