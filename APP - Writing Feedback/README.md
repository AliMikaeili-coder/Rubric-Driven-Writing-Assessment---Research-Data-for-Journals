# ELA Writing Analyser

A comprehensive Streamlit application for analyzing student essays in ELA 30-1 (English Language Arts) writing assessments. The tool uses OpenAI's GPT-5.1 via Responses API for analysis tasks and Google Cloud Vision API for OCR text extraction from PDFs and images. The app ensures 100% consistency and loyalty to student essay content - never modifies or forges essay text.

## Features

### 👨‍🎓 Student Essay Analysis
- **Linguistic Features**: Analyze word count, sentence structure, lexical density, MATTR, and more
- **AI-Powered Scoring**: Score essays using the built-in English Language Arts 30-1 Scoring Guide (2024-2025)
- **Essay Type Support**: Analyze both Personal Response to Texts and Critical/Analytical Response to Literary Texts assignments
- **Detailed Feedback**: Get comprehensive scoring breakdowns with evidence from the essay
- **Multiple File Support**: Upload and analyze multiple essays in batch
- **Text Editing**: Edit extracted text and automatically recalculate all metrics
- **Standardized Metrics**: All metrics use one standardized tokenizer and sentence splitter for reproducibility

### 📊 Results Management
- **Save Analyses**: Store completed analyses for future reference
- **Export Options**: Download results as CSV files or export all analyses to a single Excel file
- **Excel Export**: Export all teacher commentaries and student essays to one Excel sheet with organized columns
- **Persistent Storage**: All data saved locally in JSON format with atomic writes (data persists forever until explicitly deleted)
- **Beautiful Notifications**: Fade-away success messages when saving analyses
- **Bulk Operations**: View and manage multiple saved analyses, export all at once

## Application Overview

### `app2.py` - Main Application
- **Model**: GPT-5.1 (via Responses API)
- **APIs**: 
  - Responses API for GPT-5.1 analysis
  - Google Cloud Vision API for OCR text extraction
- **Features**:
  - ✅ Optimized for GPT-5.1 (latest OpenAI API via Responses API)
  - ✅ Google Cloud Vision OCR support for scanned PDFs
  - ✅ UTF-8 encoded CSV exports
  - ✅ Persistent data storage with atomic writes
  - ✅ Beautiful fade-away success notifications
  - ✅ Enhanced error handling and validation with detailed error messages
  - ✅ **100% Consistent Analysis**: Same essay = same word/sentence counts every time
  - ✅ **Text Caching**: Ensures identical results across multiple runs
  - ✅ **Loyal to Essay Content**: Never modifies or forges student essay text
  - ✅ **Delete All Feature**: Bulk delete all saved analyses
  - ✅ **Deterministic Processing**: Grammar-aware sentence counting with comprehensive rules
  - ✅ **Objective Essay Scoring**: Matches essays to scoring guide criteria word-for-word
  - ✅ **Balanced Evaluation**: Accurately identifies Satisfactory, Proficient, and Excellent essays using detailed linguistic patterns
  - ✅ **Hardcoded Scoring Guide**: English Language Arts 30-1 Scoring Guide (2024-2025) built into the app
  - ✅ **Essay Type Selection**: Choose between Personal Response and Critical/Analytical Response scoring criteria
  - ✅ **Standardized Metrics**: Word Count, Sentence Count, ASL, Raw TTR, MATTR (50-token window), Lexical Density (spaCy POS tagging)
  - ✅ **Auto-recalculation**: Metrics automatically update when text is edited
  - ✅ **spaCy Integration**: Advanced POS tagging for accurate Lexical Density calculation

## Installation

### Quick Setup

For a quick start guide, see **[SETUP.md](SETUP.md)**

### Prerequisites
- Python 3.14.0 or higher
- OpenAI API key with access to GPT-5.1
- Google Cloud Vision API key (embedded in app, but can be configured)

### Detailed Setup

1. **Clone the repository**
```bash
git clone <repository-url>
cd APP2
```

2. **Create a virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Configure API key**

Copy the example environment file:
```bash
cp env.example .env
```

Edit `.env` and add your OpenAI API key:
```bash
OPENAI_API_KEY=your_api_key_here
```

**Note**: The app can use an embedded Google Cloud Vision API key for local development, but for production/deployment, you should set your own `GOOGLE_CLOUD_VISION_API_KEY` in environment variables or Streamlit secrets.

## Usage

### Running the App

**For GPT-5.1 (Current)**:
```bash
streamlit run app2.py
```

The app will open in your default web browser at `http://localhost:8501`

## Deployment

The app is ready for cloud deployment! See **[DEPLOYMENT.md](DEPLOYMENT.md)** for detailed deployment instructions.

### Quick Deploy Options:

**Streamlit Cloud (Recommended - Free & Easy):**
1. Push code to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Connect repository and deploy
4. Add secrets in dashboard: `OPENAI_API_KEY` and `GOOGLE_CLOUD_VISION_API_KEY`

**Other Platforms:**
- Heroku (see `DEPLOYMENT.md`)
- AWS Elastic Beanstalk (see `DEPLOYMENT.md`)
- Docker (see `DEPLOYMENT.md`)
- Google Cloud Run (see `DEPLOYMENT.md`)

