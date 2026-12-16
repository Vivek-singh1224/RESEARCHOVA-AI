# import streamlit as st
# import time
# from agents import build_reader_agent, build_search_agent, writer_chain, critic_chain

# # ── Page config ──────────────────────────────────────────────────────────────
# st.set_page_config(
#     page_title="RESEARCHOVA AI · AI Research Agent",
#     page_icon="🔬",
#     layout="wide",
#     initial_sidebar_state="collapsed",
# )

# # ── Custom CSS ────────────────────────────────────────────────────────────────
# st.markdown("""
# <style>
# @import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Mono:wght@300;400;500&family=DM+Sans:ital,wght@0,300;0,400;0,500;1,300&display=swap');

# /* ── Reset & base ── */
# html, body, [class*="css"] {
#     font-family: 'DM Sans', sans-serif;
#     color: #e8e4dc;
# }

# .stApp {
#     background: #0a0a0f;
#     background-image:
#         radial-gradient(ellipse 80% 50% at 20% -10%, rgba(255,140,50,0.12) 0%, transparent 60%),
#         radial-gradient(ellipse 60% 40% at 80% 110%, rgba(255,80,30,0.08) 0%, transparent 55%);
# }

# /* ── Hide default streamlit chrome ── */
# #MainMenu, footer, header { visibility: hidden; }
# .block-container { padding: 2rem 3rem 4rem; max-width: 1200px; }

# /* ── Hero header ── */
# .hero {
#     text-align: center;
#     padding: 3.5rem 0 2.5rem;
#     position: relative;
# }
# .hero-eyebrow {
#     font-family: 'DM Mono', monospace;
#     font-size: 0.7rem;
#     font-weight: 500;
#     letter-spacing: 0.25em;
#     text-transform: uppercase;
#     color: #ff8c32;
#     margin-bottom: 1rem;
#     opacity: 0.9;
# }
# .hero h1 {
#     font-family: 'Syne', sans-serif;
#     font-size: clamp(2.8rem, 6vw, 5rem);
#     font-weight: 800;
#     line-height: 1.0;
#     letter-spacing: -0.03em;
#     color: #f0ebe0;
#     margin: 0 0 1rem;
# }
# .hero h1 span {
#     color: #ff8c32;
# }
# .hero-sub {
#     font-size: 1.05rem;
#     font-weight: 300;
#     color: #a09890;
#     max-width: 520px;
#     margin: 0 auto;
#     line-height: 1.65;
# }

# /* ── Divider ── */
# .divider {
#     height: 1px;
#     background: linear-gradient(90deg, transparent, rgba(255,140,50,0.3), transparent);
#     margin: 2rem 0;
# }

# /* ── Input card ── */
# .input-card {
#     background: rgba(255,255,255,0.03);
#     border: 1px solid rgba(255,140,50,0.15);
#     border-radius: 16px;
#     padding: 2rem 2.5rem;
#     margin-bottom: 2rem;
#     backdrop-filter: blur(8px);
# }

# /* ── Streamlit input overrides ── */
# .stTextInput > div > div > input {
#     background: rgba(255,255,255,0.05) !important;
#     border: 1px solid rgba(255,140,50,0.25) !important;
#     border-radius: 10px !important;
#     color: #f0ebe0 !important;
#     font-family: 'DM Sans', sans-serif !important;
#     font-size: 1rem !important;
#     padding: 0.75rem 1rem !important;
#     transition: border-color 0.2s, box-shadow 0.2s !important;
# }
# .stTextInput > div > div > input:focus {
#     border-color: #ff8c32 !important;
#     box-shadow: 0 0 0 3px rgba(255,140,50,0.12) !important;
# }
# .stTextInput > label {
#     font-family: 'DM Mono', monospace !important;
#     font-size: 0.72rem !important;
#     letter-spacing: 0.15em !important;
#     text-transform: uppercase !important;
#     color: #ff8c32 !important;
#     font-weight: 500 !important;
# }

# /* ── Button ── */
# .stButton > button {
#     background: linear-gradient(135deg, #ff8c32 0%, #ff5a1a 100%) !important;
#     color: #0a0a0f !important;
#     font-family: 'Syne', sans-serif !important;
#     font-weight: 700 !important;
#     font-size: 0.95rem !important;
#     letter-spacing: 0.04em !important;
#     border: none !important;
#     border-radius: 10px !important;
#     padding: 0.7rem 2.2rem !important;
#     cursor: pointer !important;
#     transition: transform 0.15s, box-shadow 0.15s, opacity 0.15s !important;
#     box-shadow: 0 4px 20px rgba(255,140,50,0.3) !important;
#     width: 100%;
# }
# .stButton > button:hover {
#     transform: translateY(-2px) !important;
#     box-shadow: 0 8px 28px rgba(255,140,50,0.4) !important;
#     opacity: 0.95 !important;
# }
# .stButton > button:active {
#     transform: translateY(0) !important;
# }

