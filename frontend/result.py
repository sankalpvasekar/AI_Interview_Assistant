"""
frontend/result.py
Renders the generated Q&A pairs and offers a downloadable report.
"""

import streamlit as st

from backend.formatter import format_for_download
from backend.utils import save_report


def render_results(qa_pairs: list[dict], meta: dict) -> None:
    st.subheader("3. Your Personalized Interview")

    if not qa_pairs:
        st.warning("No questions were generated. Please try again.")
        return

    st.caption(f"{len(qa_pairs)} question(s) generated for a "
               f"{meta.get('experience', '')} candidate — "
               f"{meta.get('interview_type', '')} / {meta.get('difficulty', '')}.")

    for item in qa_pairs:
        with st.container():
            st.markdown(
                f'<div class="qa-card">'
                f'<div class="qa-question">Q{item["number"]}. {item["question"]}</div>'
                f'<div>{item["answer"]}</div>'
                f'</div>',
                unsafe_allow_html=True,
            )

    report_text = format_for_download(qa_pairs, candidate_meta=meta)
    report_path = save_report(report_text)

    st.download_button(
        label="⬇ Download Full Report (.txt)",
        data=report_text,
        file_name=report_path.name,
        mime="text/plain",
    )
