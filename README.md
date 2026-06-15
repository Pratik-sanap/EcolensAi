# EcoSort AI 🌱

EcoSort AI is a modern, eco-friendly Python web application designed to help households and communities classify waste items, understand recyclability, and obtain correct disposal recommendations. This project directly supports **UN Sustainable Development Goal 12: Responsible Consumption and Production**.

## Screenshots

![Analysis Results](assets/demo_analysis.png)
![Upload Interface](assets/demo_upload.png)
![Dashboard Metrics](assets/demo_capture_1.png)
![History Log](assets/demo_capture_2.png)
![Additional Features](assets/demo_additional.png)

## Features

1. **Smart Waste Identifier**: Upload photos of household objects (JPG, PNG, JPEG) and get live analysis using Google Gemini.
2. **Detailed Disposal Guidance**: Learn recycling eligibility, proper disposal methods, environmental impact, and decomposition time.
3. **Local Sorting History**: Saves all previous classifications in a local SQLite database for easy search and download.
4. **Interactive Dashboard**: Track metrics and waste distributions with clean, high-performance Plotly charts.
5. **Educational Resources**: Explore information on SDG 12 objectives, project architecture, and future scopes.

## Tech Stack

- **Core**: Python 3.9+
- **Frontend**: Streamlit
- **AI Engine**: Google Gemini 1.5 Flash API
- **Database**: SQLite3
- **Visualization**: Plotly Express
- **Image handling**: Pillow

## Directory Structure

```
ecolensAi/
├── app.py                  # Main entry point and sidebar layout
├── database.py             # SQLite database helper module
├── gemini.py               # Google Gemini client and JSON parsing
├── pages_module/           # View layouts for individual application pages
│   ├── __init__.py
│   ├── home.py             # Landing page
│   ├── analyze.py          # Upload and classification cards
│   ├── history.py          # Searchable log and download
│   ├── dashboard.py        # Plots and statistics
│   └── about.py            # SDG 12 background
├── requirements.txt        # Package dependencies
└── README.md               # Setup instructions
```

## Installation & Setup

Follow these simple steps to set up and run EcoSort AI locally:

### 1. Clone the project and navigate to the directory
```bash
cd ecolensAi
```

### 2. Install dependencies
It is recommended to run this in a virtual environment:
```bash
# Create virtual environment (optional)
python -m venv venv
# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install required packages
pip install -r requirements.txt
```

### 3. API Configuration (Optional)
EcoSort AI includes a fallback demo mode that returns high-fidelity waste predictions for testing without credentials. To connect the application to the live Google Gemini Vision API, configure an API key using **one** of the following methods:

- **Option A (Environment Variable)**: Save it in your system or in a `.env` file in the root folder:
  ```env
  GEMINI_API_KEY="your_api_key_here"
  ```
- **Option B (Streamlit Secrets)**: Set it in `.streamlit/secrets.toml`:
  ```toml
  GEMINI_API_KEY = "your_api_key_here"
  ```
- **Option C (Runtime Input)**: Enter the key directly into the secure password field in the application's sidebar.

You can obtain a free API key from the [Google AI Studio](https://aistudio.google.com/).

### 4. Run the application
Start the Streamlit server:
```bash
streamlit run app.py
```

The application will launch automatically in your default browser at `http://localhost:8501`.
