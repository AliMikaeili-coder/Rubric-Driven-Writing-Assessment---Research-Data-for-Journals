# GPT-5 Responses API Structure Explained

## Understanding the Response Format

Based on the actual API response, here's the complete structure:

### Response Structure

```json
{
  "id": "resp_...",
  "model": "gpt-5-2025-08-07",
  "object": "response",
  "output": [
    {
      "id": "rs_...",
      "type": "reasoning",           // ← Skip this (internal reasoning)
      "content": null,
      "status": null
    },
    {
      "id": "msg_...",
      "type": "message",              // ← This is what we want!
      "role": "assistant",
      "status": "completed",
      "content": [                    // ← Content is a LIST
        {
          "type": "output_text",
          "text": "{...JSON...}",     // ← The actual JSON response
          "annotations": [],
          "logprobs": []
        }
      ]
    }
  ],
  "usage": {
    "input_tokens": 1332,
    "output_tokens": 4108,
    "reasoning_tokens": 3136,        // ← GPT-5 uses reasoning tokens!
    "total_tokens": 5440
  }
}
```

## Key Differences from Chat Completions API

### Chat Completions (GPT-4o)
```python
response.choices[0].message.content  # Direct string
```

### Responses API (GPT-5)
```python
response.output                      # List of output objects
response.output[0]                   # First item: reasoning (skip)
response.output[1]                   # Second item: message (use this!)
response.output[1].type              # "message"
response.output[1].content           # List of content items
response.output[1].content[0]        # First content item
response.output[1].content[0].text   # The actual text!
```

## Important Notes

### 1. Multiple Output Types

The `output` list contains different types:
- **`type: "reasoning"`** - Internal reasoning process (skip this)
- **`type: "message"`** - The actual response (use this)

### 2. Content is a List

Even though there's usually only one content item, it's always a list:
```python
content = [
    {
        "type": "output_text",
        "text": "...",
        "annotations": [],
        "logprobs": []
    }
]
```

### 3. Reasoning Tokens

GPT-5 uses "reasoning tokens" internally:
```json
"usage": {
    "input_tokens": 1332,
    "output_tokens": 4108,
    "reasoning_tokens": 3136,  // ← New in GPT-5!
    "total_tokens": 5440
}
```

This means GPT-5 "thinks" before responding, using additional tokens.

## How app2.py Handles This

The updated `normalize_responses_output()` function now:

1. **Iterates through `response.output`**
2. **Skips reasoning outputs** (`type == "reasoning"`)
3. **Finds message outputs** (`type == "message"`)
4. **Extracts content list** from the message
5. **Gets text from each content item**
6. **Joins all text parts** into a single string

```python
for out in outputs:
    # Skip reasoning
    if getattr(out, "type", None) == "reasoning":
        continue
    
    # Handle message outputs
    if out.type == "message" and hasattr(out, "content"):
        content_list = out.content
        for content_item in content_list:
            if hasattr(content_item, "text"):
                text_parts.append(content_item.text)
```

## Why This Matters

The Responses API is designed for:
- **More complex reasoning** (hence the reasoning tokens)
- **Structured outputs** (multiple output types)
- **Better control** over response format

This is why GPT-5 requires a different API endpoint and structure compared to GPT-4o.

## Recent Enhancements (v2.1)

### Enhanced Parsing
- **Multiple extraction methods**: Checks for parsed JSON in `parsed`, `json`, `data` attributes
- **Direct JSON parsing**: Attempts to parse raw text as JSON directly
- **Better error reporting**: Shows actual keys returned vs expected keys when validation fails
- **Type normalization**: Ensures data types are correct (lists, strings, etc.)

### Additional Features
- **Google Cloud Vision API**: Integrated OCR support for scanned PDFs
- **UTF-8 CSV encoding**: All exports use UTF-8 for proper international character support
- **Persistent storage**: Data saved with atomic writes, persists forever until deleted
- **Beautiful notifications**: Fade-away success messages when saving analyses

## Testing

To verify the structure, the app now includes a debug panel that shows:
- The complete API response
- Response type and attributes
- Extracted text content
- Actual keys returned vs expected keys
- Troubleshooting suggestions

This helps diagnose any parsing issues immediately.

