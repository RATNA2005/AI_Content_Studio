import streamlit as st
from backend.generator import generate_content
from backend.export_docx import create_docx
from backend.export_pdf import create_pdf

if "history" not in st.session_state:
    st.session_state.history = []

st.set_page_config(
    page_title="AI Content Studio",
    page_icon="✍️",
    layout="wide"
)
# Title
st.title("AI Content Studio")

st.sidebar.header("Content Settings")

topic = st.sidebar.text_input("Enter Topic")

platform = st.sidebar.selectbox(
    "Select Platform",
    ["LinkedIn", "Instagram", "Blog", "YouTube"]
)

tone = st.sidebar.selectbox(
    "Select Tone",
    ["Professional", "Friendly", "Educational", "Funny", "Marketing"]
)

# Generate Button
if st.button("Generate Content"):

    if topic.strip():

        with st.spinner("Generating content..."):
            result = generate_content(
        topic=topic,
        platform=platform,
        tone=tone
        )
        st.success("Content generated successfully!")
        st.session_state.history.append(result)
        st.header("Generated Content")

        # Display Title
        st.subheader(result["title"])

        # Display Content
        st.write(result["content"])
        st.write(f"Character Count: {len(result['content'])}")

        # Display Hashtags
        st.write("### Hashtags")

        if result["hashtags"]:
            st.write(", ".join(result["hashtags"]))
        else:
            st.write("No hashtags available.")

        # ---------------- TXT DOWNLOAD ----------------
        st.download_button(
            label="Download as TXT",
            data=result["content"],
            file_name="generated_content.txt",
            mime="text/plain"
        )

        # ---------------- DOCX DOWNLOAD ----------------
        docx_path = create_docx(result["content"])

        with open(docx_path, "rb") as file:

            st.download_button(
                label="Download as DOCX",
                data=file,
                file_name="generated_content.docx",
                mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
            )

        # ---------------- PDF DOWNLOAD ----------------

        pdf_file = create_pdf(result["content"])

        st.download_button(
        label="Download as PDF",
        data=pdf_file,
        file_name="generated_content.pdf",
        mime="application/pdf"
        )

    else:
        st.warning("Please enter a topic.")

    st.header("Content History")

for i, item in enumerate(reversed(st.session_state.history), 1):

    with st.expander(f"Content {i}"):

        st.subheader(item["title"])
        st.write(item["content"])

        if item["hashtags"]:
            st.write(", ".join(item["hashtags"]))

st.markdown("---")
st.caption("Built with Streamlit + Groq")