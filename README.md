# Python Image Uploader

A simple and modern image uploader web application built with Python and Flask.

## Features

- Drag and drop image upload
- Thumbnail generation
- Responsive design
- Preview uploaded images
- File type validation
- 5MB file size limit

## Prerequisites

- Python 3.7+
- pip (Python package manager)

## Installation

1. Clone the repository:

   ```bash
   git clone <repository-url>
   cd simple-phytho-app
   ```

2. Create and activate a virtual environment (recommended):

   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use: .\venv\Scripts\activate
   ```

3. Install the required packages:
   ```bash
   pip install -r requirements.txt
   ```

## Running the Application

1. Start the Flask development server:

   ```bash
   python app.py
   ```

2. Open your web browser and navigate to:
   ```
   http://127.0.0.1:5000/
   ```

## Usage

1. Click the upload area or drag and drop images to upload them
2. View your uploaded images in the gallery below
3. Click on any image to view it in full size

## Project Structure

```
simple-phytho-app/
├── app.py                # Main application file
├── requirements.txt      # Python dependencies
├── README.md             # This file
├── static/               # Static files (CSS, JS, images)
│   └── uploads/          # Directory for uploaded images
└── templates/            # HTML templates
    ├── base.html         # Base template
    └── index.html        # Main page template
```

## License

This project is open source and available under the [MIT License](LICENSE).