# /* ── Pipeline step cards ── */
# .step-card {
#     background: rgba(255,255,255,0.03);
#     border: 1px solid rgba(255,255,255,0.07);
#     border-radius: 14px;
#     padding: 1.5rem 1.8rem;
#     margin-bottom: 1.2rem;
#     position: relative;
#     overflow: hidden;
#     transition: border-color 0.3s;
# }
# .step-card.active {
#     border-color: rgba(255,140,50,0.4);
#     background: rgba(255,140,50,0.04);
# }
# .step-card.done {
#     border-color: rgba(80,200,120,0.3);
#     background: rgba(80,200,120,0.03);
# }
# .step-card::before {
#     content: '';
#     position: absolute;
#     left: 0; top: 0; bottom: 0;
#     width: 3px;
#     border-radius: 14px 0 0 14px;
#     background: rgba(255,255,255,0.05);
#     transition: background 0.3s;
# }
# .step-card.active::before { background: #ff8c32; }
# .step-card.done::before   { background: #50c878; }

# .step-header {
#     display: flex;
#     align-items: center;
#     gap: 0.8rem;
#     margin-bottom: 0.3rem;
# }
# .step-num {
#     font-family: 'DM Mono', monospace;
#     font-size: 0.68rem;
#     font-weight: 500;
#     letter-spacing: 0.15em;
#     color: #ff8c32;
#     opacity: 0.7;
# }
# .step-title {
#     font-family: 'Syne', sans-serif;
#     font-size: 0.95rem;
#     font-weight: 700;
#     color: #f0ebe0;
# }
# .step-status {
#     margin-left: auto;
#     font-family: 'DM Mono', monospace;
#     font-size: 0.68rem;
#     letter-spacing: 0.1em;
# }
# .status-waiting  { color: #555; }
# .status-running  { color: #ff8c32; }
# .status-done     { color: #50c878; }

# /* ── Result panels ── */
# .result-panel {
#     background: rgba(255,255,255,0.025);
#     border: 1px solid rgba(255,255,255,0.07);
#     border-radius: 14px;
#     padding: 1.8rem 2rem;
#     margin-top: 1rem;
#     margin-bottom: 1.5rem;
# }
# .result-panel-title {
#     font-family: 'DM Mono', monospace;
#     font-size: 0.7rem;
#     font-weight: 500;
#     letter-spacing: 0.2em;
#     text-transform: uppercase;
#     color: #ff8c32;
#     margin-bottom: 1rem;
#     padding-bottom: 0.7rem;
#     border-bottom: 1px solid rgba(255,140,50,0.15);
# }
# .result-content {
#     font-size: 0.92rem;
#     line-height: 1.8;
#     color: #cdc8bf;
#     white-space: pre-wrap;
#     font-family: 'DM Sans', sans-serif;
# }

# /* ── Report & feedback panels ── */
# .report-panel {
#     background: rgba(255,255,255,0.025);
#     border: 1px solid rgba(255,140,50,0.2);
#     border-radius: 16px;
#     padding: 2rem 2.5rem;
#     margin-top: 1rem;
# }
# .feedback-panel {
#     background: rgba(255,255,255,0.025);
#     border: 1px solid rgba(80,200,120,0.2);
#     border-radius: 16px;
#     padding: 2rem 2.5rem;
#     margin-top: 1rem;
# }
# .panel-label {
#     font-family: 'DM Mono', monospace;
#     font-size: 0.7rem;
#     letter-spacing: 0.2em;
#     text-transform: uppercase;
#     margin-bottom: 1.2rem;
#     padding-bottom: 0.7rem;
# }
# .panel-label.orange {
#     color: #ff8c32;
#     border-bottom: 1px solid rgba(255,140,50,0.15);
# }
# .panel-label.green {
#     color: #50c878;
#     border-bottom: 1px solid rgba(80,200,120,0.15);
# }

# /* ── Progress text ── */
# .stSpinner > div { color: #ff8c32 !important; }

# /* ── Expander ── */
# details summary {
#     font-family: 'DM Mono', monospace !important;
#     font-size: 0.75rem !important;
#     color: #a09890 !important;
#     letter-spacing: 0.1em !important;
#     cursor: pointer;
# }

