"""
frontend/animation.py
Loading screen with gradient icon, stage labels,
and animated progress line. Matches the SaaS design system.
"""

import time
# pyrefly: ignore [missing-import]
import streamlit as st

LOADING_STAGES = [
    ("Reading Resume", "📄"),
    ("Analyzing Skills", "🤖"),
    ("Generating Questions", "🧠"),
    ("Personalizing", "🎯"),
    ("Ready", "✅"),
]


class LoadingAnimation:
    """
    Usage:
        with LoadingAnimation() as anim:
            result = generate_interview(...)
            anim.finish()
    """

    def __init__(self, stages=None, seconds_per_stage: float = 0.7):
        self.stages = stages or LOADING_STAGES
        self.seconds_per_stage = seconds_per_stage
        self._placeholder = st.empty()
        self._progress = st.progress(0)

    def play_once(self) -> None:
        """Instant status indicator without sleep delays."""
        self._placeholder.markdown(
            """
            <div class="loading-card">
                <div class="loading-icon-circle">🤖</div>
                <div class="loading-title">Generating Interview...</div>
                <div class="loading-subtitle">
                    Analyzing your resume and crafting personalized questions...
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        self._progress.progress(0.5)

    def finish(self) -> None:
        self._progress.empty()
        self._placeholder.empty()

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self._placeholder.empty()
        self._progress.empty()
        return False
