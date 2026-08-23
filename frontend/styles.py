"""
frontend/styles.py
Complete CSS design system for the AI Interview Assistant.
Dark theme with purple-blue gradients, dark cards,
soft shadows, and generous spacing.
"""

# pyrefly: ignore [missing-import]
import streamlit as st

CUSTOM_CSS = """<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');
@import url('https://fonts.googleapis.com/css2?family=Sora:wght@400;500;700&family=Space+Grotesk:wght@400;500;700&display=swap');


:root {
    --primary-start: #ff2d78;
    --primary-end: #8c0038;
    --primary: #ff2d78;
    --on-primary: #1a0010;
    --secondary: #00ffcc;
    --tertiary: #ffe04a;
    
    --bg-app: #0b1326;
    --bg-card: rgba(23, 31, 51, 0.5);
    --bg-card-hover: rgba(34, 42, 61, 0.75);
    --bg-elevated: rgba(40, 40, 62, 0.9);
    
    --text-primary: #e8e0f0;
    --text-secondary: #a098b0;
    --text-muted: #5a5068;
    
    --border-card: rgba(255, 255, 255, 0.1);
    --border-qa: rgba(208, 188, 255, 0.3);
    --border-subtle: rgba(48, 40, 64, 0.5);
}

body {
    background-color: #0b1326 !important;
    background-image: radial-gradient(circle at 15% 50%, rgba(139, 92, 246, 0.15), transparent 25%),
                      radial-gradient(circle at 85% 30%, rgba(139, 92, 246, 0.1), transparent 25%) !important;
    background-attachment: fixed !important;
}

.glass-panel {
    background: rgba(23, 31, 51, 0.5);
    backdrop-filter: blur(24px);
    -webkit-backdrop-filter: blur(24px);
    border: 1px solid rgba(255, 255, 255, 0.1);
    border-top: 1px solid rgba(255, 255, 255, 0.15);
    border-left: 1px solid rgba(255, 255, 255, 0.15);
    box-shadow: 0 30px 40px -15px rgba(0, 0, 0, 0.4);
}

.glass-button-secondary {
    background: rgba(218, 226, 253, 0.05);
    border: 1px solid rgba(255, 255, 255, 0.1);
}

.glass-button-secondary:hover {
    box-shadow: 0 0 15px rgba(208, 188, 255, 0.2);
    border-color: rgba(208, 188, 255, 0.3);
}

.gradient-text {
    background: linear-gradient(135deg, #d0bcff, #a078ff);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.pulse-border {
    animation: pulse-border-anim 2s infinite;
}

@keyframes pulse-border-anim {
    0% { border-color: rgba(208, 188, 255, 0.3); }
    50% { border-color: rgba(208, 188, 255, 0.8); box-shadow: 0 0 15px rgba(208, 188, 255, 0.2); }
    100% { border-color: rgba(208, 188, 255, 0.3); }
}

/* ═══════════════════════════════════════════════════════════
   GLOBAL LAYOUT & LUMINA GLASSMORPHISM
   ═══════════════════════════════════════════════════════════ */
html, body, .stApp {
    background: radial-gradient(circle at 50% 0%, #1e1b4b 0%, #0b1326 70%) !important;
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif !important;
    color: var(--text-primary) !important;
}
.main .block-container {
    max-width: 1200px !important;
    padding-top: 0.5rem !important;
    padding-bottom: 4rem !important;
    padding-left: 2rem !important;
    padding-right: 2rem !important;
    margin: 0 auto !important;
}
#MainMenu, header, footer {
    visibility: hidden;
}

/* ═══════════════════════════════════════════════════════════
   NAVBAR (Stitch Header Style)
   ═══════════════════════════════════════════════════════════ */
.navbar {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 1rem 1.5rem;
    margin-bottom: 2rem;
    position: sticky;
    top: 0;
    z-index: 100;
    background: rgba(11, 19, 38, 0.75);
    backdrop-filter: blur(20px);
    -webkit-backdrop-filter: blur(20px);
    border: 1px solid var(--border-card);
    border-radius: 20px;
    box-shadow: 0 10px 30px rgba(0, 0, 0, 0.3);
}
.navbar-brand {
    display: flex;
    align-items: center;
    gap: 0.75rem;
}
.navbar-logo {
    width: 40px;
    height: 40px;
    border-radius: 12px;
    background: linear-gradient(135deg, var(--primary-start), var(--primary-end));
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 1.25rem;
    color: white;
    box-shadow: 0 0 15px rgba(139, 92, 246, 0.5);
}
.navbar-title {
    font-size: 1.25rem;
    font-weight: 700;
    color: var(--text-primary);
    letter-spacing: -0.02em;
}
.navbar-links {
    display: flex;
    gap: 0.5rem;
    align-items: center;
}
.navbar-link {
    font-size: 0.88rem;
    font-weight: 500;
    color: var(--text-secondary);
    padding: 0.5rem 1rem;
    border-radius: 9999px;
    transition: all 0.25s ease;
    cursor: pointer;
    text-decoration: none;
}
.navbar-link:hover {
    color: #ffffff;
    background: rgba(139, 92, 246, 0.15);
}
.navbar-link-active {
    color: #ffffff;
    font-weight: 600;
    background: linear-gradient(135deg, rgba(139, 92, 246, 0.3), rgba(109, 59, 215, 0.3));
    border: 1px solid rgba(139, 92, 246, 0.4);
}
.navbar-right {
    display: flex;
    align-items: center;
    gap: 0.75rem;
}

/* ═══════════════════════════════════════════════════════════
   STATUS PILL
   ═══════════════════════════════════════════════════════════ */
.status-pill-wrap {
    display: flex;
    justify-content: center;
    margin-bottom: 1.5rem;
}
.status-pill {
    display: inline-flex;
    align-items: center;
    gap: 0.5rem;
    padding: 0.4rem 1rem;
    border-radius: 9999px;
    font-size: 0.78rem;
    font-weight: 600;
    border: 1px solid;
}
.status-pill-online {
    background: rgba(22, 163, 74, 0.15);
    color: #86efac;
    border-color: rgba(22, 163, 74, 0.3);
}
.status-pill-offline {
    background: rgba(239, 68, 68, 0.15);
    color: #fca5a5;
    border-color: rgba(239, 68, 68, 0.3);
}
.status-pill-loading {
    background: rgba(234, 179, 8, 0.15);
    color: #fde047;
    border-color: rgba(234, 179, 8, 0.3);
}
.status-dot {
    width: 8px;
    height: 8px;
    border-radius: 50%;
}
.status-dot-online {
    background: #16a34a;
    box-shadow: 0 0 6px rgba(22, 163, 74, 0.6);
    animation: pulse-glow 2s infinite;
}
.status-dot-offline {
    background: #ef4444;
}
.status-dot-loading {
    background: #eab308;
    animation: pulse-glow 1s infinite;
}
@keyframes pulse-glow {
    0%, 100% { opacity: 1; }
    50% { opacity: 0.4; }
}

/* ═══════════════════════════════════════════════════════════
   HERO SECTION
   ═══════════════════════════════════════════════════════════ */
.hero {
    background: linear-gradient(135deg, var(--primary-start) 0%, var(--primary-end) 100%);
    border-radius: 24px;
    padding: 3.5rem 2.5rem;
    text-align: center;
    color: #ffffff;
    position: relative;
    overflow: hidden;
    box-shadow: 0 20px 60px rgba(102, 126, 234, 0.3);
    margin-bottom: 2rem;
}
.hero::before {
    content: '';
    position: absolute;
    top: -80px;
    left: -80px;
    width: 400px;
    height: 400px;
    background: radial-gradient(circle, rgba(255,255,255,0.1) 0%, transparent 70%);
    pointer-events: none;
}
.hero::after {
    content: '';
    position: absolute;
    bottom: -60px;
    right: -60px;
    width: 300px;
    height: 300px;
    background: radial-gradient(circle, rgba(255,255,255,0.07) 0%, transparent 70%);
    pointer-events: none;
}
.hero-icon-wrap {
    width: 72px;
    height: 72px;
    border-radius: 18px;
    background: rgba(255, 255, 255, 0.15);
    backdrop-filter: blur(8px);
    display: flex;
    align-items: center;
    justify-content: center;
    margin: 0 auto 1.5rem auto;
    font-size: 2rem;
    position: relative;
    z-index: 1;
    border: 1px solid rgba(255, 255, 255, 0.2);
}
.hero-title {
    font-size: 2.6rem;
    font-weight: 800;
    letter-spacing: -0.02em;
    line-height: 1.15;
    margin-bottom: 1rem;
    position: relative;
    z-index: 1;
}
.hero-subtitle {
    font-size: 1.05rem;
    font-weight: 400;
    line-height: 1.65;
    color: rgba(255, 255, 255, 0.9);
    max-width: 580px;
    margin: 0 auto 2rem auto;
    position: relative;
    z-index: 1;
}
.hero-actions {
    display: flex;
    gap: 1rem;
    justify-content: center;
    flex-wrap: wrap;
    position: relative;
    z-index: 1;
}
.hero-btn-primary {
    background: #ffffff;
    color: var(--primary-start);
    font-size: 1rem;
    font-weight: 700;
    padding: 0.85rem 2.2rem;
    border-radius: 14px;
    border: none;
    box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2);
    cursor: pointer;
    transition: all 0.25s ease;
}
.hero-btn-primary:hover {
    transform: translateY(-2px);
    box-shadow: 0 8px 25px rgba(0, 0, 0, 0.3);
}
.hero-btn-secondary {
    background: rgba(255, 255, 255, 0.15);
    backdrop-filter: blur(4px);
    color: #ffffff;
    font-size: 1rem;
    font-weight: 600;
    padding: 0.85rem 2.2rem;
    border-radius: 14px;
    border: 1px solid rgba(255, 255, 255, 0.3);
    cursor: pointer;
    transition: all 0.25s ease;
}
.hero-btn-secondary:hover {
    background: rgba(255, 255, 255, 0.25);
}

/* ═══════════════════════════════════════════════════════════
   FEATURE CARDS
   ═══════════════════════════════════════════════════════════ */
.feature-card {
    background: var(--bg-card);
    backdrop-filter: blur(12px);
    -webkit-backdrop-filter: blur(12px);
    border: 1px solid var(--border-card);
    border-radius: 24px;
    padding: 1.5rem 1.2rem;
    text-align: center;
    box-shadow: 0 10px 30px rgba(0, 0, 0, 0.2);
    transition: all 0.25s ease;
    display: flex;
    flex-direction: column;
    align-items: center;
    height: 100%;
}
.feature-card:hover {
    background: var(--bg-card-hover);
    box-shadow: 0 8px 30px rgba(102, 126, 234, 0.2);
    transform: translateY(-3px);
    border-color: rgba(102, 126, 234, 0.3);
}
.feature-icon {
    width: 52px;
    height: 52px;
    border-radius: 14px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 1.5rem;
    margin-bottom: 1rem;
}
.feature-icon-resume { background: linear-gradient(135deg, rgba(240,147,251,0.2), rgba(245,87,108,0.2)); }
.feature-icon-ai { background: linear-gradient(135deg, rgba(102,126,234,0.2), rgba(118,75,162,0.2)); }
.feature-icon-voice { background: linear-gradient(135deg, rgba(79,172,254,0.2), rgba(0,242,254,0.2)); }
.feature-icon-report { background: linear-gradient(135deg, rgba(67,233,123,0.2), rgba(56,249,215,0.2)); }
.feature-title {
    font-size: 1rem;
    font-weight: 700;
    color: var(--text-primary);
    margin-bottom: 0.4rem;
}
.feature-desc {
    font-size: 0.85rem;
    color: var(--text-secondary);
    line-height: 1.5;
}

/* ═══════════════════════════════════════════════════════════
   HOW IT WORKS — stepper
   ═══════════════════════════════════════════════════════════ */
.how-it-works-steps {
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    position: relative;
    padding: 1rem 0;
    max-width: 800px;
    margin: 0 auto;
}
.how-it-works-steps::before {
    content: '';
    position: absolute;
    top: 28px;
    left: 40px;
    right: 40px;
    height: 2px;
    background: linear-gradient(90deg, var(--primary-start), var(--primary-end));
    opacity: 0.3;
    z-index: 0;
}
.how-step {
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 0.5rem;
    position: relative;
    z-index: 1;
    flex: 1;
}
.how-step-num {
    width: 36px;
    height: 36px;
    border-radius: 50%;
    background: linear-gradient(135deg, var(--primary-start), var(--primary-end));
    color: #ffffff;
    font-size: 0.8rem;
    font-weight: 700;
    display: flex;
    align-items: center;
    justify-content: center;
    box-shadow: 0 2px 8px rgba(102, 126, 234, 0.4);
}
.how-step-label {
    font-size: 0.7rem;
    font-weight: 600;
    color: var(--text-secondary);
    text-align: center;
    max-width: 80px;
    line-height: 1.3;
}

/* ═══════════════════════════════════════════════════════════
   SECTION CARDS (Upload, Config, Results)
   ═══════════════════════════════════════════════════════════ */
.section-card {
    background: var(--bg-card);
    backdrop-filter: blur(16px);
    -webkit-backdrop-filter: blur(16px);
    border: 1px solid var(--border-card);
    border-radius: 24px;
    padding: 2.2rem;
    margin-bottom: 1.5rem;
    box-shadow: 0 10px 30px rgba(0, 0, 0, 0.25);
    transition: all 0.25s ease;
    position: relative;
}
.section-card:hover {
    background: var(--bg-card-hover);
    box-shadow: 0 8px 30px rgba(0, 0, 0, 0.4);
}
.section-card-header {
    text-align: center;
    margin-bottom: 1.5rem;
}
.section-icon-badge {
    width: 64px;
    height: 64px;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 1.8rem;
    margin: 0 auto 1rem auto;
}
.section-icon-pink { background: linear-gradient(135deg, rgba(240,147,251,0.25), rgba(245,87,108,0.25)); }
.section-icon-blue { background: linear-gradient(135deg, rgba(79,172,254,0.25), rgba(0,242,254,0.25)); }
.section-icon-green { background: linear-gradient(135deg, rgba(67,233,123,0.25), rgba(56,249,215,0.25)); }
.section-icon-purple { background: linear-gradient(135deg, rgba(102,126,234,0.25), rgba(118,75,162,0.25)); }
.section-title {
    font-size: 1.4rem;
    font-weight: 700;
    color: var(--text-primary);
    margin-bottom: 0.4rem;
}
.section-subtitle {
    font-size: 0.95rem;
    color: var(--text-secondary);
    line-height: 1.5;
    max-width: 500px;
    margin: 0 auto;
}

/* ═══════════════════════════════════════════════════════════
   UPLOAD AREA
   ═══════════════════════════════════════════════════════════ */
.upload-drop-area {
    width: 100%;
    border: 2px dashed rgba(102, 126, 234, 0.3);
    border-radius: 16px;
    padding: 2.5rem 1.5rem;
    background: rgba(37, 40, 54, 0.5);
    text-align: center;
    transition: all 0.25s ease;
    cursor: pointer;
    margin-bottom: 1rem;
}
.upload-drop-area:hover {
    border-color: var(--primary-start);
    background: rgba(102, 126, 234, 0.08);
}
.upload-icon-large {
    font-size: 2.5rem;
    margin-bottom: 0.75rem;
    color: var(--text-secondary);
}
.upload-text-main {
    font-size: 1rem;
    font-weight: 600;
    color: var(--text-primary);
    margin-bottom: 0.3rem;
}
.upload-text-sub {
    font-size: 0.85rem;
    color: var(--text-secondary);
}
.upload-formats {
    font-size: 0.75rem;
    color: var(--text-muted);
    margin-top: 0.75rem;
    opacity: 0.7;
}

/* ═══════════════════════════════════════════════════════════
   METADATA CHIPS / TAGS
   ═══════════════════════════════════════════════════════════ */
.meta-chips {
    display: flex;
    flex-wrap: wrap;
    gap: 0.5rem;
    margin-top: 0.5rem;
}
.meta-chip {
    display: inline-block;
    background: rgba(102, 126, 234, 0.15);
    color: var(--primary-start);
    padding: 0.3rem 0.85rem;
    border-radius: 9999px;
    font-size: 0.78rem;
    font-weight: 600;
    border: 1px solid rgba(102, 126, 234, 0.2);
}

/* ═══════════════════════════════════════════════════════════
   PROGRESS BAR
   ═══════════════════════════════════════════════════════════ */
.progress-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 0.5rem;
}
.progress-label {
    font-size: 0.82rem;
    font-weight: 600;
    color: var(--text-secondary);
}
.progress-stats {
    display: flex;
    gap: 1.2rem;
    font-size: 0.78rem;
    font-weight: 600;
    color: var(--text-secondary);
}
.progress-stat-item {
    display: flex;
    align-items: center;
    gap: 0.3rem;
}
.stProgress {
    margin-bottom: 1.5rem;
}
.stProgress > div > div {
    background: linear-gradient(90deg, var(--primary-start), var(--primary-end)) !important;
    border-radius: 9999px !important;
}

/* ═══════════════════════════════════════════════════════════
   Q&A CARDS
   ═══════════════════════════════════════════════════════════ */
.qa-card {
    background: var(--bg-card);
    border: 1px solid var(--border-qa);
    border-radius: 16px;
    padding: 1.8rem 2rem;
    margin-bottom: 1.5rem;
    box-shadow: 0 4px 20px rgba(0, 0, 0, 0.3);
    position: relative;
    overflow: hidden;
    transition: all 0.3s ease;
}
.qa-card::before {
    content: '';
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    height: 4px;
    background: linear-gradient(90deg, var(--primary-start), var(--primary-end));
}
.qa-card:hover {
    background: var(--bg-card-hover);
    box-shadow: 0 8px 35px rgba(102, 126, 234, 0.2);
    transform: translateY(-2px);
}
.qa-header {
    display: flex;
    align-items: flex-start;
    gap: 1rem;
    margin-bottom: 1.25rem;
}
.qa-number {
    width: 44px;
    height: 44px;
    border-radius: 50%;
    background: linear-gradient(135deg, var(--primary-start), var(--primary-end));
    color: #ffffff;
    font-weight: 700;
    font-size: 1rem;
    display: flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
    box-shadow: 0 3px 10px rgba(102, 126, 234, 0.4);
}
.qa-question-text {
    font-size: 1.15rem;
    font-weight: 600;
    color: var(--text-primary);
    line-height: 1.5;
    padding-top: 0.4rem;
}

/* ── Answer Boxes ── */
.answer-label {
    font-size: 0.72rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    margin-bottom: 0.4rem;
    margin-top: 0.75rem;
    display: flex;
    align-items: center;
    gap: 0.4rem;
}
.answer-label-ideal { color: var(--success-text); }
.answer-label-user { color: #60a5fa; }

.ideal-answer-box {
    background: var(--success-bg);
    border: 1px solid var(--success-border);
    border-radius: 14px;
    padding: 1.2rem 1.5rem;
    color: var(--success-text);
    font-size: 0.95rem;
    line-height: 1.7;
    margin-top: 0.3rem;
}
.user-answer-box {
    background: linear-gradient(135deg, rgba(37, 99, 235, 0.15), rgba(147, 51, 234, 0.15));
    border: 1px solid rgba(96, 165, 250, 0.3);
    border-radius: 14px;
    padding: 1.2rem 1.5rem;
    color: #bfdbfe;
    font-size: 0.95rem;
    line-height: 1.7;
    margin-top: 0.3rem;
}
.empty-answer-box {
    background: rgba(37, 40, 54, 0.5);
    border: 2px dashed var(--border-qa);
    border-radius: 14px;
    padding: 1.2rem 1.5rem;
    color: var(--text-muted);
    font-size: 0.88rem;
    font-style: italic;
    text-align: center;
    margin-top: 0.3rem;
}

/* ═══════════════════════════════════════════════════════════
   EVALUATION CARD
   ═══════════════════════════════════════════════════════════ */
.eval-card {
    background: var(--bg-card);
    border: 1px solid var(--border-card);
    border-radius: 16px;
    padding: 1.5rem;
    box-shadow: 0 2px 12px rgba(0, 0, 0, 0.3);
}
.eval-score-circle {
    width: 64px;
    height: 64px;
    border-radius: 50%;
    background: linear-gradient(135deg, var(--primary-start), var(--primary-end));
    color: #ffffff;
    font-size: 1.3rem;
    font-weight: 800;
    display: flex;
    align-items: center;
    justify-content: center;
    box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4);
}
.eval-section-title {
    font-size: 0.78rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    margin-bottom: 0.5rem;
}
.eval-strengths { color: var(--success-text); }
.eval-improve { color: #fb923c; }

/* ═══════════════════════════════════════════════════════════
   COMPLETION CARD
   ═══════════════════════════════════════════════════════════ */
.completion-card {
    background: var(--bg-card);
    border: 1px solid var(--border-card);
    border-radius: 20px;
    padding: 3rem 2rem;
    text-align: center;
    box-shadow: 0 10px 40px rgba(0, 0, 0, 0.4);
    position: relative;
    overflow: hidden;
}
.completion-card::before {
    content: '';
    position: absolute;
    top: -100px;
    right: -100px;
    width: 300px;
    height: 300px;
    background: radial-gradient(circle, rgba(102,126,234,0.1), transparent 70%);
    pointer-events: none;
}
.completion-icon {
    width: 80px;
    height: 80px;
    border-radius: 50%;
    background: linear-gradient(135deg, var(--green-start), var(--green-end));
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 2.2rem;
    margin: 0 auto 1.5rem auto;
    box-shadow: 0 6px 20px rgba(67, 233, 123, 0.4);
    color: #ffffff;
}
.completion-title {
    font-size: 2rem;
    font-weight: 800;
    color: var(--text-primary);
    margin-bottom: 0.5rem;
}
.completion-subtitle {
    font-size: 1rem;
    color: var(--text-secondary);
    margin-bottom: 2rem;
}
.metric-grid {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 1rem;
    max-width: 400px;
    margin: 0 auto 2rem auto;
}
.metric-item {
    background: var(--bg-elevated);
    border-radius: 14px;
    padding: 1rem;
    text-align: center;
    border: 1px solid var(--border-card);
}
.metric-value {
    font-size: 1.8rem;
    font-weight: 800;
    color: var(--primary-start);
    line-height: 1.2;
}
.metric-label {
    font-size: 0.72rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    color: var(--text-secondary);
    margin-top: 0.2rem;
}

/* ═══════════════════════════════════════════════════════════
   BUTTONS
   ═══════════════════════════════════════════════════════════ */
.stButton > button {
    border-radius: 12px !important;
    font-family: 'Inter', sans-serif !important;
    font-weight: 600 !important;
    font-size: 0.88rem !important;
    padding: 0.55rem 1.5rem !important;
    transition: all 0.2s ease !important;
    border: 1px solid var(--border-qa) !important;
    background: var(--bg-elevated) !important;
    color: var(--text-primary) !important;
    box-shadow: 0 1px 4px rgba(0,0,0,0.3) !important;
}
.stButton > button:hover {
    border-color: var(--primary-start) !important;
    color: var(--primary-start) !important;
    box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3) !important;
    transform: translateY(-1px) !important;
}
.stButton > button[kind="primary"], .stButton > button[data-testid="stBaseButton-primary"] {
    background: linear-gradient(135deg, var(--primary-start), var(--primary-end)) !important;
    color: #ffffff !important;
    border: none !important;
    box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4) !important;
}
.stButton > button[kind="primary"]:hover, .stButton > button[data-testid="stBaseButton-primary"]:hover {
    box-shadow: 0 6px 25px rgba(102, 126, 234, 0.5) !important;
    opacity: 0.95 !important;
}

/* Download button */
.stDownloadButton > button {
    background: linear-gradient(135deg, var(--green-start), var(--green-end)) !important;
    color: #ffffff !important;
    border: none !important;
    font-weight: 700 !important;
    font-size: 0.95rem !important;
    border-radius: 14px !important;
    padding: 0.7rem 2rem !important;
    box-shadow: 0 4px 15px rgba(67, 233, 123, 0.3) !important;
}
.stDownloadButton > button:hover {
    box-shadow: 0 6px 25px rgba(67, 233, 123, 0.5) !important;
    transform: translateY(-2px) !important;
}

/* ═══════════════════════════════════════════════════════════
   FORM CONTROLS
   ═══════════════════════════════════════════════════════════ */
.stSelectbox > div > div {
    border-radius: 12px !important;
    border-color: var(--border-qa) !important;
    background: var(--bg-elevated) !important;
    color: var(--text-primary) !important;
    font-family: 'Inter', sans-serif !important;
}
.stSelectbox > div > div:focus-within {
    border-color: var(--primary-start) !important;
    box-shadow: 0 0 0 2px rgba(102, 126, 234, 0.2) !important;
}
.stSlider > div > div > input {
    accent-color: var(--primary-start) !important;
}

/* ═══════════════════════════════════════════════════════════
   FILE UPLOADER
   ═══════════════════════════════════════════════════════════ */
.stFileUploader {
    background: rgba(37, 40, 54, 0.5) !important;
    border: 2px dashed rgba(102, 126, 234, 0.3) !important;
    border-radius: 16px !important;
    padding: 1rem !important;
}
.stFileUploader:hover {
    border-color: var(--primary-start) !important;
}

/* ═══════════════════════════════════════════════════════════
   HEADERS, CAPTIONS, DIVIDERS, ALERTS
   ═══════════════════════════════════════════════════════════ */
h1, h2, h3 {
    color: var(--text-primary) !important;
    font-family: 'Inter', sans-serif !important;
    font-weight: 700 !important;
}
.stCaption {
    color: var(--text-secondary) !important;
    font-family: 'Inter', sans-serif !important;
}
hr {
    border: none !important;
    height: 1px !important;
    background: linear-gradient(90deg, transparent, var(--border-card), transparent) !important;
    margin: 1.5rem 0 !important;
}
.stAlert {
    border-radius: 14px !important;
    border: 1px solid var(--border-card) !important;
    background: var(--bg-elevated) !important;
    color: var(--text-primary) !important;
}

/* ═══════════════════════════════════════════════════════════
   EXPANDER
   ═══════════════════════════════════════════════════════════ */
.streamlit-expanderHeader {
    font-family: 'Inter', sans-serif !important;
    font-weight: 600 !important;
    color: var(--text-secondary) !important;
}
.streamlit-expanderContent {
    border: 1px solid var(--border-card);
    border-radius: 0 0 14px 14px;
    padding: 0.8rem !important;
    background: var(--bg-elevated);
}

/* ═══════════════════════════════════════════════════════════
   LOADING ANIMATION
   ═══════════════════════════════════════════════════════════ */
.loading-card {
    background: var(--bg-card);
    border: 1px solid var(--border-card);
    border-radius: 20px;
    padding: 2.5rem 2rem;
    text-align: center;
    box-shadow: 0 10px 40px rgba(0, 0, 0, 0.4);
    max-width: 550px;
    margin: 1rem auto;
}
.loading-icon-circle {
    width: 64px;
    height: 64px;
    border-radius: 50%;
    background: linear-gradient(135deg, var(--primary-start), var(--primary-end));
    display: flex;
    align-items: center;
    justify-content: center;
    margin: 0 auto 1.5rem auto;
    font-size: 1.8rem;
    box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4);
}
.loading-title {
    font-size: 1.4rem;
    font-weight: 700;
    color: var(--text-primary);
    margin-bottom: 0.4rem;
}
.loading-subtitle {
    font-size: 0.92rem;
    color: var(--text-secondary);
    margin-bottom: 1.5rem;
}
.loading-stages {
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    max-width: 400px;
    margin: 0 auto;
    position: relative;
}
.loading-stages::before {
    content: '';
    position: absolute;
    top: 18px;
    left: 30px;
    right: 30px;
    height: 3px;
    background: var(--border-qa);
    border-radius: 9999px;
    z-index: 0;
}
.loading-stage {
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 0.5rem;
    z-index: 1;
    flex: 1;
}
.loading-stage-dot {
    width: 36px;
    height: 36px;
    border-radius: 50%;
    background: var(--bg-elevated);
    border: 2px solid var(--border-qa);
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 0.9rem;
    transition: all 0.3s ease;
}
.loading-stage-dot-active {
    background: linear-gradient(135deg, var(--primary-start), var(--primary-end));
    border-color: var(--primary-start);
    color: #ffffff;
    box-shadow: 0 2px 8px rgba(102, 126, 234, 0.5);
}
.loading-stage-dot-done {
    background: var(--primary-start);
    border-color: var(--primary-start);
    color: #ffffff;
}
.loading-stage-label {
    font-size: 0.65rem;
    font-weight: 600;
    color: var(--text-secondary);
    text-align: center;
    max-width: 70px;
    line-height: 1.3;
}
.loading-stage-label-active {
    color: var(--primary-start);
}

/* ═══════════════════════════════════════════════════════════
   REPORT DOWNLOAD CARD
   ═══════════════════════════════════════════════════════════ */
.report-card {
    background: var(--bg-card);
    border: 1px solid var(--border-card);
    border-radius: 20px;
    padding: 2rem;
    text-align: center;
    box-shadow: 0 4px 20px rgba(0, 0, 0, 0.3);
    max-width: 500px;
    margin: 0 auto;
}
.report-icon {
    font-size: 2rem;
    margin-bottom: 0.75rem;
}
.report-title {
    font-size: 1.25rem;
    font-weight: 700;
    color: var(--text-primary);
    margin-bottom: 0.4rem;
}
.report-desc {
    font-size: 0.9rem;
    color: var(--text-secondary);
    margin-bottom: 1.5rem;
    line-height: 1.5;
}
</style>
"""


def inject_custom_css() -> None:
    if hasattr(st, "html"):
        st.html(CUSTOM_CSS)
    else:
        st.markdown(CUSTOM_CSS, unsafe_allow_html=True)