# /* ── Section heading ── */
# .section-heading {
#     font-family: 'Syne', sans-serif;
#     font-size: 1.3rem;
#     font-weight: 700;
#     color: #f0ebe0;
#     margin: 2rem 0 1rem;
# }

# /* ── Toast-style notice ── */
# .notice {
#     font-family: 'DM Mono', monospace;
#     font-size: 0.72rem;
#     color: #605850;
#     text-align: center;
#     margin-top: 3rem;
#     letter-spacing: 0.08em;
# }
# </style>
# """, unsafe_allow_html=True)


# # ── Helper: render a step card ────────────────────────────────────────────────
# def step_card(num: str, title: str, state: str, desc: str = ""):
#     status_map = {
#         "waiting": ("WAITING", "status-waiting"),
#         "running": ("● RUNNING", "status-running"),
#         "done":    ("✓ DONE",   "status-done"),
#     }
#     label, cls = status_map.get(state, ("", ""))
#     card_cls = {"running": "active", "done": "done"}.get(state, "")
#     st.markdown(f"""
#     <div class="step-card {card_cls}">
#         <div class="step-header">
#             <span class="step-num">{num}</span>
#             <span class="step-title">{title}</span>
#             <span class="step-status {cls}">{label}</span>
#         </div>
#         {"<div style='font-size:0.82rem;color:#706860;margin-top:0.3rem;'>"+desc+"</div>" if desc else ""}
#     </div>
#     """, unsafe_allow_html=True)


# # ── Session state init ────────────────────────────────────────────────────────
# for key in ("results", "running", "done"):
#     if key not in st.session_state:
#         st.session_state[key] = {} if key == "results" else False


# # ── Hero ──────────────────────────────────────────────────────────────────────
# st.markdown("""
# <div class="hero">
#     <div class="hero-eyebrow">Multi-Agent AI System</div>
#     <h1>Research<span>Mind</span></h1>
#     <p class="hero-sub">
#         Four specialized AI agents collaborate — searching, scraping, writing,
#         and critiquing — to deliver a polished research report on any topic.
#     </p>
# </div>
# <div class="divider"></div>
# """, unsafe_allow_html=True)


# # ── Layout: input left, pipeline right ───────────────────────────────────────
# col_input, col_spacer, col_pipeline = st.columns([5, 0.5, 4])

# with col_input:
#     st.markdown('<div class="input-card">', unsafe_allow_html=True)
#     topic = st.text_input(
#         "Research Topic",
#         placeholder="e.g. Quantum computing breakthroughs in 2025",
#         key="topic_input",
#         label_visibility="visible",
#     )
#     run_btn = st.button("⚡  Run Research Pipeline", use_container_width=True)
#     st.markdown('</div>', unsafe_allow_html=True)

#     # Example chips
#     st.markdown("""
#     <div style="display:flex;gap:0.5rem;flex-wrap:wrap;margin-bottom:1.5rem;">
#         <span style="font-family:'DM Mono',monospace;font-size:0.68rem;color:#605850;letter-spacing:0.1em;">TRY →</span>
#     """, unsafe_allow_html=True)
#     examples = ["LLM agents 2025", "CRISPR gene editing", "Fusion energy progress"]
#     for ex in examples:
#         st.markdown(f"""
#         <span style="
#             background:rgba(255,255,255,0.04);
#             border:1px solid rgba(255,255,255,0.08);
#             border-radius:6px;
#             padding:0.25rem 0.7rem;
#             font-size:0.75rem;
#             color:#a09890;
#             font-family:'DM Sans',sans-serif;
#             cursor:default;
#         ">{ex}</span>
#         """, unsafe_allow_html=True)
#     st.markdown("</div>", unsafe_allow_html=True)

# with col_pipeline:
#     st.markdown('<div class="section-heading">Pipeline</div>', unsafe_allow_html=True)

#     r = st.session_state.results
#     done = st.session_state.done

#     def s(step):
#         if not r:
#             return "waiting"
#         steps = ["search", "reader", "writer", "critic"]
#         idx = steps.index(step)
#         completed = list(r.keys())
#         # figure out which steps are done
#         if step in r:
#             return "done"
#         # which step is running now (first not in r)
#         if st.session_state.running:
#             for i, k in enumerate(steps):
#                 if k not in r:
#                     return "running" if k == step else "waiting"
#         return "waiting"

#     step_card("01", "Search Agent",  s("search"), "Gathers recent web information")
#     step_card("02", "Reader Agent",  s("reader"), "Scrapes & extracts deep content")
#     step_card("03", "Writer Chain",  s("writer"), "Drafts the full research report")
#     step_card("04", "Critic Chain",  s("critic"), "Reviews & scores the report")


