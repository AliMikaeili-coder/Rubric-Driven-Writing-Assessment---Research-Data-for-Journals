# GPT-5 Troubleshooting Guide

## Common Issues with GPT-5

### Issue 1: Empty Response from GPT-5

#### Problem
When using `app2.py` with GPT-5, you may encounter:
```
❌ JSON parsing failed: Empty response
Raw output: <empty>
```

#### Root Cause
GPT-5 via the Responses API sometimes returns empty responses when using JSON mode, especially if:
1. The model variant name is incorrect
2. Your API key doesn't have access to GPT-5
3. GPT-5 is not yet publicly available
4. The input is too long or complex

### Issue 2: ResponseTextConfig Object Error

#### Problem
```
❌ Error: 'ResponseTextConfig' object has no attribute 'strip'
```

#### Root Cause
The Responses API returns `ResponseTextConfig` objects in the `output` list, not plain strings. These objects have a `.text` attribute that contains the actual text content.

#### Solution
This has been fixed in the latest version of `app2.py`. The response parsing now:
1. Checks for `ResponseTextConfig` objects and extracts the `.text` attribute
2. Handles various response structures (output, outputs, text, content)
3. Safely converts non-string values to strings before processing

### Solutions Implemented in app2.py

#### 1. **Automatic Retry Without JSON Mode**
The app now automatically retries without JSON mode if it receives an empty response:
```python
# If empty response with JSON mode, retry without JSON mode
if parsed is None and not raw_text:
    st.warning("⚠️ Empty response with JSON mode. Retrying without JSON mode...")
    response = call_responses_completion(
        client,
        st.session_state.selected_model,
        messages,
        max_output_tokens=2000,
        json_mode=False  # Retry without JSON mode
    )
```

#### 2. **Enhanced Response Parsing**
The `normalize_responses_output()` function now checks multiple attributes:
- `output_text`
- `text`
- `outputs` / `output` (list)
- `content`
- Individual output items with `text` or `content` keys

#### 3. **Debug Information**
When an error occurs, you can now see:
- Raw output from the model
- Full API response structure
- Response type and attributes
- Troubleshooting suggestions
- Actual keys returned vs expected keys

#### 4. **Enhanced Response Extraction**
The `normalize_responses_output()` function now:
- Checks for parsed JSON in multiple locations (`parsed`, `json`, `data` attributes)
- Extracts text from various response structures
- Handles ResponseTextConfig objects properly
- Tries direct JSON parsing from raw text
- Validates and normalizes data types

### How to Use

1. **Check the Debug Panel**: When you get an empty response, expand the "🔍 Debug: API Response Structure" section to see what the API actually returned.

2. **Try Different Model Variants**: In the sidebar, try:
   - `gpt-5`
   - `gpt-5-preview`
   - Any other GPT-5 variant you have access to

3. **Verify API Access**: Make sure your OpenAI API key has access to GPT-5. You can check this in your OpenAI dashboard.

4. **Use GPT-4o Instead**: If GPT-5 is not available or not working, use `app.py` with GPT-4o, which is stable and widely available.

### Testing GPT-5 Access

To test if you have access to GPT-5, you can run this Python script:

```python
from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

try:
    response = client.responses.create(
        model="gpt-5",
        input="Hello, are you GPT-5?"
    )
    print("✓ GPT-5 is accessible!")
    print(f"Response: {response}")
except Exception as e:
    print(f"✗ GPT-5 access failed: {e}")
```

### Alternative: Use app.py with GPT-4o

If GPT-5 is not working, `app.py` is fully functional with GPT-4o:

```bash
streamlit run app.py
```

Then select "GPT-4o" from the model dropdown in the sidebar. GPT-4o is:
- ✅ Widely available
- ✅ Supports JSON mode reliably
- ✅ Fast and accurate
- ✅ Works with all features in the app

### Key Differences: app.py vs app2.py

| Feature | app.py | app2.py |
|---------|--------|---------|
| API | Chat Completions | Responses API |
| Models | GPT-4o, GPT-4, GPT-3.5 | GPT-5 only |
| OCR Support | ✓ | ✓ (Google Cloud Vision API) |
| Image Processing | ✓ | ✓ |
| CSV Encoding | Default | UTF-8 |
| Data Persistence | Standard | Atomic writes, persistent |
| Notifications | Standard | Fade-away animations |
| Data Editor | ✓ (uses pyarrow) | ✗ (uses st.table) |
| Complexity | Full-featured | Simplified |

### Recommendation

**For production use**: Use `app.py` with GPT-4o until GPT-5 is officially released and stable.

**For testing GPT-5**: Use `app2.py` and follow the troubleshooting steps above.

