# Troubleshooting Guide: "Failed to parse analysis results" Error

## Overview
This error occurs when the OpenAI API returns a response that cannot be parsed as valid JSON. The app has been updated with enhanced error handling and debugging capabilities.

## What Was Fixed

### 1. Enhanced JSON Parsing
- **Better cleaning**: Removes markdown code fences and extra whitespace
- **Structure validation**: Checks for required keys and proper data types
- **Detailed error messages**: Shows exactly what went wrong
- **Multiple extraction methods**: Checks various response structures from Responses API
- **Type normalization**: Ensures data types are correct (lists, strings, etc.)

### 2. Input Length Protection
- **Automatic truncation**: Long PDFs (>12,000 characters) are automatically truncated
- **Warning message**: You'll be notified if truncation occurs
- **Prevents token limit errors**: Avoids exceeding API limits

### 3. Improved Prompts
- **Clearer instructions**: More explicit about JSON-only responses
- **Better structure**: Provides exact JSON template to follow
- **Stricter formatting**: Emphasizes no markdown or code fences

### 4. Debug Features
- **Preview extracted text**: New button to see what text is extracted from PDF
- **Raw output display**: When parsing fails, shows the actual API response
- **Troubleshooting tips**: Built-in suggestions for common issues

### 5. Data Persistence (v2.1)
- **Atomic writes**: Prevents data corruption during saves
- **UTF-8 encoding**: All CSV exports use UTF-8 for proper character support
- **Persistent storage**: Data saved to JSON files persists forever until explicitly deleted
- **Backup on corruption**: Automatic backup creation if JSON files become corrupted

## Common Causes & Solutions

### 1. Model Compatibility Issue
**Symptom**: Parsing fails consistently with certain models

**Solution**:
- Switch to `gpt-4o` or `gpt-4-turbo` in the sidebar
- These models have better JSON mode support
- Avoid older models like `gpt-3.5-turbo` for structured output

### 2. PDF Text Extraction Issues
**Symptom**: Error occurs with specific PDFs

**Solution**:
1. Use the "Preview Extracted Text" debug feature
2. Check if the text looks correct
3. If text is garbled or empty:
   - PDF might be scanned images (not text-based)
   - Try re-saving the PDF with "Save As" in Adobe/Preview
   - Consider using OCR if it's an image-based PDF

### 3. Input Too Long
**Symptom**: Warning about text length appears

**Solution**:
- The app automatically truncates to 12,000 characters
- For better results, split long PDFs into smaller sections
- Or manually extract the most relevant portions

### 4. API Response Issues
**Symptom**: Raw output shows unexpected format

**Solution**:
1. Check the raw output in the expanded section
2. Look for:
   - Error messages from OpenAI
   - Partial JSON responses
   - Text before/after the JSON
3. Try running the analysis again (API can be inconsistent)

### 5. API Key or Credits
**Symptom**: Error mentions API key or authentication

**Solution**:
1. Verify your `.env` file has `OPENAI_API_KEY=your_key_here`
2. **Security Note**: API keys are stored securely in `.env` files only - never hardcoded in source code
3. Make sure `.env` file is in the project root directory
4. Restart the Streamlit app after updating `.env` file
2. Check your OpenAI account has available credits
3. Restart the Streamlit app after changing `.env`

### 6. Rate Limiting
**Symptom**: Error mentions rate limits

**Solution**:
- Wait 30-60 seconds before trying again
- OpenAI has rate limits based on your account tier
- Consider upgrading your OpenAI account if this happens frequently

## How to Use Debug Features

### Preview Extracted Text
1. Go to "Teacher Commentary Analysis" tab
2. Upload your PDF
3. Expand "🔍 Preview Extracted Text (Debug)"
4. Click "Extract and Preview Text"
5. Review the extracted text for issues

### View Raw API Output
When parsing fails:
1. The error message will appear
2. Expand "🔍 Raw Model Output (for debugging)"
3. Review what the API actually returned
4. Look for patterns or issues

### Check Troubleshooting Tips
When parsing fails:
1. Expand "💡 Troubleshooting Tips"
2. Review the suggested solutions
3. Try the recommended fixes

## Best Practices

### For Best Results:
1. **Use text-based PDFs**: Not scanned images
2. **Keep PDFs reasonably sized**: Under 10 pages ideal
3. **Use recommended models**: `gpt-4o` or `gpt-4-turbo`
4. **Check extracted text first**: Use preview feature before analyzing
5. **Ensure good PDF quality**: Clear, well-formatted documents

### If Problems Persist:
1. Try a different PDF to isolate the issue
2. Check if the problem is PDF-specific or model-specific
3. Review the raw output for clues
4. Ensure your OpenAI API key has proper permissions
5. Try again later (API can have temporary issues)

## Technical Details

### JSON Structure Expected
The API must return this exact structure:

```json
{
    "student_level": "Satisfactory|Proficient|Excellent|Not Specified",
    "level_evidence": "Brief justification",
    "feedback_categories": [
        {"category": "Evaluative", "examples": ["example"]},
        {"category": "Linguistic", "examples": ["example"]},
        {"category": "Cognitive", "examples": ["example"]},
        {"category": "Metacognitive", "examples": ["example"]}
    ],
    "metacognitive_indicators": [
        {"indicator": "Planning", "examples": ["example"]},
        {"indicator": "Monitoring", "examples": ["example"]},
        {"indicator": "Evaluation", "examples": ["example"]}
    ]
}
```

### Validation Checks
The app validates:
- Response is valid JSON
- Required keys are present: `student_level`, `feedback_categories`, `metacognitive_indicators`
- `feedback_categories` is a list
- `metacognitive_indicators` is a list

## Need More Help?

If you continue to experience issues:
1. Check the raw output for specific error messages
2. Try with a simple, short PDF first
3. Verify your OpenAI API setup is correct
4. Consider the quality and format of your input PDFs