# # ── Run pipeline ──────────────────────────────────────────────────────────────
# if run_btn:
#     if not topic.strip():
#         st.warning("Please enter a research topic first.")
#     else:
#         st.session_state.results = {}
#         st.session_state.running = True
#         st.session_state.done = False
#         st.rerun()

# if st.session_state.running and not st.session_state.done:
#     results = {}
#     topic_val = st.session_state.topic_input

#     # ── Step 1: Search ──
#     with st.spinner("🔍  Search Agent is working…"):
#         search_agent = build_search_agent()
#         sr = search_agent.invoke({
#             "messages": [("user", f"Find recent, reliable and detailed information about: {topic_val}")]
#         })
#         results["search"] = sr["messages"][-1].content
#         st.session_state.results = dict(results)
#     st.rerun() if False else None   # keep inline for now

#     # ── Step 2: Reader ──
#     with st.spinner("📄  Reader Agent is scraping top resources…"):
#         reader_agent = build_reader_agent()
#         rr = reader_agent.invoke({
#             "messages": [("user",
#                 f"Based on the following search results about '{topic_val}', "
#                 f"pick the most relevant URL and scrape it for deeper content.\n\n"
#                 f"Search Results:\n{results['search'][:800]}"
#             )]
#         })
#         results["reader"] = rr["messages"][-1].content
#         st.session_state.results = dict(results)

#     # ── Step 3: Writer ──
#     with st.spinner("✍️  Writer is drafting the report…"):
#         research_combined = (
#             f"SEARCH RESULTS:\n{results['search']}\n\n"
#             f"DETAILED SCRAPED CONTENT:\n{results['reader']}"
#         )
#         results["writer"] = writer_chain.invoke({
#             "topic": topic_val,
#             "research": research_combined
#         })
#         st.session_state.results = dict(results)

#     # ── Step 4: Critic ──
#     with st.spinner("🧐  Critic is reviewing the report…"):
#         results["critic"] = critic_chain.invoke({
#             "report": results["writer"]
#         })
#         st.session_state.results = dict(results)

#     st.session_state.running = False
#     st.session_state.done = True
#     st.rerun()


# # ── Results display ───────────────────────────────────────────────────────────
# r = st.session_state.results

# if r:
#     st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
#     st.markdown('<div class="section-heading">Results</div>', unsafe_allow_html=True)

#     # Raw outputs in expanders
#     if "search" in r:
#         with st.expander("🔍 Search Results (raw)", expanded=False):
#             st.markdown(f'<div class="result-panel"><div class="result-panel-title">Search Agent Output</div>'
#                         f'<div class="result-content">{r["search"]}</div></div>', unsafe_allow_html=True)

#     if "reader" in r:
#         with st.expander("📄 Scraped Content (raw)", expanded=False):
#             st.markdown(f'<div class="result-panel"><div class="result-panel-title">Reader Agent Output</div>'
#                         f'<div class="result-content">{r["reader"]}</div></div>', unsafe_allow_html=True)

#     # Final report
#     if "writer" in r:
#         st.markdown("""
#         <div class="report-panel">
#             <div class="panel-label orange">📝 Final Research Report</div>
#         """, unsafe_allow_html=True)
#         st.markdown(r["writer"])   # render markdown natively
#         st.markdown("</div>", unsafe_allow_html=True)

#         # Download
#         st.download_button(
#             label="⬇  Download Report (.md)",
#             data=r["writer"],
#             file_name=f"research_report_{int(time.time())}.md",
#             mime="text/markdown",
#         )

#     # Critic feedback
#     if "critic" in r:
#         st.markdown("""
#         <div class="feedback-panel">
#             <div class="panel-label green">🧐 Critic Feedback</div>
#         """, unsafe_allow_html=True)
#         st.markdown(r["critic"])
#         st.markdown("</div>", unsafe_allow_html=True)


# # Footer
# st.markdown("""
# <div class="notice">
#     RESEARCHOVA AI · An Intelligent Multi-Agent AI Research System Powered by LangChain · Built with Streamlit
# </div>
# <br>
# """, unsafe_allow_html=True)

import streamlit as st
import html
import re

from agents import (
    build_reader_agent,
    build_search_agent,
    writer_chain,
    critic_chain,
)


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="RESEARCHOVA AI | Research Smarter. Discover Deeper.",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="collapsed",
)


# ============================================================
# CUSTOM CSS
# ============================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Syne:wght@600;700;800&display=swap');

:root {
    color-scheme: dark;
}

