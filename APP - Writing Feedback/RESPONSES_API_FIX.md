# Responses API Fix - ResponseTextConfig Handling

## Issues Fixed

### Issue 1: ResponseTextConfig Object Error
```
❌ Error: 'ResponseTextConfig' object has no attribute 'strip'
```

### Issue 2: Truncated JSON Response
```
❌ JSON parsing failed: Expecting value
Raw output: [ResponseOutputText(annotations=[], text='{\n  "student_level": "Proficient"...'
```

## Root Causes

### 1. ResponseTextConfig Object Structure

The OpenAI Responses API (used by GPT-5) returns a different structure than the Chat Completions API:

**Chat Completions API (GPT-4o)**:
```python
response.choices[0].message.content  # Returns a string directly
```

**Responses API (GPT-5)**:
```python
response.output  # Returns a list of ResponseOutputText objects
response.output[0].text  # The actual text content
```

**Key Difference**: The Responses API wraps text in `ResponseOutputText`/`ResponseTextConfig` objects that have a `.text` attribute, not plain strings.

### 2. Response Truncation

The `max_output_tokens` parameter was set too low (2000 tokens), causing the JSON response to be cut off mid-sentence. This resulted in incomplete JSON that couldn't be parsed.

## Solution Implemented

### 1. Updated `normalize_responses_output()` Function

Now properly handles ResponseTextConfig objects:

```python
def normalize_responses_output(response) -> tuple[dict | None, str]:
    """
    The Responses API returns ResponseTextConfig objects in response.output
    Each has a .text attribute with the actual content
    """
    outputs = getattr(response, "output", None)
    if outputs and isinstance(outputs, list):
        text_parts = []
        for out in outputs:
            # Handle ResponseTextConfig objects
            if hasattr(out, "text"):
                text_val = getattr(out, "text", None)
                if isinstance(text_val, str):
                    text_parts.append(text_val)
                elif text_val is not None:
                    text_parts.append(str(text_val))
            # ... handle other cases
```

### 2. Updated `message_to_text()` Function

Now checks for `.text` attribute first:

```python
def message_to_text(message) -> str:
    # Handle ResponseTextConfig objects directly
    if hasattr(message, "text"):
        text_val = getattr(message, "text", None)
        if isinstance(text_val, str):
            return text_val
        elif text_val is not None:
            return str(text_val)
    # ... handle other cases
```

### 3. Updated `extract_json_object()` Function

Now safely converts non-string inputs:

```python
def extract_json_object(raw_text: str) -> dict:
    # Convert to string if not already
    if not isinstance(raw_text, str):
        raw_text = str(raw_text)
    
    cleaned = raw_text.strip()  # Now safe to call .strip()
    # ... rest of parsing
```

### 4. Increased Token Limits

Changed `max_output_tokens` from 2000 to 4000 (and up to 8000 on retry) to prevent truncation:

```python
response = call_responses_completion(
    client,
    model,
    messages,
    max_output_tokens=4000,  # Increased from 2000
    json_mode=True
)
```

### 5. Automatic Truncation Detection and Retry

The app now:
1. Detects if JSON is incomplete (doesn't end with `}`)
2. Warns the user about truncation
3. Automatically retries with `max_output_tokens=8000`
4. Shows helpful error messages

```python
# Check if response was truncated
if raw_output and not raw_output.rstrip().endswith('}'):
    st.warning("⚠️ Response appears to be truncated!")
    # Auto-retry with higher token limit
    response = call_responses_completion(..., max_output_tokens=8000)
```

## Recent Enhancements (v2.1)

### Enhanced JSON Extraction
- **Multiple extraction methods**: Checks for parsed JSON in `parsed`, `json`, `data` attributes
- **Direct JSON parsing**: Attempts to parse raw text as JSON directly
- **Better error reporting**: Shows actual keys returned vs expected keys
- **Type normalization**: Ensures data types are correct (lists, strings, etc.)

### Data Persistence
- **Atomic writes**: Prevents data corruption during saves
- **UTF-8 encoding**: All CSV exports use UTF-8 for proper international character support
- **Persistent storage**: Data saved to JSON files persists forever until explicitly deleted
- **Backup on corruption**: Automatic backup creation if JSON files become corrupted

### User Experience
- **Beautiful notifications**: Fade-away success messages when saving analyses
- **Better error messages**: More detailed debugging information
- **Google Cloud Vision API**: Integrated OCR support for scanned PDFs

## Testing

The fix has been tested and verified to:
1. ✅ Extract text from ResponseOutputText/ResponseTextConfig objects
2. ✅ Handle various response structures (output, outputs, text, content)
3. ✅ Safely convert non-string values before string operations
4. ✅ Detect and handle truncated responses
5. ✅ Automatically retry with higher token limits
6. ✅ Extract parsed JSON from multiple response locations
7. ✅ Validate and normalize response data types
8. ✅ Compile without errors

## API Reference

For more details on the Responses API structure:
- https://platform.openai.com/docs/api-reference/responses/get

## Usage

Simply run the updated `app2.py`:

```bash
streamlit run app2.py
```

The app will now correctly parse GPT-5 responses without the `'ResponseTextConfig' object has no attribute 'strip'` error.

