"""
Logo Similarity Analyzer - Feature Extraction and Similarity Calculation

This module provides functionality to:
1. Load pre-trained ResNet18 model for feature extraction
2. Process images and extract feature vectors
3. Calculate cosine similarity between feature vectors
4. Return similarity percentage

Author: Logo Similarity Project
"""

import torch
import torchvision.transforms as transforms
import torchvision.models as models
from PIL import Image
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
import os


class LogoSimilarityAnalyzer:
    """
    A class to analyze similarity between logo images using ResNet18 feature extraction.
    """
    
    def __init__(self):
        """
        Initialize the analyzer with pre-trained ResNet18 model.
        """
        # Load pre-trained ResNet18 model
        self.model = models.resnet18(pretrained=True)
        
        # Remove the final classification layer to get feature vectors
        self.model = torch.nn.Sequential(*list(self.model.children())[:-1])
        
        # Set model to evaluation mode
        self.model.eval()
        
        # Define image preprocessing transforms
        self.transform = transforms.Compose([
            transforms.Resize((224, 224)),  # Resize to standard ResNet input size
            transforms.ToTensor(),          # Convert PIL image to tensor
            transforms.Normalize(           # Normalize with ImageNet statistics
                mean=[0.485, 0.456, 0.406],
                std=[0.229, 0.224, 0.225]
            )
        ])
    
    def extract_features(self, image_path):
        """
        Extract feature vector from an image using ResNet18.
        
        Args:
            image_path (str): Path to the image file
            
        Returns:
            numpy.ndarray: Feature vector of the image
        """
        try:
            # Load and preprocess the image
            image = Image.open(image_path).convert('RGB')
            image_tensor = self.transform(image).unsqueeze(0)  # Add batch dimension
            
            # Extract features
            with torch.no_grad():
                features = self.model(image_tensor)
                features = features.squeeze().numpy()  # Remove batch dimension and convert to numpy
            
            return features
            
        except Exception as e:
            raise Exception(f"Error processing image {image_path}: {str(e)}")
    
    def compute_similarity(self, image1_path, image2_path):
        """
        Compute similarity between two logo images.
        
        Args:
            image1_path (str): Path to the first image
            image2_path (str): Path to the second image
            
        Returns:
            dict: Dictionary containing similarity score and additional info
        """
        try:
            # Validate that both image files exist
            if not os.path.exists(image1_path):
                raise FileNotFoundError(f"Image file not found: {image1_path}")
            if not os.path.exists(image2_path):
                raise FileNotFoundError(f"Image file not found: {image2_path}")
            
            # Extract features from both images
            features1 = self.extract_features(image1_path)
            features2 = self.extract_features(image2_path)
            
            # Reshape features for cosine similarity calculation
            features1 = features1.reshape(1, -1)
            features2 = features2.reshape(1, -1)
            
            # Calculate cosine similarity
            similarity_score = cosine_similarity(features1, features2)[0][0]
            
            # Convert to percentage
            similarity_percentage = similarity_score * 100
            
            return {
                'similarity_score': float(similarity_score),
                'similarity_percentage': round(similarity_percentage, 2),
                'status': 'success',
                'message': f'Similarity calculated successfully: {round(similarity_percentage, 2)}%'
            }
            
        except Exception as e:
            return {
                'similarity_score': 0.0,
                'similarity_percentage': 0.0,
                'status': 'error',
                'message': f'Error calculating similarity: {str(e)}'
            }


# Convenience function for direct usage
def compute_similarity(image1_path, image2_path):
    """
    Convenience function to compute similarity between two images.
    
    Args:
        image1_path (str): Path to the first image
        image2_path (str): Path to the second image
        
    Returns:
        dict: Similarity results
    """
    analyzer = LogoSimilarityAnalyzer()
    return analyzer.compute_similarity(image1_path, image2_path)


if __name__ == "__main__":
    # Example usage
    print("Logo Similarity Analyzer")
    print("This module provides functionality to analyze logo similarity using ResNet18.")
    print("Use compute_similarity(image1_path, image2_path) to get similarity results.")