.stApp {
    background:
        radial-gradient(
            ellipse at 15% 0%,
            #251810 0%,
            #10141e 45%,
            #090d15 100%
        );
    color: #f1f5f9;
}

html, body {
    font-family: 'DM Sans', sans-serif;
}

#MainMenu, footer, header {
    visibility: hidden;
}

.block-container {
    max-width: 1250px;
    padding: 2rem 2rem 4rem;
}

/* General text readability */

[data-testid="stMarkdownContainer"] {
    color: #e2e8f0;
}

[data-testid="stMarkdownContainer"] p,
[data-testid="stMarkdownContainer"] li {
    color: #e2e8f0;
    line-height: 1.8;
}

[data-testid="stMarkdownContainer"] h1,
[data-testid="stMarkdownContainer"] h2,
[data-testid="stMarkdownContainer"] h3 {
    color: #ffffff;
}

[data-testid="stMarkdownContainer"] strong {
    color: #ffffff;
}

[data-testid="stMarkdownContainer"] a {
    color: #ffb16c;
}

[data-testid="stMarkdownContainer"] code {
    color: #ffd2a7;
    background: #242936;
}

/* Hero */

.hero {
    text-align: center;
    padding: 2rem 0 1.5rem;
}

.eyebrow {
    color: #ffae70;
    letter-spacing: 0.2em;
    font-size: 0.75rem;
    font-weight: 700;
    text-transform: uppercase;
}

.hero h1 {
    font-family: 'Syne', sans-serif;
    font-size: clamp(2.7rem, 6vw, 5rem);
    font-weight: 800;
    color: #ffffff;
    letter-spacing: -0.04em;
    margin: 0.7rem 0;
}

.hero h1 span {
    color: #ff923b;
}

.tagline {
    font-size: clamp(1.2rem, 2.5vw, 1.7rem);
    font-weight: 700;
    color: #f7d6b8;
    margin: 0.6rem 0;
}

.subtitle {
    color: #b6c2d1;
    font-size: 1rem;
    margin: 0.6rem auto;
    max-width: 800px;
    line-height: 1.7;
}

/* Divider */

.divider {
    height: 1px;
    background: linear-gradient(
        90deg,
        transparent,
        #a9572b,
        transparent
    );
    margin: 1.8rem 0 2rem;
}

/* Section titles */

.section-title {
    font-family: 'Syne', sans-serif;
    font-size: 1.4rem;
    color: #ffffff;
    font-weight: 700;
    margin-bottom: 1.2rem;
}

/* Research input */

[data-testid="stTextInput"] label p {
    color: #ffb16c !important;
    font-weight: 700 !important;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    font-size: 0.85rem !important;
}

[data-testid="stTextInput"] input {
    background: #171d29 !important;
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
    border: 1px solid #596578 !important;
    border-radius: 10px !important;
    font-size: 1rem !important;
    min-height: 3.2rem;
}

[data-testid="stTextInput"] input::placeholder {
    color: #aeb8c8 !important;
    -webkit-text-fill-color: #aeb8c8 !important;
    opacity: 1;
}

[data-testid="stTextInput"] input:focus {
    border-color: #ff923b !important;
    box-shadow: 0 0 0 2px #ff923b44 !important;
}

/* Research button */

[data-testid="stFormSubmitButton"] button {
    background: linear-gradient(
        110deg,
        #ffa447,
        #ff6b35
    ) !important;
    color: #101010 !important;
    border: none !important;
    border-radius: 10px !important;
    font-weight: 800 !important;
    min-height: 3.2rem;
    width: 100%;
}

[data-testid="stFormSubmitButton"] button p {
    color: #101010 !important;
    font-weight: 800 !important;
}

[data-testid="stFormSubmitButton"] button:hover {
    filter: brightness(1.1);
}

/* Download button */

[data-testid="stDownloadButton"] button {
    background: #242b38 !important;
    border: 1px solid #ff923b !important;
    border-radius: 10px !important;
    color: #ffbf8a !important;
    font-weight: 700 !important;
}

[data-testid="stDownloadButton"] button p {
    color: #ffbf8a !important;
}

/* Pipeline cards */

.step {
    background: #141b26;
    border: 1px solid #354154;
    border-left: 4px solid #596579;
    border-radius: 12px;
    padding: 1.1rem 1.2rem;
    margin-bottom: 0.8rem;
}

.step.done {
    border-left-color: #4ade80;
    background: #14231d;
}

.step.running {
    border-left-color: #ff923b;
    background: #261d19;
}

.step-top {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 0.6rem;
}

