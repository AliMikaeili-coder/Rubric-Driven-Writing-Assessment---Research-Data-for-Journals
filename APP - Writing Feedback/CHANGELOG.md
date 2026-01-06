# Changelog

All notable changes to the ELA Writing Analyser will be documented in this file.

**Developed by Ali Mikaeili**

## [2.4] - Current Version

### Added
- ✅ **Standardized Text Metrics Pipeline**: One tokenizer (`standardized_tokenize()`) and one sentence splitter (`standardized_sentence_split()`) for all metrics
- ✅ **Raw TTR (Type-Token Ratio)**: Explicitly labeled metric - unique_tokens ÷ total_tokens (lowercased, punctuation-stripped, no lemmatization)
- ✅ **MATTR (Moving Average Type-Token Ratio)**: Window size 100 tokens, explicitly labeled
- ✅ **Lexical Density with spaCy POS Tags**: Uses spaCy POS tagging (nouns+verbs+adjectives+adverbs) for accurate calculation
- ✅ **spaCy Integration**: Requires `pip install spacy && python -m spacy download en_core_web_sm`
- ✅ **Automatic Metric Recalculation**: Metrics update automatically when text is edited in review box
- ✅ **Metric Definitions Panel**: Clear UI panel explaining all metric calculation rules
- ✅ **Enhanced Text Cleaning**: Removes assessment labels like "Example (E)", "Proficient (P)", "Excellent (Ex)", etc.

### Improved
- ✅ **100% Reproducibility**: All metrics use standardized functions ensuring same text = same results
- ✅ **Simplified Scoring Guide Adherence**: Scoring function strictly follows scoring guide without extra interpretation layers
- ✅ **Text Review Experience**: Editable text box with paragraph structure preserved
- ✅ **Metric Clarity**: All metrics explicitly labeled (Raw TTR, MATTR, LD)

### Fixed
- ✅ **Metric Consistency**: All metrics now use same tokenizer and sentence splitter
- ✅ **Lexical Density Accuracy**: Uses POS tags for accurate content word identification
- ✅ **Text Cleaning**: Removes more document artifacts and assessment labels

### Technical
- ✅ **Standardized Functions**: `standardized_tokenize()`, `standardized_sentence_split()`, `calculate_raw_ttr()`, `calculate_mattr()`, `calculate_lexical_density_pos()`
- ✅ **spaCy Dependency**: Added to requirements.txt
- ✅ **Simplified Scoring Prompt**: Removed interpretation layers, strictly follows scoring guide

## [2.3]

### Security
- ✅ **Removed Hardcoded API Keys**: API keys are now exclusively stored in `.env` files or Streamlit secrets
- ✅ **Security Best Practices**: No sensitive credentials in source code
- ✅ **Secure Key Management**: Clear error messages if API keys are missing (no fallback to hardcoded keys)

### Added
- ✅ **GPT-5.1 Integration**: Updated to latest OpenAI API (GPT-5.1 via Responses API)
- ✅ **Text Caching System**: Cached processed text ensures 100% consistency across multiple runs
- ✅ **Delete All Analyses**: Bulk delete button in Results tab to remove all saved analyses at once
- ✅ **Consistent Word Counting**: Deterministic word counting function - same text = same count always
- ✅ **Grammar-Aware Sentence Counting**: Comprehensive sentence counting with proper grammar rules
  - Handles abbreviations (Dr., Mr., Mrs., Ms., Prof., etc., e.g., i.e., vs., U.S., U.K.)
  - Protects decimal numbers (3.14, $5.50, 2.5%)
  - Handles ellipses (...), URLs, email addresses, time formats (3:30 p.m.)
  - Protects initials (J. Smith, A.B. Johnson, J.R.R. Tolkien)
- ✅ **Enhanced Metadata Cleaning**: Improved removal of headers, footers, page numbers, assignment titles
- ✅ **Simplified API Calls**: Removed nested retry logic for faster, more reliable analysis

