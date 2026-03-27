import numpy as np
from PIL import Image
from typing import Dict
import os

class DiseaseClassifier:
    """
    Apple leaf disease classifier using TensorFlow Lite model
    """
    
    def __init__(self, model_path: str = "models/apple_disease_model.tflite"):
        self.model_path = model_path
        self.interpreter = None
        self.input_details = None
        self.output_details = None
        
        # Disease labels (order must match model training)
        self.disease_labels = [
            "Apple Scab",
            "Black Rot",
            "Cedar Apple Rust",
            "Healthy Leaf",
            "Powdery Mildew"
        ]
        
        # Load model if available
        self._load_model()
    
    def _load_model(self):
        """
        Load TensorFlow Lite model
        """
        try:
            import tensorflow as tf
            
            # Check if file exists and has content
            if os.path.exists(self.model_path) and os.path.getsize(self.model_path) > 0:
                self.interpreter = tf.lite.Interpreter(model_path=self.model_path)
                self.interpreter.allocate_tensors()
                self.input_details = self.interpreter.get_input_details()
                self.output_details = self.interpreter.get_output_details()
                print(f"Model loaded successfully from {self.model_path}")
            else:
                if os.path.exists(self.model_path):
                    print(f"Warning: Model file is empty at {self.model_path}. Using mock predictions.")
                else:
                    print(f"Warning: Model file not found at {self.model_path}. Using mock predictions.")
        except ImportError:
            print("TensorFlow not installed. Using mock predictions.")
        except Exception as e:
            print(f"Error loading model: {e}. Using mock predictions.")
    
    def predict(self, image: Image.Image) -> Dict:
        """
        Predict disease from leaf image
        
        Args:
            image: PIL Image object
            
        Returns:
            Dictionary with prediction results
        """
        if self.interpreter is not None:
            return self._predict_with_model(image)
        else:
            # Mock prediction for development/testing
            return self._mock_prediction()
    
    def _predict_with_model(self, image: Image.Image) -> Dict:
        """
        Run actual model inference
        """
        # Preprocess image
        input_shape = self.input_details[0]['shape']
        height, width = input_shape[1], input_shape[2]
        
        # Resize and normalize
        image = image.resize((height, width))
        input_data = np.array(image, dtype=np.float32)
        input_data = np.expand_dims(input_data, axis=0)
        input_data = input_data / 255.0  # Normalize to [0, 1]
        
        # Run inference
        self.interpreter.set_tensor(self.input_details[0]['index'], input_data)
        self.interpreter.invoke()
        output_data = self.interpreter.get_tensor(self.output_details[0]['index'])
        
        # Get prediction
        predicted_class = np.argmax(output_data[0])
        confidence = float(output_data[0][predicted_class])
        disease_name = self.disease_labels[predicted_class]
        
        return self._format_result(disease_name, confidence)
    
    def _mock_prediction(self) -> Dict:
        """
        Mock prediction for testing without model
        """
        # Simulate a prediction
        disease_name = "Apple Scab"
        confidence = 0.87
        
        return self._format_result(disease_name, confidence)
    
    def _format_result(self, disease_name: str, confidence: float) -> Dict:
        """
        Format prediction result with disease information
        """
        severity = self._calculate_severity(confidence)
        description = self._get_disease_description(disease_name)
        action = self._get_immediate_action(disease_name, severity)
        
        return {
            "disease_name": disease_name,
            "confidence": round(confidence * 100, 2),
            "severity": severity,
            "description": description,
            "action": action
        }
    
    def _calculate_severity(self, confidence: float) -> str:
        """
        Calculate disease severity based on confidence
        """
        if confidence < 0.5:
            return "UNCERTAIN"
        elif confidence < 0.7:
            return "MILD"
        elif confidence < 0.85:
            return "MODERATE"
        else:
            return "SEVERE"
    
    def _get_disease_description(self, disease_name: str) -> str:
        """
        Get disease description
        """
        descriptions = {
            "Apple Scab": "Fungal disease causing dark, scabby lesions on leaves and fruit. Most common in cool, wet weather.",
            "Black Rot": "Fungal disease causing leaf spots, fruit rot, and cankers on branches.",
            "Cedar Apple Rust": "Fungal disease causing bright orange spots on leaves. Requires cedar trees as alternate host.",
            "Powdery Mildew": "Fungal disease causing white powdery coating on leaves and shoots.",
            "Healthy Leaf": "No disease detected. Leaf appears healthy."
        }
        return descriptions.get(disease_name, "Unknown disease detected.")
    
    def _get_immediate_action(self, disease_name: str, severity: str) -> str:
        """
        Get immediate action recommendation
        """
        if disease_name == "Healthy Leaf":
            return "Continue regular monitoring and care."
        
        if severity == "SEVERE" or severity == "MODERATE":
            return f"Immediate treatment required. Apply appropriate fungicide and remove infected plant parts."
        elif severity == "MILD":
            return "Monitor closely and consider preventive treatment."
        else:
            return "Continue observation. Take clear photos for further examination."
