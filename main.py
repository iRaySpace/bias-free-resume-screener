from dotenv import load_dotenv
import streamlit as st


def _show_candidates(data):
    st.subheader("Ranked Candidates (Anonymized)")
    data_by_score = sorted(data, key=lambda x: x.get("score"), reverse=True)
    for i, candidate in enumerate(data_by_score):
        left_column, right_column = st.columns([3, 1])
        
        with left_column:
            st.write(f"{candidate.get('name')} - Cosine Similarity Score: {candidate.get('score'):.2f}")
        
        with right_column:
            st.download_button(
                key=f"download-{i}",
                label="Download",
                data=candidate.get("file_content"),
                file_name=f"{candidate.get('name')}_resume.txt",
                mime="text",
            )


def main():
    import matching

    st.title("Bias-Free Resume Screening (PoC)")
    job_description = st.text_area("Job Description")
    uploaded_files = st.file_uploader("Upload Resumes", accept_multiple_files=True, type=["txt"])
    run_matching_button = st.button("Run Matching")

    if run_matching_button and job_description and uploaded_files:
        with st.spinner("Processing resumes, please wait..."):
            data = matching.execute(job_description, uploaded_files)
        
        st.success("Matching complete!")
        _show_candidates(data)


if __name__ == "__main__":
    load_dotenv()
    main()