### Improved
- ✅ **100% Consistency**: Same essay produces identical linguistic features every time
- ✅ **Loyalty to Essay Content**: Never modifies or forges student essay text - 100% faithful
  - Only removes document metadata (headers, footers, page numbers)
  - Never changes essay words, sentences, or content
  - All counting functions are read-only operations
- ✅ **Deterministic Processing**: All counting functions are deterministic and reproducible
- ✅ **Text Normalization**: Enhanced normalization for consistent processing
- ✅ **AI Count Validation**: Always uses consistent counts, overriding AI variations
- ✅ **Removed Detailed Examples Table**: Streamlined UI by removing redundant detailed examples table (kept Stylistic Features)
- ✅ **Optimized Analysis Flow**: Simplified retry logic - direct API calls with single fallback

### Fixed
- ✅ **Inconsistent Word Counts**: Fixed variations in word counts across multiple runs (was 969, 1010, 1064, now consistent)
- ✅ **Inconsistent Sentence Counts**: Fixed variations in sentence counts (was 9, 49, 47, 55, now consistent)
- ✅ **Metadata Interference**: Improved cleaning to exclude document metadata from linguistic analysis
- ✅ **Text Processing**: Ensured same file always produces same processed text
- ✅ **First Attempt Reliability**: Fixed issue where first attempt appeared to fail but second worked

### Technical
- ✅ **Text Caching**: Processed text cached in session state for consistency
- ✅ **Consistent Counting Functions**: `count_words_consistent()` and `count_sentences_consistent()`
- ✅ **Grammar Rules**: Comprehensive abbreviation, decimal, ellipsis, URL, email, time format handling
- ✅ **Documentation**: Added CRITICAL comments emphasizing loyalty to essay text
- ✅ **Simplified API Wrapper**: `call_responses_completion_simple()` for direct, reliable calls
- ✅ **Deterministic Functions**: All text processing functions are deterministic (same input = same output)

## [2.2]

### Added
- ✅ Excel export functionality: Export all analyses to a single Excel sheet
- ✅ Response normalization function: Automatically handles different AI response formats
- ✅ Unified Excel structure: All analyses in one sheet with organized columns
- ✅ Auto-sized Excel columns: Columns automatically adjust to content width
- ✅ Visual separators: Clear dividers between different analyses in Excel

### Improved
- ✅ Better validation: No more "missing keys" errors, automatic format conversion
- ✅ Data organization: All teacher commentaries and student essays in one Excel file
- ✅ Export workflow: Single button to download all analyses at once
- ✅ Error handling: Graceful handling of different response structures from AI

### Fixed
- ✅ Validation errors: Fixed "Invalid structure: Missing keys" errors
- ✅ Response format issues: Handles cases where AI returns different structures
- ✅ Excel export: Proper handling of sheet names and column widths

## [2.1]

### Added
- ✅ Google Cloud Vision API integration for OCR text extraction from scanned PDFs
- ✅ UTF-8 encoding for all CSV exports (proper international character support)
- ✅ Persistent data storage with atomic writes (data persists forever until explicitly deleted)
- ✅ Beautiful fade-away success notifications when saving analyses
- ✅ Enhanced error handling with detailed debug information
- ✅ Improved JSON parsing with multiple extraction methods
- ✅ Type normalization and validation for API responses
- ✅ Automatic backup creation on JSON corruption

### Improved
- ✅ Better error messages showing actual vs expected response keys
- ✅ Enhanced response parsing from Responses API (checks multiple locations)
- ✅ More robust data persistence (atomic writes prevent corruption)
- ✅ Improved user experience with visual feedback

### Fixed
- ✅ CSV encoding issues (now consistently UTF-8)
- ✅ Data persistence reliability (atomic writes)
- ✅ Response parsing edge cases
- ✅ Error handling and validation

## [2.0]

### Added
- GPT-5 support via Responses API (app2.py)
- Improved table display with expandable sections
- Enhanced error handling and debugging
- Automatic retry for truncated responses
- Better response parsing for Responses API

## [1.0]

### Initial Release
- GPT-4o support via Chat Completions API
- Teacher commentary analysis
- Student essay analysis
- Scoring guide integration
- Export functionality

