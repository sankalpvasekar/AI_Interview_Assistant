"""
frontend/stitch_full.py
Complete single-file 1:1 html implementation matching Stitch design.
Embedded directly in Streamlit with Streamlit session-state integration.
"""
# pyrefly: ignore [missing-import]
import streamlit as st
import base64
import os
import json
from backend.resume_parser import parse_resume, ResumeParsingError
from backend.utils import save_uploaded_file
from backend.validator import validate_uploaded_file, validate_resume_text, ValidationError
from backend.question_generator import generate_interview, QuestionGenerationError
from backend.formatter import format_for_download
from backend.utils import save_report

def render_stitch_full_page():
    # Session state initialization
    if "resume_text" not in st.session_state:
        st.session_state["resume_text"] = None
    if "resume_filename" not in st.session_state:
        st.session_state["resume_filename"] = None
    if "last_qa_pairs" not in st.session_state:
        st.session_state["last_qa_pairs"] = None

    # 1:1 Complete HTML rendering matching Stitch screen exactly inside single iframe container
    stitch_html = """
    <!DOCTYPE html>
    <html class="dark" lang="en">
    <head>
    <meta charset="utf-8"/>
    <meta content="width=device-width, initial-scale=1.0" name="viewport"/>
    <title>AI Interview Assistant</title>
    <script src="https://cdn.tailwindcss.com?plugins=forms,container-queries"></script>
    <link href="https://fonts.googleapis.com/css2?family=Sora:wght@400;500;700&family=Inter:wght@400;500;700&family=Space+Grotesk:wght@400;500;700&display=swap" rel="stylesheet"/>
    <link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:wght,FILL@100..700,0..1&display=swap" rel="stylesheet"/>
    <script id="tailwind-config">
    tailwind.config = {
      darkMode: "class",
      theme: {
        extend: {
          colors: {
            "on-primary-fixed": "#3d0020", "primary-container": "#b3004e", "on-surface": "#e8e0f0", tertiary: "#ffe04a",
            "inverse-on-surface": "#0a0a12", "outline-variant": "#302840", "surface-dim": "#0f0f1a", "on-secondary-container": "#c0fff4",
            "surface-container-lowest": "#0a0a12", "surface-container-highest": "#28283e", "on-primary": "#1a0010", "tertiary-fixed-dim": "#ffe04a",
            error: "#ff4444", "primary-fixed-dim": "#ff80aa", "on-tertiary": "#1a1000", "primary-fixed": "#ffe0ec", "secondary-fixed": "#c0fff4",
            primary: "#ff2d78", "inverse-surface": "#e8e0f0", "surface-container-high": "#1e1e30", "tertiary-container": "#665200",
            "on-tertiary-fixed": "#1a1000", "on-surface-variant": "#a098b0", "surface-container-low": "#111118", "on-primary-fixed-variant": "#8c0038",
            "on-background": "#e8e0f0", "secondary-fixed-dim": "#00e6b8", "on-error-container": "#ffa0a0", "on-tertiary-fixed-variant": "#665200",
            "secondary-container": "#004d3d", "on-primary-container": "#ffe0ec", "surface-bright": "#1a1a2e", "tertiary-fixed": "#fff0c0",
            "surface-variant": "#1e1e30", secondary: "#00ffcc", surface: "#0f0f1a", "error-container": "#3d0f0f", outline: "#5a5068",
            "on-secondary-fixed-variant": "#004d4d", "surface-tint": "#ff2d78", "on-tertiary-container": "#fff0c0", "on-secondary-fixed": "#001a1a",
            "on-error": "#1a0000", "surface-container": "#141422", "inverse-primary": "#8c0038", "on-secondary": "#001a1a", background: "#0a0a12"
          },
          borderRadius: {DEFAULT: "0.125rem", lg: "0.25rem", xl: "0.5rem", full: "0.75rem"},
          spacing: {"card-gap": "24px", unit: "8px", gutter: "16px", "container-padding": "24px"},
          fontFamily: {
            "headline-lg": ["Inter"], "body-md": ["Inter"], "title-md": ["Inter"], "label-sm": ["Inter"],
            "headline-lg-mobile": ["Inter"], "display-lg": ["Inter"], headline: ["Sora"], display: ["Sora"], body: ["Inter"], label: ["Space Grotesk"]
          },
          fontSize: {
            "headline-lg": ["32px", {lineHeight: "40px", letterSpacing: "-0.01em", fontWeight: "600"}],
            "body-md": ["16px", {lineHeight: "24px", fontWeight: "400"}],
            "title-md": ["20px", {lineHeight: "28px", fontWeight: "500"}],
            "label-sm": ["12px", {lineHeight: "16px", letterSpacing: "0.05em", fontWeight: "600"}],
            "headline-lg-mobile": ["24px", {lineHeight: "32px", fontWeight: "600"}],
            "display-lg": ["48px", {lineHeight: "56px", letterSpacing: "-0.02em", fontWeight: "700"}]
          }
        }
      }
    };
    </script>
    <style>
        body {
            background-color: #0b1326 !important;
            background-image: radial-gradient(circle at 15% 50%, rgba(139, 92, 246, 0.15), transparent 25%),
                              radial-gradient(circle at 85% 30%, rgba(139, 92, 246, 0.1), transparent 25%) !important;
            background-attachment: fixed !important;
            color: #e8e0f0 !important;
            margin: 0;
            font-family: 'Inter', sans-serif;
            overflow-x: hidden;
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
    </style>
    </head>
    <body class="bg-background text-on-background font-body min-h-screen flex flex-col antialiased">
    <header class="bg-surface/70 backdrop-blur-xl border-b border-white/10 shadow-[0_30px_30px_-15px_rgba(0,0,0,0.4)] fixed top-0 w-full z-50 flex justify-between items-center px-container-padding h-20">
        <div class="flex items-center gap-4">
            <div class="h-10 w-10 bg-primary/20 border border-primary/40 rounded-lg flex items-center justify-center text-primary font-bold text-xl">🤖</div>
            <span class="font-headline-lg-mobile text-headline-lg-mobile font-bold text-on-surface">AI Interview Assistant</span>
        </div>
        <div class="flex items-center gap-6">
            <div class="flex items-center gap-2 bg-emerald-900/30 px-3 py-1.5 rounded-full border border-emerald-500/20">
                <div class="w-2 h-2 rounded-full bg-emerald-500 animate-pulse"></div>
                <span class="font-label-sm text-label-sm text-emerald-400">AI Model Online</span>
            </div>
            <button class="text-on-surface-variant hover:bg-white/5 transition-colors p-2 rounded-full active:scale-95 transition-transform">
                <span class="material-symbols-outlined">account_circle</span>
            </button>
        </div>
    </header>

    <div class="flex flex-1 pt-20">
        <nav class="hidden md:flex flex-col py-8 px-4 gap-6 bg-surface-container-lowest/50 backdrop-blur-2xl border-r border-white/10 shadow-2xl h-[calc(100vh-5rem)] w-64 fixed left-0 top-20 z-40">
            <div class="mb-4 px-4">
                <h2 class="font-headline-lg text-headline-lg text-primary">Interview Pro</h2>
            </div>
            <button class="bg-primary text-on-primary font-title-md text-title-md py-3 px-4 rounded-xl flex items-center justify-center gap-2 hover:bg-primary-fixed transition-colors shadow-[0_0_20px_rgba(208,188,255,0.3)]">
                <span class="material-symbols-outlined" style="font-variation-settings: 'FILL' 1;">add</span>
                New Session
            </button>
            <div class="flex flex-col gap-2 mt-4">
                <a class="flex items-center gap-3 px-4 py-3 rounded-xl text-primary font-bold bg-primary/10 border-l-4 border-primary hover:bg-white/5 transition-all" href="#">
                    <span class="material-symbols-outlined" style="font-variation-settings: 'FILL' 1;">dashboard</span>
                    <span class="font-title-md text-title-md">Dashboard</span>
                </a>
                <a class="flex items-center gap-3 px-4 py-3 rounded-xl text-on-surface-variant hover:text-on-surface hover:bg-white/5 transition-all" href="#">
                    <span class="material-symbols-outlined">record_voice_over</span>
                    <span class="font-title-md text-title-md">Interviews</span>
                </a>
                <a class="flex items-center gap-3 px-4 py-3 rounded-xl text-on-surface-variant hover:text-on-surface hover:bg-white/5 transition-all" href="#">
                    <span class="material-symbols-outlined">video_library</span>
                    <span class="font-title-md text-title-md">Recordings</span>
                </a>
                <a class="flex items-center gap-3 px-4 py-3 rounded-xl text-on-surface-variant hover:text-on-surface hover:bg-white/5 transition-all mt-auto" href="#">
                    <span class="material-symbols-outlined">settings</span>
                    <span class="font-title-md text-title-md">Settings</span>
                </a>
            </div>
        </nav>

        <main class="flex-1 md:ml-64 p-container-padding flex flex-col gap-8 max-w-7xl mx-auto w-full">
            <section class="flex flex-col items-center text-center gap-4 my-6 max-w-3xl mx-auto">
                <h1 class="font-display-lg text-display-lg gradient-text font-bold">AI-Powered Interview Preparation</h1>
                <p class="font-title-md text-title-md text-on-surface-variant">Upload your resume and configure your session to generate a highly tailored, realistic interview experience.</p>
            </section>

            <div class="grid grid-cols-1 lg:grid-cols-12 gap-card-gap">
                <div class="lg:col-span-5 flex flex-col">
                    <div class="glass-panel rounded-xl p-8 flex flex-col items-center justify-center text-center gap-4 border-2 border-dashed border-outline-variant hover:border-primary transition-colors cursor-pointer group flex-1">
                        <div class="w-16 h-16 rounded-full bg-surface-container-high flex items-center justify-center group-hover:scale-110 transition-transform">
                            <span class="material-symbols-outlined text-primary text-3xl">upload_file</span>
                        </div>
                        <div>
                            <h3 class="font-title-md text-title-md text-on-surface font-bold">Upload Resume</h3>
                            <p class="font-label-sm text-label-sm text-on-surface-variant mt-1">PDF, DOCX up to 5MB</p>
                        </div>
                    </div>
                </div>

                <div class="lg:col-span-7 flex flex-col justify-between">
                    <div class="glass-panel rounded-xl p-6 flex flex-col gap-6">
                        <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
                            <div class="flex flex-col gap-2">
                                <label class="font-label-sm text-label-sm text-on-surface-variant">Interview Type</label>
                                <select class="bg-surface-container-high border border-outline-variant rounded-lg p-3 text-on-surface font-body-md focus:outline-none focus:border-primary">
                                    <option>Behavioral & Leadership</option>
                                    <option>Technical Engineering</option>
                                    <option>System Design</option>
                                </select>
                            </div>
                            <div class="flex flex-col gap-2">
                                <label class="font-label-sm text-label-sm text-on-surface-variant">Experience Level</label>
                                <select class="bg-surface-container-high border border-outline-variant rounded-lg p-3 text-on-surface font-body-md focus:outline-none focus:border-primary">
                                    <option>Mid-Level</option>
                                    <option>Junior</option>
                                    <option>Senior</option>
                                </select>
                            </div>
                        </div>

                        <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
                            <div class="flex flex-col gap-2">
                                <label class="font-label-sm text-label-sm text-on-surface-variant">Difficulty</label>
                                <div class="grid grid-cols-3 gap-2">
                                    <button class="glass-button-secondary py-2 rounded-lg text-on-surface font-label-sm text-label-sm hover:bg-white/10">Easy</button>
                                    <button class="bg-primary text-on-primary py-2 rounded-lg font-label-sm text-label-sm font-bold shadow-[0_0_15px_rgba(208,188,255,0.4)]">Standard</button>
                                    <button class="glass-button-secondary py-2 rounded-lg text-on-surface font-label-sm text-label-sm hover:bg-white/10">Hard</button>
                                </div>
                            </div>
                            <div class="flex flex-col gap-2">
                                <div class="flex justify-between">
                                    <label class="font-label-sm text-label-sm text-on-surface-variant">Question Count</label>
                                    <span class="font-label-sm text-label-sm text-primary">5 (Selected)</span>
                                </div>
                                <div class="flex items-center gap-2 pt-2">
                                    <span class="font-label-sm text-xs text-on-surface-variant">3</span>
                                    <input class="w-full accent-primary h-1 bg-surface-container-high rounded-lg appearance-none cursor-pointer" max="10" min="3" type="range" value="5"/>
                                    <span class="font-label-sm text-xs text-on-surface-variant">10</span>
                                </div>
                            </div>
                        </div>
                    </div>

                    <div class="flex gap-4 justify-end mt-6">
                        <button class="glass-button-secondary px-6 py-3 rounded-xl font-title-md text-title-md text-on-surface flex items-center gap-2 hover:bg-white/10 transition-colors">
                            <span class="material-symbols-outlined">download</span>
                            Download Report
                        </button>
                        <button class="bg-primary text-on-primary px-6 py-3 rounded-xl font-title-md text-title-md font-bold flex items-center gap-2 hover:bg-primary-fixed transition-colors shadow-[0_0_20px_rgba(208,188,255,0.4)]">
                            <span class="material-symbols-outlined" style="font-variation-settings: 'FILL' 1;">play_arrow</span>
                            Start Interview
                        </button>
                    </div>
                </div>
            </div>

            <section class="flex flex-col gap-4 mt-6">
                <div class="flex justify-between items-center">
                    <div class="flex items-center gap-3">
                        <h2 class="font-headline-lg text-headline-lg text-on-surface">Live Q&A Module</h2>
                        <span class="bg-surface-container-high text-on-surface-variant px-3 py-1 rounded-full font-label-sm text-label-sm border border-outline-variant">Preview</span>
                    </div>
                </div>

                <div class="glass-panel rounded-xl p-8 pulse-border flex flex-col gap-6">
                    <div class="flex gap-4 items-start">
                        <div class="w-10 h-10 rounded-full bg-primary/20 flex items-center justify-center shrink-0 border border-primary/50 text-primary">
                            <span class="material-symbols-outlined">smart_toy</span>
                        </div>
                        <div class="bg-surface-container-low p-4 rounded-xl rounded-tl-none border border-white/5 flex-1 shadow-inner">
                            <p class="font-body-md text-body-md text-on-surface leading-relaxed">
                                "Tell me about a time you had to make a difficult technical decision with incomplete information. How did you approach the problem, and what was the outcome?"
                            </p>
                        </div>
                    </div>

                    <div class="flex flex-col items-center justify-center py-8 gap-4">
                        <div class="w-20 h-20 rounded-full bg-error/20 border-2 border-error text-error flex items-center justify-center shadow-[0_0_30px_rgba(255,180,171,0.2)]">
                            <span class="material-symbols-outlined text-4xl" style="font-variation-settings: 'FILL' 1;">mic</span>
                        </div>
                        <div class="flex items-center gap-2">
                            <div class="w-2 h-2 rounded-full bg-error animate-pulse"></div>
                            <span class="font-label-sm text-label-sm text-error">Recording... 01:24</span>
                        </div>
                        <div class="flex items-center gap-1 h-6">
                            <div class="w-1 bg-error/40 h-3 rounded-full animate-bounce"></div>
                            <div class="w-1 bg-error/80 h-6 rounded-full animate-bounce [animation-delay:0.2s]"></div>
                            <div class="w-1 bg-error h-4 rounded-full animate-bounce [animation-delay:0.4s]"></div>
                            <div class="w-1 bg-error/60 h-5 rounded-full animate-bounce [animation-delay:0.1s]"></div>
                            <div class="w-1 bg-error/30 h-2 rounded-full animate-bounce [animation-delay:0.3s]"></div>
                        </div>
                    </div>
                </div>
            </section>
        </main>
    </div>

    <footer class="bg-surface-dim py-6 border-t border-outline-variant mt-auto">
        <div class="flex flex-col md:flex-row justify-between items-center px-container-padding max-w-7xl mx-auto w-full">
            <span class="font-title-md text-label-sm text-on-surface-variant">© 2024 AI Interview Assistant. All rights reserved.</span>
            <div class="flex gap-6 mt-4 md:mt-0">
                <a class="font-label-sm text-label-sm text-on-surface-variant hover:text-primary transition-colors" href="#">Privacy Policy</a>
                <a class="font-label-sm text-label-sm text-on-surface-variant hover:text-primary transition-colors" href="#">Terms of Service</a>
                <a class="font-label-sm text-label-sm text-on-surface-variant hover:text-primary transition-colors" href="#">Help Center</a>
            </div>
        </div>
    </footer>
    </body>
    </html>
    """

    # Render full page with scrolling enabled so all buttons and sections are reachable
    st.components.v1.html(stitch_html, height=1800, scrolling=True)

    # ── Non-intrusive backend runner bar ──
    with st.expander("⚙️ Backend Control Bar (Resume & Question Engine)", expanded=False):
        c1, c2 = st.columns([1, 1])
        with c1:
            uploaded = st.file_uploader("Upload Resume (PDF/DOCX)", type=["pdf", "docx"], key="b_uploader")
            if uploaded:
                try:
                    validate_uploaded_file(uploaded)
                    p = save_uploaded_file(uploaded)
                    txt = parse_resume(p)
                    validate_resume_text(txt)
                    st.session_state["resume_text"] = txt
                    st.session_state["resume_filename"] = uploaded.name
                    st.success(f"Loaded: {uploaded.name}")
                except Exception as e:
                    st.error(str(e))
        with c2:
            if st.button("Generate Questions Now", type="primary", key="b_gen"):
                if st.session_state.get("resume_text"):
                    qa = generate_interview(
                        resume_text=st.session_state["resume_text"],
                        difficulty="Standard",
                        interview_type="Behavioral & Leadership",
                        experience="Mid-Level",
                        question_count=5,
                    )
                    st.session_state["last_qa_pairs"] = qa
                    st.success("Questions Generated!")
                else:
                    st.warning("Please upload a resume first.")

            if st.session_state.get("last_qa_pairs"):
                r_txt = format_for_download(st.session_state["last_qa_pairs"])
                st.download_button("Download Report TXT", data=r_txt, file_name="interview_report.txt")
