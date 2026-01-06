"""
Essay Analyzer App
A Streamlit application for analyzing student essays using GPT-4 and Google Cloud Vision OCR.
"""

import streamlit as st
import os
import pandas as pd
import base64
from io import BytesIO
from datetime import datetime
from dotenv import load_dotenv
from openai import OpenAI
import json

# Load environment variables
load_dotenv()

# Initialize OpenAI client
openai_api_key = os.getenv("OPENAI_API_KEY")
if not openai_api_key:
    st.error("⚠️ OPENAI_API_KEY not found in .env file. Please add it.")
    st.stop()

client = OpenAI(api_key=openai_api_key)

# Initialize Google Cloud Vision client
google_api_key = os.getenv("GOOGLE_CLOUD_VISION_API_KEY")
if not google_api_key:
    st.error("⚠️ GOOGLE_CLOUD_VISION_API_KEY not found in .env file. Please add it.")
    st.stop()

# Configure Google Cloud Vision
os.environ['GOOGLE_APPLICATION_CREDENTIALS'] = None  # We'll use API key instead

# Initialize session state
if 'essay_results' not in st.session_state:
    st.session_state.essay_results = []


def extract_text_with_google_vision(image_bytes):
    """
    Extract text from image using Google Cloud Vision API.
    """
    try:
        # Use REST API with API key
        import requests
        
        # Encode image to base64
        image_base64 = base64.b64encode(image_bytes).decode('utf-8')
        
        # Google Cloud Vision API endpoint
        url = f"https://vision.googleapis.com/v1/images:annotate?key={google_api_key}"
        
        payload = {
            "requests": [
                {
                    "image": {
                        "content": image_base64
                    },
                    "features": [
                        {
                            "type": "DOCUMENT_TEXT_DETECTION"
                        }
                    ]
                }
            ]
        }
        
        headers = {
            "Content-Type": "application/json"
        }
        
        response = requests.post(url, json=payload, headers=headers)
        response.raise_for_status()
        
        result = response.json()
        
        if 'responses' in result and len(result['responses']) > 0:
            if 'fullTextAnnotation' in result['responses'][0]:
                extracted_text = result['responses'][0]['fullTextAnnotation']['text']
                return extracted_text
            else:
                return None
        else:
            return None
            
    except Exception as e:
        st.error(f"Error extracting text: {str(e)}")
        return None


