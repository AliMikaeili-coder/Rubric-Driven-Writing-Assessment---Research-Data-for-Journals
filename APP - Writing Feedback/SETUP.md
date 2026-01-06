# Setup Guide

Quick setup instructions for the ELA Writing Analyser.

**Developed by Ali Mikaeili**

## Prerequisites

- Python 3.14.0 or higher
- OpenAI API key with access to GPT-5.1
- Internet connection (for API calls)

## Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 1a. Install spaCy Language Model (Recommended)

For accurate Lexical Density calculation, install spaCy and download the English language model:

```bash
pip install spacy
python -m spacy download en_core_web_sm
```

**Note**: The app will work without spaCy, but Lexical Density will use a fallback method (function word exclusion) instead of POS tagging.

### 2. Configure API Key

**Important**: API keys must be stored in `.env` files for security. Never hardcode API keys in source code.

Copy the example environment file:
```bash
cp env.example .env
```

Edit `.env` and add your OpenAI API key:
```bash
OPENAI_API_KEY=sk-proj-your-key-here
```

**Security Note**: 
- The app loads API keys from `.env` files (recommended) or Streamlit secrets
- No API keys are hardcoded in the source code
- If no API key is found, the app will display a clear error message
- Never commit `.env` files to version control

**Note**: The app also includes a Google Cloud Vision API key embedded in the code for OCR functionality. You don't need to configure it unless you want to use your own key.

### 3. Run the App

```bash
streamlit run app2.py
```

The app will open automatically in your browser at `http://localhost:8501`

## Verification

After starting the app, check:

1. ✅ **Sidebar shows**: "ELA Writing Analyser" (not an error)
2. ✅ **Model ID field**: Shows "gpt-5.1" or your selected model
3. ✅ **Info message**: "This app uses GPT-5.1 via the Responses API for all analysis tasks and Google Cloud Vision API for OCR text extraction."

### Key Features to Verify

- ✅ **Standardized Metrics**: All metrics use one tokenizer and one sentence splitter
- ✅ **Consistent Analysis**: Same essay produces identical word/sentence counts every time
- ✅ **Automatic Recalculation**: Metrics update automatically when text is edited
- ✅ **Text Caching**: Processed text is cached for consistency across multiple runs
- ✅ **Delete All Button**: Available in Results tab for bulk deletion
- ✅ **Loyalty to Content**: App never modifies or forges student essay text
- ✅ **Metric Definitions**: Definitions panel available in Student Essay tab

If you see an error about missing API key:
- Check that `.env` file exists
- Verify `OPENAI_API_KEY` is set correctly
- Restart the Streamlit app after changing `.env`

## File Structure

After first run, these files will be created:
- `.saved_essay_analyses.json` - Saved essay analyses

These files persist your data between sessions.

**Note**: The scoring guide is now hardcoded in the app (English Language Arts 30-1 Scoring Guide 2024-2025), so no separate scoring guide file is needed.

## Troubleshooting

### API Key Issues
- Make sure `.env` file is in the project root directory
- Check for typos in the API key
- Verify your OpenAI account has credits/access to GPT-5.1
- **Important**: API keys are stored in `.env` files only - never hardcoded in source code
- If you see "OPENAI_API_KEY missing" error, check that `.env` file exists and contains `OPENAI_API_KEY=your-key-here`

### Import Errors
- Make sure all dependencies are installed: `pip install -r requirements.txt`
- Check Python version: `python --version` (should be 3.14.0+)
- For Excel export functionality, ensure `openpyxl` is installed (included in requirements.txt)

### Excel Export Issues
- If Excel export fails, make sure `openpyxl>=3.1.0` is installed
- Install it manually if needed: `pip install openpyxl>=3.1.0`

### Port Already in Use
- If port 8501 is busy, Streamlit will use the next available port
- Check the terminal output for the actual URL

For more help, see:
- `README.md` - Full documentation
- `TROUBLESHOOTING.md` - Common issues and solutions
- `GPT5_TROUBLESHOOTING.md` - GPT-5 specific issues

