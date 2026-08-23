"""
frontend/stitch_layout.py
Renders the exact 1:1 HTML dashboard layout from Stitch with embedded Streamlit widgets.
"""
# pyrefly: ignore [missing-import]
import streamlit as st
import config
from backend.model import check_model_available
from backend.resume_parser import parse_resume, ResumeParsingError
from backend.utils import save_uploaded_file
from backend.validator import validate_uploaded_file, validate_resume_text, ValidationError

STITCH_HEADER_HTML = """
<header class="bg-surface/70 backdrop-blur-xl border-b border-white/10 shadow-[0_30px_30px_-15px_rgba(0,0,0,0.4)] fixed top-0 w-full z-50 flex justify-between items-center px-container-padding h-20 w-full max-w-full">
<div class="flex items-center gap-4">
<div class="h-10 w-10 bg-primary/20 border border-primary/40 rounded-lg flex items-center justify-center text-primary font-bold text-xl">🤖</div>
<span class="font-headline-lg-mobile text-headline-lg-mobile font-bold text-on-surface hidden sm:block">AI Interview Assistant</span>
</div>
<div class="flex items-center gap-6">
<div class="flex items-center gap-2 bg-emerald-900/30 px-3 py-1.5 rounded-full border border-emerald-500/20">
<div class="w-2 h-2 rounded-full bg-emerald-500 animate-pulse"></div>
<span class="font-label-sm text-label-sm text-emerald-400">AI Model Online</span>
</div>
<button class="text-on-surface-variant hover:bg-white/5 transition-colors p-2 rounded-full active:scale-95 transition-transform hidden sm:flex">
<span class="material-symbols-outlined">account_circle</span>
</button>
</div>
</header>
"""

STITCH_SIDEBAR_HTML = """
<nav class="hidden md:flex flex-col py-8 px-4 gap-6 bg-surface-container-lowest/50 backdrop-blur-2xl border-r border-white/10 shadow-2xl h-screen w-64 fixed left-0 top-20 z-40">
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
"""

STITCH_HERO_HTML = """
<section class="flex flex-col items-center text-center gap-6 mb-4">
<h1 class="font-display-lg text-display-lg gradient-text">AI-Powered Interview Preparation</h1>
<p class="font-title-md text-title-md text-on-surface-variant max-w-2xl">Upload your resume and configure your session to generate a highly tailored, realistic interview experience.</p>
</section>
"""

STITCH_FOOTER_HTML = """
<footer class="bg-surface-dim py-8 mt-auto border-t border-outline-variant w-full">
<div class="flex flex-col md:flex-row justify-between items-center px-container-padding w-full max-w-7xl mx-auto md:ml-64 px-4 md:px-10 lg:px-20">
<span class="font-title-md text-title-md text-on-surface mb-4 md:mb-0">© 2024 AI Interview Assistant. All rights reserved.</span>
<div class="flex gap-6">
<a class="font-label-sm text-label-sm text-on-surface-variant hover:text-primary transition-colors" href="#">Privacy Policy</a>
<a class="font-label-sm text-label-sm text-on-surface-variant hover:text-primary transition-colors" href="#">Terms of Service</a>
<a class="font-label-sm text-label-sm text-on-surface-variant hover:text-primary transition-colors" href="#">Help Center</a>
</div>
</div>
</footer>
"""