def get_scoring_guide_prompt(assignment_type="personal"):
    """
    Get the scoring guide prompt based on assignment type.
    """
    if assignment_type == "personal":
        return """
You are an expert English Language Arts marker evaluating a Personal Response to Texts Assignment.

Evaluate the essay based on the following criteria:

**IDEAS AND IMPRESSIONS / PRESENTATION**

**FOCUS**

When marking Ideas and Impressions, consider:
- the student's exploration of the topic in relation to the prompting text(s)
- the student's ideas and reflection
- support in relation to the student's ideas and impressions

When marking Presentation, consider:
- voice in relation to the context created by the student in the chosen prose form
- stylistic choices (including quality and correctness of language and expression) and the student's creation of tone
- the student's development of a unifying and/or aesthetic effect

**SCORING LEVELS:**

**Excellent (E)**
- Exploration of topic is insightful. Perceptions and/or ideas are confident and discerning. Support is precise and aptly reinforces the student's ideas and impressions.
- Voice is convincing. Stylistic choices are precise and creation of tone is adept. The unifying and/or aesthetic effect is skillfully developed.

**Proficient (Pf)**
- Exploration of topic is purposeful. Perceptions and/or ideas are thoughtful and considered. Support is specific and strengthens the student's ideas and impressions.
- Voice is distinct. Stylistic choices are specific and creation of tone is competent. The unifying and/or aesthetic effect is capably developed.

**Satisfactory (S)**
- Exploration of topic is generalized. Perceptions and/or ideas are straightforward and relevant. Support is adequate and clarifies the student's ideas and impressions.
- Voice is apparent. Stylistic choices are adequate and creation of tone is conventional. The unifying and/or aesthetic effect is appropriately developed.

**Limited (L)**
- Exploration of topic is vague. Perceptions and/or ideas are superficial and/or ambiguous. Support is imprecise and/or ineffectively related to the student's ideas and impressions.
- Voice is undiscerning and/or unsuitable. Stylistic choices are imprecise and creation of tone is inconsistent. The unifying and/or aesthetic effect is inadequately developed.

**Poor (P)**
- Exploration of topic is minimal. Perceptions and/or ideas are undeveloped and/or irrelevant. Support is lacking and/or unrelated to the student's ideas and impressions.
- Voice is confused. Stylistic choices impede communication and creation of tone is ineffective. A unifying and/or aesthetic effect is haphazard or obscure.

**Insufficient (INS)**
Assign Insufficient when:
- the student has responded using a form other than prose OR
- the student has written so little that it is not possible to assess Ideas and Impressions OR
- there is no evidence that the topic presented in the assignment has been addressed OR
- there is no connection between the text(s) provided in the assignment and the student's response OR
- there is no evidence of an attempt to fulfill the task presented in the assignment.

Analyze the following essay and provide:
1. Overall Score (E, Pf, S, L, P, or INS)
2. Ideas and Impressions Score (E, Pf, S, L, P, or INS)
3. Presentation Score (E, Pf, S, L, P, or INS)
4. Detailed feedback explaining the scores
5. Strengths of the essay
6. Areas for improvement

Format your response as JSON with the following structure:
{
    "overall_score": "E/Pf/S/L/P/INS",
    "ideas_impressions_score": "E/Pf/S/L/P/INS",
    "presentation_score": "E/Pf/S/L/P/INS",
    "detailed_feedback": "Your detailed analysis here",
    "strengths": "List of strengths",
    "improvements": "Areas for improvement"
}
"""
    else:  # critical/analytical
        return """
You are an expert English Language Arts marker evaluating a Critical / Analytical Response to Literary Texts Assignment.

Evaluate the essay based on the following criteria:

**THOUGHT AND UNDERSTANDING**
- How effectively the student's ideas relate to the assignment
- The quality of the literary interpretations to show understanding of the text relative to the topic

**SUPPORTING EVIDENCE**
- The selection and quality of evidence
- How well the supporting evidence is employed, developed, and synthesized to support the student's ideas

**FORM AND STRUCTURE**
- The manner in which the student focuses, arranges, and shapes the discussion in response to the assignment
- How well a unifying effect or a controlling idea is developed and maintained

**MATTERS OF CHOICE**
- Diction
- Choices of syntactic structures (such as parallelism, balance, inversion)
- The extent to which stylistic choices contribute to the creation of voice

**MATTERS OF CORRECTNESS**
- Sentence construction (completeness, consistency, subordination, coordination, predication)
- Usage (accurate use of words according to convention and meaning)
- Grammar (subject-verb/pronoun-antecedent agreement, pronoun reference, consistency of tense)
- Mechanics (punctuation, spelling, capitalization)

**SCORING LEVELS:**

**Excellent (E)**
- Ideas are insightful and carefully considered, demonstrating comprehension of subtle distinctions. Literary interpretations are perceptive and illuminating.
- Support is precise and astutely chosen to reinforce ideas in a convincing way.
- A judicious arrangement of ideas contributes to a fluent discussion developed skillfully. The unifying effect is effectively presented and integrated.
- Diction is precise. Syntactic structures are effective and sometimes polished. Stylistic choices contribute to a skillful composition with a convincing voice.
- Demonstrates confident control of correct sentence construction, usage, grammar, and mechanics.

**Proficient (Pf)**
- Ideas are thoughtful and considered, demonstrating competent comprehension. Literary interpretations are revealing and sensible.
- Support is specific and well chosen to reinforce ideas in a persuasive way.
- A purposeful arrangement of ideas contributes to a controlled discussion developed capably. The unifying effect is coherently presented and sustained.
- Diction is specific. Syntactic structures are generally effective. Stylistic choices contribute to a considered composition with a capable voice.
- Demonstrates competent control of correct sentence construction, usage, grammar, and mechanics.

**Satisfactory (S)**
- Ideas are relevant and straightforward, demonstrating generalized comprehension. Literary interpretations are general but plausible.
- Support is general, adequate, and appropriately chosen but occasionally may lack persuasiveness.
- A straightforward arrangement of ideas provides direction for the discussion developed appropriately. The unifying effect is generally presented and maintained.
- Diction is adequate. Syntactic structures are straightforward, but attempts at complex structures may be awkward. Stylistic choices contribute to a conventional composition with an appropriate voice.
- Demonstrates control of the basics of correct sentence construction, usage, grammar, and mechanics.

**Limited (L)**
- Ideas are superficial or oversimplified, demonstrating weak comprehension. Literary interpretations are incomplete and/or literal.
- Support is inadequate, inaccurate, largely a restatement, and/or inappropriately chosen and thus lacks persuasiveness.
- A discernible but ineffectual arrangement provides some direction but is underdeveloped. A unifying effect is inconsistently maintained.
- Diction is imprecise and/or inappropriate. Syntactic structures are frequently awkward and/or ambiguous. Inadequate language choices contribute to a vague composition.
- Demonstrates faltering control of correct sentence construction, usage, grammar, and mechanics.

**Poor (P)**
- Ideas are largely absent or irrelevant. Little comprehension is demonstrated.
- Support is irrelevant, overgeneralized, lacks validity, and/or is absent.
- A haphazard arrangement provides little or no direction, and development is lacking or obscure. A unifying effect is absent.
- Diction is overgeneralized and/or inaccurate. Syntactic structures are uncontrolled or unintelligible. A lack of language choices contributes to a confused composition.
- Demonstrates lack of control of correct sentence construction, usage, grammar, and mechanics.

**Insufficient (INS)**
Assign Insufficient when:
- the student has written so little that it is not possible to assess Thought and Understanding and/or Supporting Evidence OR
- no reference has been made to literature studied OR
- the only literary reference present is to the text(s) provided in the first assignment OR
- there is no evidence of an attempt to address the assigned topic or to fulfill the task presented in the assignment.

Analyze the following essay and provide:
1. Overall Score (E, Pf, S, L, P, or INS)
2. Thought and Understanding Score (E, Pf, S, L, P, or INS)
3. Supporting Evidence Score (E, Pf, S, L, P, or INS)
4. Form and Structure Score (E, Pf, S, L, P, or INS)
5. Matters of Choice Score (E, Pf, S, L, P, or INS)
6. Matters of Correctness Score (E, Pf, S, L, P, or INS)
7. Detailed feedback explaining the scores
8. Strengths of the essay
9. Areas for improvement

Format your response as JSON with the following structure:
{
    "overall_score": "E/Pf/S/L/P/INS",
    "thought_understanding_score": "E/Pf/S/L/P/INS",
    "supporting_evidence_score": "E/Pf/S/L/P/INS",
    "form_structure_score": "E/Pf/S/L/P/INS",
    "matters_choice_score": "E/Pf/S/L/P/INS",
    "matters_correctness_score": "E/Pf/S/L/P/INS",
    "detailed_feedback": "Your detailed analysis here",
    "strengths": "List of strengths",
    "improvements": "Areas for improvement"
}
"""


