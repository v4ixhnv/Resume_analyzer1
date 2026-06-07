import streamlit as st
import requests
import json

# Set up page configuration for premium feel
st.set_page_config(
    page_title="Resume Skill Extractor",
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Inject custom CSS for premium aesthetic
st.markdown("""
<style>
    /* Import modern font directly */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600&display=swap');
    
    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }
    
    .main {
        background: linear-gradient(135deg, #1e1e2f 0%, #15151e 100%);
        color: #f1f1f1;
    }
    
    h1 {
        background: -webkit-linear-gradient(45deg, #FF6B6B, #4ECDC4);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: 800;
        text-align: center;
        padding-bottom: 20px;
    }
    
    .stButton > button {
        background: linear-gradient(90deg, #4ECDC4, #556270);
        color: white;
        border-radius: 8px;
        border: none;
        padding: 10px 24px;
        font-weight: 600;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(78, 205, 196, 0.4);
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(78, 205, 196, 0.6);
    }
    
    .card-container {
        background: rgba(255, 255, 255, 0.05);
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255,255,255,0.1);
        border-radius: 12px;
        padding: 20px;
        margin-top: 20px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.3);
    }
    
    .metric-title {
        color: #A0B2C6;
        font-size: 0.9em;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    
    .skill-badge {
        display: inline-block;
        padding: 5px 12px;
        margin: 4px;
        border-radius: 20px;
        font-size: 0.85em;
        font-weight: 600;
    }
    
    .skill-present {
        background: rgba(78, 205, 196, 0.2);
        color: #4ECDC4;
        border: 1px solid rgba(78, 205, 196, 0.4);
    }

    .skill-missing {
        background: rgba(255, 107, 107, 0.2);
        color: #FF6B6B;
        border: 1px solid rgba(255, 107, 107, 0.4);
    }
</style>
""", unsafe_allow_html=True)

st.title("✨ AI Resume Skill Extractor")
st.markdown("<p style='text-align: center; color: #A0B2C6;'>Upload your PDF resume and compare it automatically with a Job Description using Fast NLP.</p>", unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    st.subheader("📄 Upload Resume")
    uploaded_file = st.file_uploader("Choose a PDF file", type="pdf")

with col2:
    st.subheader("🎯 Job Description")
    job_description = st.text_area("Paste the job requirements here:", height=150, placeholder="e.g. We are looking for a Software Engineer proficient in Python, FastAPI, and Docker...")

if st.button("🚀 Analyze Skills Gaps"):
    if uploaded_file is not None and job_description.strip() != "":
        with st.spinner("Analyzing text using fast NER..."):
            try:
                # We send the request over to our FastAPI backend
                files = {"file": (uploaded_file.name, uploaded_file.getvalue(), "application/pdf")}
                data = {"job_description": job_description}
                
                # Assuming backend is running locally on port 8000
                response = requests.post("http://localhost:8000/analyze", files=files, data=data)
                
                if response.status_code == 200:
                    result = response.json()
                    
                    st.markdown("<div class='card-container'>", unsafe_allow_html=True)
                    st.subheader("📊 Analysis Results")
                    
                    cols = st.columns(3)
                    with cols[0]:
                        st.markdown("<div class='metric-title'>Resume Skills found</div>", unsafe_allow_html=True)
                        st.markdown(f"<h2>{len(result['resume_skills'])}</h2>", unsafe_allow_html=True)
                    with cols[1]:
                        st.markdown("<div class='metric-title'>Job Req Skills</div>", unsafe_allow_html=True)
                        st.markdown(f"<h2>{len(result['job_description_skills'])}</h2>", unsafe_allow_html=True)
                    with cols[2]:
                        st.markdown("<div class='metric-title'>Missing Skills</div>", unsafe_allow_html=True)
                        st.markdown(f"<h2 style='color: #FF6B6B;'>{len(result['missing_skills'])}</h2>", unsafe_allow_html=True)
                    
                    st.divider()
                    
                    st.markdown("#### 🚫 Missing Skills (Gaps)")
                    if result['missing_skills']:
                        html_missing = "".join([f"<span class='skill-badge skill-missing'>{skill}</span>" for skill in result['missing_skills']])
                        st.markdown(html_missing, unsafe_allow_html=True)
                    else:
                        st.success("You have all the required skills mentioned in the job description! 🎉")
                        
                    st.markdown("<br>", unsafe_allow_html=True)
                    st.markdown("#### ✅ Extracted Resume Skills")
                    if result['resume_skills']:
                        html_present = "".join([f"<span class='skill-badge skill-present'>{skill}</span>" for skill in result['resume_skills']])
                        st.markdown(html_present, unsafe_allow_html=True)
                    else:
                        st.info("No tech skills recognized in the resume.")
                        
                    st.markdown("</div>", unsafe_allow_html=True)
                    
                else:
                    st.error(f"Error from API: {response.text}")
            except requests.exceptions.ConnectionError:
                st.error("Could not connect to backend. Please ensure the FastAPI server is running on http://localhost:8000.")
            except Exception as e:
                st.error(f"An unexpected error occurred: {str(e)}")
    else:
        st.warning("Please upload a PDF and provide a Job Description to begin.")