.step-title {
    font-weight: 700;
    color: #ffffff;
    font-size: 0.95rem;
}

.step-number {
    color: #ffac71;
    margin-right: 0.7rem;
    font-size: 0.8rem;
}

.step-status {
    font-size: 0.7rem;
    letter-spacing: 0.05em;
    color: #b4c0d0;
    font-weight: 700;
    white-space: nowrap;
}

.step.done .step-status {
    color: #76e6a0;
}

.step.running .step-status {
    color: #ffb16c;
}

.step-desc {
    color: #b6c2d1;
    font-size: 0.85rem;
    margin-top: 0.4rem;
}

/* Helper text */

.helper {
    font-size: 0.85rem;
    color: #b6c2d1;
    margin: 1rem 0;
}

/* Result headings */

.report-heading {
    background: #24202a;
    border: 1px solid #81502d;
    border-radius: 12px;
    padding: 1rem 1.3rem;
    color: #ffb16c;
    font-weight: 800;
    font-size: 1rem;
    margin: 1.2rem 0;
}

.feedback-heading {
    background: #17271f;
    border: 1px solid #316b4d;
    border-radius: 12px;
    padding: 1rem 1.3rem;
    color: #8ce9af;
    font-weight: 800;
    font-size: 1rem;
    margin: 1.2rem 0;
}

/* Research report readability */

[data-testid="stVerticalBlockBorderWrapper"] {
    border-color: #354154;
}

[data-testid="stVerticalBlockBorderWrapper"]
[data-testid="stMarkdownContainer"] p {
    color: #e7edf5 !important;
    font-size: 1rem;
    line-height: 1.9;
}

[data-testid="stVerticalBlockBorderWrapper"]
[data-testid="stMarkdownContainer"] h1,
[data-testid="stVerticalBlockBorderWrapper"]
[data-testid="stMarkdownContainer"] h2,
[data-testid="stVerticalBlockBorderWrapper"]
[data-testid="stMarkdownContainer"] h3 {
    color: #ffffff !important;
}

/* Expanders */

[data-testid="stExpander"] {
    background: #151b27 !important;
    border: 1px solid #394456 !important;
    border-radius: 12px !important;
    margin: 0.6rem 0 !important;
}

[data-testid="stExpander"] summary p {
    color: #f5f7fb !important;
    font-weight: 600 !important;
}

/* Footer */

.footer-note {
    text-align: center;
    color: #9caec3;
    font-size: 0.8rem;
    margin-top: 3rem;
    padding: 1.2rem;
}
/* =====================================================
   SEARCH AND READER AGENT OUTPUT VISIBILITY FIX
   ===================================================== */

/* Expander background */

[data-testid="stExpander"] {
    background-color: #151b27 !important;
    border: 1px solid #596578 !important;
    border-radius: 12px !important;
}

/* Expander header */

[data-testid="stExpander"] summary {
    background-color: #202938 !important;
    border-radius: 10px !important;
}

/* Expander title */

[data-testid="stExpander"] summary p {
    color: #ffffff !important;
    font-weight: 700 !important;
    font-size: 15px !important;
}

/* Expander content */

[data-testid="stExpander"] [data-testid="stMarkdownContainer"] {
    color: #f1f5f9 !important;
}

/* Paragraph text */

[data-testid="stExpander"] [data-testid="stMarkdownContainer"] p {
    color: #f1f5f9 !important;
    font-size: 15px !important;
    line-height: 1.9 !important;
}

/* Lists */

[data-testid="stExpander"] li {
    color: #f1f5f9 !important;
}

/* Links */

[data-testid="stExpander"] a {
    color: #ffb16c !important;
}

/* Bold text */

[data-testid="stExpander"] strong {
    color: #ffffff !important;
}

/* Code and preformatted text */

[data-testid="stExpander"] pre,
[data-testid="stExpander"] code {
    color: #f1f5f9 !important;
    background-color: #1c2635 !important;
}

/* Streamlit text elements */

[data-testid="stExpander"] [data-testid="stText"] {
    color: #f1f5f9 !important;
    font-size: 15px !important;
    line-height: 1.8 !important;
    white-space: pre-wrap !important;
    overflow-wrap: anywhere !important;
}
/* Responsive layout */