### Pre-Deployment Checklist:
See **[DEPLOYMENT_CHECKLIST.md](DEPLOYMENT_CHECKLIST.md)** for a complete readiness checklist.

**Key Requirements:**
- ✅ All API keys moved to environment variables (no hardcoded keys)
- ✅ Configuration files created (`.streamlit/config.toml`, `Procfile`)
- ✅ Dependencies listed in `requirements.txt`
- ✅ Security: `.gitignore` excludes sensitive files

### Workflow

1. **Upload Data** (Tab 1: 📤 Upload Data)
   - Upload student essay PDF(s)
   - Can upload multiple files and select which to analyze
   - Enable OCR option for scanned/image-based PDFs

2. **Analyze Student Essay** (Tab 2: 👨‍🎓 Student Essay)
   - Select which uploaded essay file to analyze
   - Click "🔍 Analyze Essay" to extract text and analyze linguistic/stylistic features
   - Edit the extracted text if needed (metrics recalculate automatically)
   - Review linguistic features: Word Count, Sentence Count, ASL, Raw TTR, MATTR, Lexical Density
   - Review stylistic features: Formality Level, Adjectives, Stative Verbs, Transition Phrases
   - Select essay type (Personal Response or Critical/Analytical)
   - Click "🎯 Score Essay with GPT-5.1" for AI-powered scoring
   - Review and edit scoring results
   - Save analysis with approval status

3. **View Results** (Tab 3: 📊 Results)
   - Browse all saved essay analyses
   - Export individual analyses to CSV
   - Export all analyses to a single Excel file
   - Delete individual analyses or delete all analyses at once

## File Structure

```
APP - Writing Feedback/
├── app2.py                         # Main application (GPT-5.1 via Responses API)
├── essay_analyzer.py              # Alternative analyzer using GPT-4o
├── requirements.txt                # Python dependencies
├── .env                           # API keys (create this - never commit to git)
├── .saved_essay_analyses.json     # Student essay analyses (created automatically)
├── .streamlit/secrets.toml        # Streamlit secrets (optional, app uses .env by default)
├── README.md                      # This file
├── SETUP.md                       # Quick setup guide
├── TROUBLESHOOTING.md            # Common issues and solutions
├── GPT5_TROUBLESHOOTING.md       # GPT-5 specific issues
├── GPT5_RESPONSE_STRUCTURE.md    # GPT-5 response format guide
└── RESPONSES_API_FIX.md          # GPT-5 API structure details
```

## Dependencies

### Core
- `streamlit>=1.28.0` - Web framework
- `openai>=1.0.0` - OpenAI API client
- `pandas>=2.0.0` - Data manipulation
- `python-dotenv>=1.0.0` - Environment variables

### PDF Processing
- `PyPDF2>=3.0.0` - PDF text extraction
- `PyMuPDF>=1.23.0` - PDF to image conversion for OCR

### OCR & Image Processing
- `Pillow>=10.0.0` - Image processing
- `requests>=2.31.0` - HTTP requests for Google Cloud Vision API

### Data Export
- CSV exports use UTF-8 encoding for proper international character support
- Excel export functionality: Export all analyses to a single Excel sheet (requires openpyxl)
- All analyses combined in one organized sheet with clear separators

## Configuration

### Model Selection

In the sidebar, you can specify the model ID:
- **GPT-5.1**: Latest OpenAI model via Responses API (default: `gpt-5.1`)
- The model ID can be changed in the sidebar text input
- All analysis uses the Responses API format

### API Key Management

**Security Best Practice**: API keys are stored securely in `.env` files and never hardcoded in the source code.

The app loads API keys in this order:
1. **Streamlit secrets** (for deployed apps)
2. **Environment variable from `.env` file** (for local development - recommended)
3. If no key is found, the app will display an error message

**Important**: Never commit `.env` files to version control. Always use `.env` for API key storage.

## Troubleshooting

### Common Issues

**1. Empty Response from GPT-5.1**
- Ensure your API key has access to GPT-5.1
- Check the model name in the sidebar (should be "gpt-5.1")
- Verify API key has sufficient quota/credits
- Check error messages for detailed diagnostics
- See `GPT5_TROUBLESHOOTING.md` for details

**2. API Scoring Errors**
- Improved error handling now provides detailed diagnostics
- Check if API returned invalid JSON format
- Verify API key and quota status
- See error details in the expandable error section

**3. PDF Text Extraction Fails**
- Ensure PDF is text-based (not scanned images)
- Try the OCR option in `app.py`
- Or paste text manually

**4. API Key Issues**
- Verify key is correct in `.env` file
- Check you have credits in your OpenAI account
- Ensure key has access to the selected model

For more help, see:
- `TROUBLESHOOTING.md` - General troubleshooting
- `GPT5_TROUBLESHOOTING.md` - GPT-5 specific issues
- `RESPONSES_API_FIX.md` - GPT-5 API structure details

## Data Privacy & Security