def analyze_essay_with_gpt(essay_text, assignment_type="personal"):
    """
    Analyze essay using GPT-4 based on the scoring guide.
    """
    try:
        prompt = get_scoring_guide_prompt(assignment_type)
        full_prompt = f"{prompt}\n\nEssay Text:\n{essay_text}"
        
        response = client.chat.completions.create(
            model="gpt-4o",  # Using GPT-4o as GPT-5.1 doesn't exist yet
            messages=[
                {"role": "system", "content": "You are an expert English Language Arts marker. Always respond with valid JSON."},
                {"role": "user", "content": full_prompt}
            ],
            temperature=0.3,
            response_format={"type": "json_object"}
        )
        
        result_text = response.choices[0].message.content
        result_json = json.loads(result_text)
        return result_json
        
    except Exception as e:
        st.error(f"Error analyzing essay: {str(e)}")
        return None


def create_excel_file(results_df):
    """
    Create an Excel file from the results dataframe.
    """
    output = BytesIO()
    with pd.ExcelWriter(output, engine='openpyxl') as writer:
        results_df.to_excel(writer, index=False, sheet_name='Essay Results')
    output.seek(0)
    return output.getvalue()


# Main App
st.set_page_config(
    page_title="Essay Analyzer",
    page_icon="📝",
    layout="wide"
)