@media (max-width: 650px) {
    .block-container {
        padding: 1rem 0.9rem 3rem;
    }

    .hero {
        padding: 1rem 0;
    }

    .step-top {
        flex-wrap: wrap;
    }
}
</style>
""", unsafe_allow_html=True)


# ============================================================
# PIPELINE DEFINITIONS
# ============================================================

STEPS = [
    ("search", "Search Agent", "Gathers recent web information"),
    ("reader", "Reader Agent", "Extracts detailed source content"),
    ("writer", "Writer Chain", "Drafts the research report"),
    ("critic", "Critic Chain", "Reviews and evaluates the report"),
]


# ============================================================
# SESSION STATE INITIALIZATION
# ============================================================

defaults = {
    "results": {},
    "running": False,
    "done": False,
    "topic_saved": "",
    "error": "",
}

for key, default in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = default


# ============================================================
# HELPER FUNCTIONS
# ============================================================

def as_text(value):
    """Convert LangChain outputs into readable text."""

    if isinstance(value, str):
        return value

    if hasattr(value, "content"):
        return as_text(value.content)

    if isinstance(value, list):
        return "\n".join(as_text(item) for item in value)

    return str(value)


def get_step_state(key):
    """Return the current state of a pipeline step."""

    results = st.session_state.results

    if key in results:
        return "done"

    if st.session_state.running:
        for step_key, _, _ in STEPS:
            if step_key not in results:
                if step_key == key:
                    return "running"
                break

    return "waiting"


def step_card(index, key, title, description):
    """Display a pipeline card without HTML rendering errors."""

    state = get_step_state(key)

    labels = {
        "done": "✓ DONE",
        "running": "● RUNNING",
        "waiting": "WAITING",
    }

    label = labels[state]

    # Build HTML without leading indentation.
    # This prevents Markdown from displaying HTML as code.

    card_html = (
        f'<div class="step {state}">'
        f'<div class="step-top">'
        f'<div class="step-title">'
        f'<span class="step-number">{index:02d}</span>'
        f'{html.escape(title)}'
        f'</div>'
        f'<span class="step-status">{label}</span>'
        f'</div>'
        f'<div class="step-desc">'
        f'{html.escape(description)}'
        f'</div>'
        f'</div>'
    )

    st.markdown(card_html, unsafe_allow_html=True)


# ============================================================
# HERO SECTION
# ============================================================

hero_html = (
    '<div class="hero">'
    '<div class="eyebrow">'
    'INTELLIGENT MULTI-AGENT RESEARCH PLATFORM'
    '</div>'
    '<h1>RESEARCHOVA <span>AI</span></h1>'
    '<div class="tagline">'
    'Research Smarter. Discover Deeper.'
    '</div>'
    '<div class="subtitle">'
    'An Intelligent Multi-Agent AI Research System '
    'Powered by LangChain'
    '</div>'
    '</div>'
    '<div class="divider"></div>'
)

st.markdown(hero_html, unsafe_allow_html=True)


# ============================================================
# MAIN LAYOUT
# ============================================================

left, right = st.columns([1.05, 1], gap="large")


# ============================================================
# RESEARCH INPUT
# ============================================================

with left:

    st.markdown(
        '<div class="section-title">Start your research</div>',
        unsafe_allow_html=True
    )

    with st.form("research_form"):

        topic = st.text_input(
            "Research Topic",
            placeholder="e.g. Impact of war on stock markets",
            key="topic_input"
        )

        submitted = st.form_submit_button(
            "⚡ Run Research Pipeline",
            use_container_width=True
        )

    st.markdown(
        '<div class="helper">'
        'Explore topics such as LLM agents, '
        'CRISPR gene editing, or fusion energy.'
        '</div>',
        unsafe_allow_html=True
    )


# ============================================================
# PIPELINE STATUS
# ============================================================

with right:

    st.markdown(
        '<div class="section-title">Research Pipeline</div>',
        unsafe_allow_html=True
    )

    pipeline_placeholder = st.empty()

    def render_pipeline():
        """Refresh pipeline cards in their existing location."""

        with pipeline_placeholder.container():
            for index, (key, title, desc) in enumerate(
                STEPS, start=1
            ):
                step_card(index, key, title, desc)

    render_pipeline()


# ============================================================
# HANDLE BUTTON CLICK
# ============================================================

if submitted:

    if not topic.strip():

        st.warning("Please enter a research topic first.")

    elif not st.session_state.running:

        st.session_state.results = {}
        st.session_state.topic_saved = topic.strip()
        st.session_state.running = True
        st.session_state.done = False
        st.session_state.error = ""

        st.rerun()


# ============================================================
# EXECUTE RESEARCH PIPELINE
# ============================================================

if st.session_state.running:

    topic_val = st.session_state.topic_saved

    try:

        with st.status(
            "Research agents are working...",
            expanded=True
        ) as status:

            # STEP 1: SEARCH AGENT

            if "search" not in st.session_state.results:

                st.write("🔍 Search Agent is working...")

                search_agent = build_search_agent()

                search_response = search_agent.invoke({
                    "messages": [
                        (
                            "user",
                            f"Find recent, reliable and detailed "
                            f"information about: {topic_val}"
                        )
                    ]
                })

                st.session_state.results["search"] = (
                    as_text(search_response["messages"][-1])
                )

                render_pipeline()

            # STEP 2: READER AGENT

            if "reader" not in st.session_state.results:

                st.write("📄 Reader Agent is working...")

                reader_agent = build_reader_agent()

                search_results = st.session_state.results["search"]

                reader_response = reader_agent.invoke({
                    "messages": [
                        (
                            "user",
                            f"Based on the following search "
                            f"results about '{topic_val}', "
                            f"pick the most relevant URL "
                            f"and scrape it for deeper content.\n\n"
                            f"Search Results:\n"
                            f"{search_results[:800]}"
                        )
                    ]
                })

                st.session_state.results["reader"] = (
                    as_text(reader_response["messages"][-1])
                )

                render_pipeline()

            # STEP 3: WRITER CHAIN

            if "writer" not in st.session_state.results:

                st.write("✍️ Writer Chain is drafting the report...")

                research_combined = (
                    "SEARCH RESULTS:\n"
                    + st.session_state.results["search"]
                    + "\n\nDETAILED SCRAPED CONTENT:\n"
                    + st.session_state.results["reader"]
                )

                writer_response = writer_chain.invoke({
                    "topic": topic_val,
                    "research": research_combined
                })

                st.session_state.results["writer"] = (
                    as_text(writer_response)
                )

                render_pipeline()

            # STEP 4: CRITIC CHAIN

            if "critic" not in st.session_state.results:

                st.write("🧐 Critic Chain is reviewing the report...")

                critic_response = critic_chain.invoke({
                    "report": st.session_state.results["writer"]
                })

                st.session_state.results["critic"] = (
                    as_text(critic_response)
                )

                render_pipeline()

            status.update(
                label="✅ Research completed successfully!",
                state="complete",
                expanded=False
            )

        st.session_state.done = True

    except Exception as exc:

        st.session_state.error = (
            f"{type(exc).__name__}: {exc}"
        )

    finally:

        st.session_state.running = False

    st.rerun()


# ============================================================
# ERROR DISPLAY
# ============================================================

if st.session_state.error:

    st.error(
        "Research pipeline stopped: "
        + st.session_state.error
    )

    st.info(
        "Please check your API configuration "
        "or agent implementation and try again."
    )


# ============================================================
# RESULTS DISPLAY
# ============================================================

results = st.session_state.results

if results:

    st.markdown(
        '<div class="divider"></div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-title">Research Results</div>',
        unsafe_allow_html=True
    )

    # SEARCH RESULTS

    if "search" in results:

        with st.expander(
            "🔍 Search Agent Output",
            expanded=False
        ):

            st.markdown(
                results["search"],
                unsafe_allow_html=False
            )

    # READER RESULTS

    if "reader" in results:

        with st.expander(
            "📄 Reader Agent Output",
            expanded=False
        ):

            st.markdown(
                results["reader"],
                unsafe_allow_html=False
            )

    # FINAL RESEARCH REPORT

    if "writer" in results:

        st.markdown(
            '<div class="report-heading">'
            '📝 Final Research Report'
            '</div>',
            unsafe_allow_html=True
        )

        with st.container(border=True):
            st.markdown(results["writer"])

        # DOWNLOAD REPORT

        safe_name = re.sub(
            r"[^a-zA-Z0-9_-]+",
            "_",
            st.session_state.topic_saved
        ).strip("_")[:45] or "research"

        st.download_button(
            label="⬇ Download Research Report (.md)",
            data=results["writer"],
            file_name=f"RESEARCHOVA_{safe_name}.md",
            mime="text/markdown",
            use_container_width=False
        )

    # CRITIC FEEDBACK

    if "critic" in results:

        st.markdown(
            '<div class="feedback-heading">'
            '🧐 Critic Feedback'
            '</div>',
            unsafe_allow_html=True
        )

        with st.container(border=True):
            st.markdown(results["critic"])


# ============================================================
# FOOTER
# ============================================================

st.markdown(
    '<div class="footer-note">'
    'RESEARCHOVA AI🤖 · Research Smarter. Discover Deeper.'
    '<br>'
    'An Intelligent Multi-Agent AI Research System '
    'Powered by LangChain'
    '<br>'
    'Built with Streamlit❤️'
    '</div>',
    unsafe_allow_html=True
)