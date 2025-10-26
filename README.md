# Logo Similarity Analyzer

A web application that analyzes the visual similarity between two logo images using AI-powered feature extraction and cosine similarity calculation.

## Features

- 🎨 **Dual Image Upload**: Upload two logo images for comparison
- 🤖 **AI-Powered Analysis**: Uses pre-trained ResNet18 for feature extraction
- 📊 **Similarity Scoring**: Provides percentage-based similarity scores
- 📈 **Visual Charts**: Interactive Chart.js visualization of similarity
- 🎯 **Modern UI**: Clean, responsive web interface with drag-and-drop support
- 🔒 **File Validation**: Supports PNG, JPG, JPEG, GIF, BMP, WEBP formats
- 🧹 **Auto Cleanup**: Automatically removes uploaded files after processing

## Tech Stack

- **Backend**: Python, Flask
- **Machine Learning**: PyTorch, Torchvision (ResNet18)
- **Data Science**: NumPy, Scikit-learn
- **Frontend**: HTML5, CSS3, JavaScript
- **Visualization**: Chart.js
- **Image Processing**: Pillow (PIL)

## Project Structure

```
LogoSimilarityProject/
├── uploads/                   # Temporary folder for uploaded images
├── templates/
│   └── index.html             # Frontend page
├── app.py                     # Flask backend
├── logo_similarity.py         # Feature extraction and similarity calculation
├── requirements.txt           # Python dependencies
└── README.md                  # This file
```

## Installation & Setup

### 1. Create Virtual Environment

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the Application

```bash
python app.py
```

### 4. Access the Application

Open your web browser and navigate to:
```
http://127.0.0.1:5000
```

## Usage

1. **Upload Logos**: Click "Choose Logo" buttons or drag-and-drop images onto the upload areas
2. **Analyze**: Click "Analyze Similarity" button
3. **View Results**: See the similarity percentage and interactive chart
4. **Try Again**: Upload different logos to compare

## How It Works

### Feature Extraction
- Uses pre-trained ResNet18 model (trained on ImageNet)
- Removes the final classification layer to get feature vectors
- Processes images: resize to 224x224, normalize with ImageNet statistics
- Extracts 512-dimensional feature vectors

### Similarity Calculation
- Computes cosine similarity between feature vectors
- Converts to percentage (0-100%)
- Higher scores indicate more similar logos

### Similarity Score Interpretation
- **90-100%**: Extremely similar logos
- **80-89%**: Very similar logos
- **70-79%**: Quite similar logos
- **60-69%**: Moderately similar logos
- **50-59%**: Somewhat similar logos
- **40-49%**: Low similarity
- **30-39%**: Minimal similarity
- **0-29%**: Very different logos

## API Endpoints

### GET /
Serves the main HTML page with the upload form.

### POST /upload
Handles file uploads and returns similarity analysis.

**Request**: Multipart form data with `logo1` and `logo2` files
**Response**: JSON with similarity results

```json
{
    "similarity_score": 0.85,
    "similarity_percentage": 85.0,
    "status": "success",
    "message": "Similarity calculated successfully: 85.0%"
}
```

## Error Handling

The application handles various error scenarios:
- Missing files
- Invalid file formats
- File size limits (16MB max)
- Network errors
- Processing errors

## File Support

Supported image formats:
- PNG
- JPG/JPEG
- GIF
- BMP
- WEBP

## Security Features

- File type validation
- File size limits
- Secure filename handling
- Automatic file cleanup
- Error handling and validation

## Development

### Running in Debug Mode
The Flask app runs in debug mode by default. To disable:
```python
app.run(debug=False, host='127.0.0.1', port=5000)
```

### Customizing the Model
To use ResNet50 instead of ResNet18:
```python
# In logo_similarity.py
self.model = models.resnet50(pretrained=True)
```

### Adding New Features
- Modify `logo_similarity.py` for new similarity algorithms
- Update `app.py` for new API endpoints
- Enhance `templates/index.html` for UI improvements

## Troubleshooting

### Common Issues

1. **Module not found errors**
   - Ensure virtual environment is activated
   - Run `pip install -r requirements.txt`

2. **CUDA/GPU issues**
   - The app uses CPU by default
   - PyTorch will automatically use GPU if available

3. **File upload errors**
   - Check file format is supported
   - Ensure file size is under 16MB
   - Verify uploads/ directory exists

4. **Port already in use**
   - Change port in `app.py`: `app.run(port=5001)`

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is open source and available under the MIT License.

## Acknowledgments

- PyTorch team for the deep learning framework
- Flask team for the web framework
- Chart.js for the visualization library
- ImageNet dataset for pre-trained models
