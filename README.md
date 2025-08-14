# PAN Card Tampering Detection

A Flask web application that detects whether a PAN card is tampered or not using computer vision techniques.

## Features

- Upload and verify PAN card images
- Compare uploaded images with original template
- Visual difference heatmap generation
- SSIM (Structural Similarity Index) score calculation
- Responsive UI with Tailwind CSS

## Technologies Used

- Python
- Flask
- OpenCV
- scikit-image
- Tailwind CSS
- HTML/CSS

## Project Structure

```
.
├── Images/
│   ├── original.png
│   └── tampered.png
├── static/
│   ├── input.css
│   ├── output.css
│   └── uploads/
├── templates/
│   ├── index.html
│   └── result.html
├── main.py
├── requirements.txt
└── README.md
```

## Installation

1. Clone the repository
```bash
git clone https://github.com/IamAbhinav01/Pan-Card-tamparing.git
cd Pan-Card-tamparing
```

2. Install required packages
```bash
pip install -r requirements.txt
```

## Usage

1. Run the Flask application:
```bash
python main.py
```

2. Open your web browser and navigate to `http://localhost:5000`
3. Upload a PAN card image to check for tampering
4. View the results including SSIM score and visual differences

## How it Works

The application uses image processing techniques to detect tampering:
- Compares the uploaded PAN card with a reference template
- Calculates SSIM score to measure structural similarity
- Generates a heatmap to visualize differences between images
- Provides a clear verdict on whether the card is tampered or original

## License

MIT License
