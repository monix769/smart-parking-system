# Smart Parking System - AI-Powered Vehicle Detection

A comprehensive AI-driven smart parking system that leverages computer vision and deep learning to detect parking slots, identify vehicles, and manage parking availability in real-time.

## Features

- **Vehicle Detection**: Real-time vehicle detection using YOLOv8
- **Parking Slot Detection**: Intelligent parking slot availability analysis
- **Web Dashboard**: User-friendly interface for monitoring and management
- **Database Integration**: MySQL-based parking history and analytics
- **Image/Video Processing**: Support for batch processing of images and videos
- **Model Training**: Custom model training capabilities

## Project Structure

```
Smart-Parking-System-AI/
├── dataset/              # Training dataset
│   ├── images/          # Image files for training
│   ├── videos/          # Video files for processing
│   └── labels/          # Annotation labels
├── models/              # Pre-trained and custom models
│   ├── yolov8_model.pt  # YOLOv8 pretrained model
│   └── trained_model/   # Custom trained models
├── static/              # Static web assets
│   ├── css/             # Stylesheets
│   ├── js/              # JavaScript files
│   └── uploads/         # Uploaded images/videos
├── templates/           # HTML templates
├── database/            # Database scripts
├── utils/               # Utility modules
├── app.py              # Flask application entry point
├── detect.py           # Detection script
├── train_model.py      # Model training script
└── requirements.txt    # Python dependencies
```

## Prerequisites

- Python 3.8 or higher
- CUDA 11.8+ (for GPU acceleration, optional)
- MySQL Server 5.7+
- 4GB minimum RAM (8GB+ recommended)

## Installation

1. **Clone the repository**
```bash
git clone <repository-url>
cd Smart-Parking-System-AI
```

2. **Create virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Configure database**
```bash
mysql -u root -p < database/parking.sql
```

5. **Set up environment variables**
```bash
cp .env.example .env
# Edit .env with your configuration
```

## Usage

### Running the Web Application
```bash
python app.py
```
Access the application at `http://localhost:5000`

### Vehicle Detection
```bash
python detect.py --input <image_or_video_path> --output <output_path>
```

### Train Custom Model
```bash
python train_model.py --data <dataset_path> --epochs 100
```

## API Endpoints

### Detection API
- `POST /api/detect` - Analyze image for parking slots and vehicles
- `GET /api/status` - Get current parking availability

### Dashboard
- `GET /` - Main dashboard
- `GET /result` - Detection results page

## Configuration

Edit `.env` file for configuration:
```
FLASK_ENV=development
DATABASE_HOST=localhost
DATABASE_USER=root
DATABASE_PASSWORD=your_password
DATABASE_NAME=parking_system
UPLOAD_FOLDER=static/uploads
MAX_CONTENT_LENGTH=50MB
```

## Technologies Used

- **Backend**: Flask, Python 3.8+
- **ML/CV**: PyTorch, OpenCV, YOLOv8
- **Database**: MySQL
- **Frontend**: HTML5, CSS3, JavaScript
- **Image Processing**: Pillow, scikit-image

## Model Performance

- YOLOv8 Nano: ~80 FPS on CPU
- YOLOv8 Small: ~60 FPS on CPU
- GPU Acceleration: 3-4x faster with CUDA

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add AmazingFeature'`)
4. Push to branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see LICENSE file for details.

## Troubleshooting

### CUDA Issues
If experiencing GPU issues, fall back to CPU:
```python
os.environ['CUDA_VISIBLE_DEVICES'] = '-1'
```

### Database Connection Errors
- Ensure MySQL server is running
- Verify credentials in .env file
- Check database exists: `mysql -u root -p -e "SHOW DATABASES;"`

### Model Loading Errors
- Download YOLOv8 model: `yolo detect predict model=yolov8s.pt source='path/to/image'`
- Ensure models directory has appropriate write permissions

## Support

For issues and questions:
- Create an issue in the repository
- Contact the development team

## Acknowledgments

- [Ultralytics YOLOv8](https://github.com/ultralytics/ultralytics)
- [Flask](https://flask.palletsprojects.com/)
- [PyTorch](https://pytorch.org/)