- All data is stored **locally** on your machine
- No data is sent anywhere except to OpenAI's API
- **API keys are stored securely in `.env` files** (never hardcoded in source code)
- `.env` files are not committed to git (protected by `.gitignore`)
- No sensitive credentials in source code
- Clear error messages if API keys are missing (no fallback to hardcoded keys)

## Development

### Project Structure

```python
# Main tabs
tab1: Upload Data (student essays)
tab2: Student Essay Analysis
tab3: Results

# Key functions
- extract_pdf_text()           # PDF text extraction with OCR support
- analyze_linguistic_features() # Essay linguistic analysis
- analyze_stylistic_features()  # Essay stylistic analysis
- score_essay_with_gpt5()      # AI-powered essay scoring
- call_responses_completion_simple()  # GPT-5.1 API (Responses API)
- normalize_responses_output()  # Parse GPT-5 responses
- standardize_tokenize()       # Standardized tokenization
- standardize_sentence_split() # Standardized sentence splitting
- calculate_mattr()            # Moving Average Type-Token Ratio
- identify_content_words()     # Content word identification with spaCy
```

### Adding New Features

1. Add UI elements in the appropriate tab
2. Create helper functions for processing
3. Store results in session state
4. Save to JSON files for persistence

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## Developer

**Developed by Ali Mikaeili**

This application was created to support ELA 30-1 writing feedback analysis with a focus on consistency, accuracy, and loyalty to student essay content.

## License

[Add your license here]

## Acknowledgments

- **Developed by**: Ali Mikaeili
- Built with [Streamlit](https://streamlit.io/)
- Powered by [OpenAI](https://openai.com/)
- Designed for ELA 30-1 writing feedback analysis

## Support

For issues, questions, or feature requests:
1. Check the troubleshooting guides
2. Review the documentation files
3. Open an issue on GitHub

## Version History

### v2.4 (Current) - Latest Updates
- ✅ **Hardcoded Scoring Guide**: English Language Arts 30-1 Scoring Guide (2024-2025) built into the app
- ✅ **Essay Type Selection**: Support for both Personal Response to Texts and Critical/Analytical Response to Literary Texts
- ✅ **Enhanced Error Handling**: Detailed error messages with diagnostics for API failures
- ✅ **Improved Level Recognition**: Advanced linguistic patterns and exclusion rules for accurate Satisfactory/Proficient/Excellent identification
- ✅ **Teacher Evaluation Lexicon**: Integrated exact terminology and patterns used by human evaluators
- ✅ **Single API Call Scoring**: Streamlined to one API call for faster, more efficient scoring
- ✅ **Standardized Metrics**: MATTR with 50-token window, Lexical Density using spaCy POS tagging
- ✅ **Text Editing with Auto-recalculation**: Edit essay text and all metrics update automatically

### v2.3
- ✅ **Security Enhancement**: Removed hardcoded API keys - all keys now stored securely in `.env` files or Streamlit secrets
- ✅ **GPT-5.1 Integration**: Updated to latest OpenAI API (GPT-5.1 via Responses API)
- ✅ **100% Consistent Analysis**: Same essay produces identical word/sentence counts every time
- ✅ **Text Caching System**: Cached processed text ensures 100% consistency across multiple runs
- ✅ **Deterministic Counting**: Grammar-aware sentence counting with comprehensive rules
  - Handles abbreviations (Dr., Mr., etc.), decimals (3.14), ellipses (...), URLs, emails, time formats
  - Protects initials (J. Smith) and academic titles (Ph.D., M.A.)
- ✅ **Loyal to Essay Content**: Never modifies or forges student essay text - 100% faithful to original
  - Only removes document metadata (headers, footers, page numbers)
  - Never changes essay words, sentences, or content
  - All counting functions are read-only operations
- ✅ **Delete All Feature**: Bulk delete all saved analyses with one click in Results tab
- ✅ **Enhanced Metadata Removal**: Improved cleaning of headers, footers, page numbers, assignment titles
- ✅ **Consistent Processing**: Normalized text processing for maximum reproducibility
- ✅ **Removed Teacher Commentary Features**: App now focuses exclusively on student essay analysis

### v2.2
- ✅ Excel export functionality: Export all analyses to a single Excel sheet
- ✅ Response normalization: Handles different AI response formats automatically
- ✅ Improved validation: No more missing keys errors, automatic format conversion
- ✅ Better data organization: All analyses in one sheet with clear separators

### v2.1
- ✅ Added Google Cloud Vision API integration for OCR
- ✅ UTF-8 encoding for all CSV exports
- ✅ Persistent data storage with atomic writes (data persists forever)
- ✅ Beautiful fade-away success notifications
- ✅ Enhanced error handling and validation
- ✅ Improved JSON parsing and response normalization
- ✅ Better error messages with debug information

### v2.0
- Added GPT-5 support (app2.py)
- Improved table display with expandable sections
- Enhanced error handling and debugging
- Added automatic retry for truncated responses
- Better response parsing for Responses API

### v1.0
- Initial release with GPT-4o support
- Student essay analysis
- Scoring guide integration
- Export functionality

---

**Note**: This tool is designed for educational assessment purposes. Always review AI-generated analyses for accuracy and appropriateness.