st.title("📝 Essay Analyzer")
st.markdown("Analyze student essays using GPT-4 and Google Cloud Vision OCR")

# Create tabs
tab1, tab2 = st.tabs(["Upload Essays and Analyse", "Results"])

with tab1:
    st.header("Upload and Analyze Essays")
    
    # Assignment type selection
    assignment_type = st.radio(
        "Select Assignment Type:",
        ["Personal Response to Texts", "Critical / Analytical Response to Literary Texts"],
        horizontal=True
    )
    
    assignment_type_key = "personal" if assignment_type == "Personal Response to Texts" else "critical"
    
    # File upload
    uploaded_files = st.file_uploader(
        "Upload Essay Images (PNG, JPG, JPEG)",
        type=["png", "jpg", "jpeg"],
        accept_multiple_files=True
    )
    
    if uploaded_files:
        st.write(f"**{len(uploaded_files)} file(s) uploaded**")
        
        if st.button("🚀 Analyze Essays", type="primary"):
            progress_bar = st.progress(0)
            status_text = st.empty()
            
            for idx, uploaded_file in enumerate(uploaded_files):
                status_text.text(f"Processing {uploaded_file.name} ({idx + 1}/{len(uploaded_files)})...")
                
                # Read image
                image_bytes = uploaded_file.read()
                
                # Extract text using OCR
                status_text.text(f"Extracting text from {uploaded_file.name}...")
                extracted_text = extract_text_with_google_vision(image_bytes)
                
                if not extracted_text:
                    st.warning(f"⚠️ Could not extract text from {uploaded_file.name}. Skipping...")
                    progress_bar.progress((idx + 1) / len(uploaded_files))
                    continue
                
                # Analyze with GPT
                status_text.text(f"Analyzing {uploaded_file.name} with GPT-4...")
                analysis_result = analyze_essay_with_gpt(extracted_text, assignment_type_key)
                
                if analysis_result:
                    # Store result
                    result_entry = {
                        "Student Name": uploaded_file.name.replace(".png", "").replace(".jpg", "").replace(".jpeg", ""),
                        "File Name": uploaded_file.name,
                        "Assignment Type": assignment_type,
                        "Timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                        "Extracted Text": extracted_text[:500] + "..." if len(extracted_text) > 500 else extracted_text,
                        **analysis_result
                    }
                    st.session_state.essay_results.append(result_entry)
                    st.success(f"✅ Successfully analyzed {uploaded_file.name}")
                else:
                    st.error(f"❌ Failed to analyze {uploaded_file.name}")
                
                progress_bar.progress((idx + 1) / len(uploaded_files))
            
            status_text.text("✅ Analysis complete!")
            st.balloons()

with tab2:
    st.header("Results")
    
    if st.session_state.essay_results:
        # Convert to DataFrame
        df = pd.DataFrame(st.session_state.essay_results)
        
        # Display results
        st.dataframe(df, use_container_width=True)
        
        # Download button
        excel_data = create_excel_file(df)
        st.download_button(
            label="📥 Download Results as Excel",
            data=excel_data,
            file_name=f"essay_results_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )
        
        # Clear results button
        if st.button("🗑️ Clear All Results"):
            st.session_state.essay_results = []
            st.rerun()
    else:
        st.info("No results yet. Upload and analyze essays in the 'Upload Essays and Analyse' tab.")

