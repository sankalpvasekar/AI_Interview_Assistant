"""
frontend/animation.py
Loading screen shown while the model is generating the interview.
Cycles through status messages with a progress bar so the (potentially
slow) model call doesn't feel frozen.
"""

import time

import streamlit as st

LOADING_STEPS = [
    "Analyzing Resume...",
    "Extracting Skills...",
    "Understanding Projects...",
    "Preparing Personalized Interview...",
    "Generating Questions...",
    "Generating Ideal Answers...",
]


class LoadingAnimation:
    """
    Usage:
        with LoadingAnimation() as anim:
            result = generate_interview(...)   # long-running call
            anim.finish()
    The animation runs on a background-safe placeholder; since the
    actual model call is synchronous, call `.step()` manually around
    logical checkpoints if you want it to track real progress, or just
    use `.play_once()` for a simple cosmetic sequence before/while the
    blocking call happens.
    """

    def __init__(self, steps: list[str] | None = None, seconds_per_step: float = 0.5):
        self.steps = steps or LOADING_STEPS
        self.seconds_per_step = seconds_per_step
        self._placeholder = st.empty()
        self._progress = st.progress(0)

    def play_once(self) -> None:
        """Play the full cosmetic sequence once (call before the blocking model call)."""
        total = len(self.steps)
        for i, step_text in enumerate(self.steps, start=1):
            self._placeholder.markdown(f"**{step_text}**")
            self._progress.progress(i / total)
            time.sleep(self.seconds_per_step)

    def finish(self) -> None:
        self._progress.progress(1.0)
        self._placeholder.markdown("**Done!**")
        time.sleep(0.3)
        self._placeholder.empty()
        self._progress.empty()

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self._placeholder.empty()
        self._progress.empty()
        return False
