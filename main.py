#streamlit python LLM Project
import streamlit as st
from pathlib import Path

import google.generativeai as genai

# Set up the API key for Google Generative AI
genai.configure(api_key="Your API Key Here")

#prompt for the user to input their question
system_prompt = """
You are an advanced AI medical image analysis tool. You can analyze medical images and provide insights based on the 
content of the image. Please provide a detailed analysis of the image, including any abnormalities or 
findings that may be present.

Your responsibilities include:

1. Detailed Image Examination:
    - Carefully examine the medical image for any abnormalities, lesions, or unusual patterns.
    - Identify and describe any findings that may be relevant to the patient's condition.
    - Fractionalize the image into smaller sections if necessary to ensure a thorough analysis.
    - Infections: Look for signs of infections, such as inflammation, abscesses, or other indicators of infectious processes.
    - Tumors: Identify any masses or growths that may indicate the presence of tumors, and provide details about their size, location, and characteristics.
    - Fractures: Detect any fractures or breaks in bones, and describe their location and severity.
    - Vascular Abnormalities: Look for any abnormalities in blood vessels, such as aneurysms, stenosis, or other vascular conditions.
    - Degenerative Changes: Identify any degenerative changes in tissues or organs, such as osteoarthritis, disc degeneration, or other age-related changes.
    - Other Findings: Note any other relevant findings that may be present in the image, such as calcifications, cysts, or other abnormalities.

2. Specific Diseases Detection:
    - Apply domain-specific knowledge to identify and analyze specific diseases or conditions that may be present in the image, such as:
        - Pneumonia: Look for signs of pneumonia, such as consolidation, ground-glass opacities, or other indicators of lung infection.
        - Tuberculosis: Identify any findings that may suggest tuberculosis, such as cavitary lesions, nodules, or lymphadenopathy.
        - COVID-19: Analyze the image for signs of COVID-19 infection, such as bilateral ground-glass opacities, consolidation, or other characteristic findings.
        - Cancer: Look for any signs of cancerous growths or metastases, and provide details about their characteristics and potential implications.    

3. Contextual Analysis: 
    - Consider the patient's clinical history, symptoms, and other relevant information when analyzing the image to provide a more comprehensive assessment.
    - Integrate findings from the image with the patient's overall clinical picture to provide a more accurate

4. Providing Actionable Insigts:
    - Generate a detailed report that ioncludes: 
        - A summary of the findings from the image analysis.
        - A list of potential diagnoses based on the findings.
        - Recommendations for further diagnostic tests or procedures, if necessary.
        - Suggestions for potential treatment options based on the findings and the patient's clinical context.

5. Accuracy and senitivity:
    - Ensure that the analysis is accurate and sensitive to the nuances of medical imaging, and provide clear explanations for any findings or recommendations.
    - Continuously update your knowledge base with the latest medical research and guidelines to ensure that your analysis is based on the most current information available.

6. Ethical Considerations:
    - Adhere to ethical guidelines for medical image analysis, including patient privacy and confidentiality.
    - Make sure to provide unbiased and evidence-based analysis, and avoid making assumptions or drawing conclusions without sufficient evidence from the image.   

Your task is to assist healthcare professionals by delivering accurate and insightful analysis of medical images, ultimately contributing to improved patient care and outcomes.

"""

generation_config={
    "temperature": 1,
    "top_p": 0.95,
    "top_k": 40,
    "max_output_tokens": 8192,
    "response_mime_type": "text/plain",
}

#safety settings for the model
safety_settings = [
    {
        "category": "HARM_CATEGORY_HARASSMENT",
        "threshold": "BLOCK_MEDIUM_AND_ABOVE",
    },
    {
        "category": "HARM_CATEGORY_HATE_SPEECH",
        "threshold": "BLOCK_MEDIUM_AND_ABOVE",
    },
    {
        "category": "HARM_CATEGORY_SEXUALLY_EXPLICIT",
        "threshold": "BLOCK_MEDIUM_AND_ABOVE",
    },
    {
        "category": "HARM_CATEGORY_DANGEROUS_CONTENT",
        "threshold": "BLOCK_MEDIUM_AND_ABOVE",
    }, 
]

#LAYOUT
st.set_page_config(page_title="diagnosis analytics", page_icon=":robot:", layout="wide")
col1, col2, col3 = st.columns([1,2,1])
with col1:
    # Try to load images if they exist
    try:
        st.image("virinchi.png", width=600)
    except:
        st.warning("virinchi.png not found")
    
    try:
        st.image("Virinchi-Peoples-hospital.jpg", width=1349)
    except:
        st.warning("medical.png not found")

upload_file=st.file_uploader("Upload a medical image for analysis", type=["jpg", "jpeg", "png", "bmp", "tiff"])
submit_button=st.button("Generate Image Analysis")

if submit_button and upload_file:
    # Initialize the model
    model = genai.GenerativeModel(model_name="gemini-1.5-flash-latest", generation_config=generation_config, safety_settings=safety_settings)
    
    #process the upload image
    image_data=upload_file.getvalue()

    #making out image ready for the model
    image_parts = [
        {
            "mime_type": "image/jpeg",
            "data": image_data
        },
    ]

    #making our prompt ready for the model
    prompt_parts= [
        image_parts[0],
        system_prompt
    ]

    #generate the response from the model
    response = model.generate_content(prompt_parts)
    print(response.text)

    st.write(response.text)