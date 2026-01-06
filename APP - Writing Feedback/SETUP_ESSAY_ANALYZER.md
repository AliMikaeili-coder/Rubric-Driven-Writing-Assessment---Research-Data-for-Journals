# Essay Analyzer Setup Instructions

## Quick Start

1. **Create a `.env` file** in the project root with the following content:

```
OPENAI_API_KEY=your_openai_api_key_here

GOOGLE_CLOUD_VISION_API_KEY=your_google_cloud_vision_api_key_here
```

**Note**: Replace `your_openai_api_key_here` and `your_google_cloud_vision_api_key_here` with your actual API keys.

2. **Install dependencies**:

```bash
pip install -r requirements.txt
```

3. **Run the app**:

```bash
streamlit run essay_analyzer.py
```

## Features

- **Two Tabs**:
  - **Upload Essays and Analyse**: Upload essay images, select assignment type, and analyze
  - **Results**: View all analyzed essays and download results as Excel

- **Assignment Types**:
  - Personal Response to Texts Assignment
  - Critical / Analytical Response to Literary Texts Assignment

- **Scoring**:
  - Essays are scored as: Excellent (E), Proficient (Pf), Satisfactory (S), Limited (L), Poor (P), or Insufficient (INS)
  - Detailed feedback and analysis provided for each essay

- **Export**:
  - Results can be downloaded as Excel files with all analysis data

## Notes

- The app uses GPT-4o (since GPT-5.1 doesn't exist yet) for essay analysis
- Google Cloud Vision API is used for OCR text extraction from images
- All API keys are stored securely in the `.env` file




















