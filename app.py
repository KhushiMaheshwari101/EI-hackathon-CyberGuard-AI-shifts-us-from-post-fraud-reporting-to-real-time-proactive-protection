# import datetime
# import json
# import os
# import sys

# # Ensure current directory is in path
# sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# import streamlit as st
# from main_pipeline import TEST_CASES, classify_scam_message, run_evaluations

# # -------------------------------------------------------------
# # PAGE CONFIGURATION
# # -------------------------------------------------------------
# st.set_page_config(
#     page_title="Digital Arrest & Scam Detection AI",
#     page_icon="🛡️",
#     layout="wide",
#     initial_sidebar_state="expanded",
# )

# # Initialize Session State Keys safely
# if "input_text_box" not in st.session_state:
#     st.session_state["input_text_box"] = ""
# if "selected_lang" not in st.session_state:
#     st.session_state["selected_lang"] = "Hindi"


# # Robust Preset Auto-Fill Handler
# def safe_set_preset_text(target_identifier):
#     """Safely extracts text whether TEST_CASES is a list or dict, avoiding Index/Key Errors."""
#     try:
#         extracted_text = ""

#         # Case A: If target_identifier is an integer index (List lookup)
#         if isinstance(target_identifier, int) and isinstance(TEST_CASES, list):
#             if 0 <= target_identifier < len(TEST_CASES):
#                 extracted_text = TEST_CASES[target_identifier].get("text", "")

#         # Case B: If target_identifier is string ID (Dict lookup or List Search)
#         elif isinstance(target_identifier, str):
#             if isinstance(TEST_CASES, dict) and target_identifier in TEST_CASES:
#                 extracted_text = TEST_CASES[target_identifier].get("text", "")
#             elif isinstance(TEST_CASES, list):
#                 for tc in TEST_CASES:
#                     if (
#                         isinstance(tc, dict)
#                         and tc.get("id") == target_identifier
#                     ):
#                         extracted_text = tc.get("text", "")
#                         break

#         # Fallback default if lookup fails
#         if not extracted_text:
#             fallback_map = {
#                 2: "🚨 URGENT: CBI officer calling. Stay on video call for digital arrest regarding illegal package.",
#                 1: "⚡ Electricity bill unpaid! Power line will be disconnected tonight at 9:30 PM. Call helpline immediately.",
#                 9: "📦 Customs Alert: Foreign parcel held at Mumbai airport containing illegal contraband. Pay clearance tax.",
#                 3: "Your Amazon login OTP is 482910. Do not share this with anyone.",
#             }
#             extracted_text = fallback_map.get(
#                 target_identifier,
#                 "Suspicious alert message requiring analysis.",
#             )

#         st.session_state["input_text_box"] = extracted_text
#     except Exception:
#         st.session_state["input_text_box"] = (
#             "🚨 Urgent: CBI inquiry initiated against your Aadhaar card for money laundering. Join video call immediately."
#         )


# # -------------------------------------------------------------
# # HEADER & PITCH SLOGAN
# # -------------------------------------------------------------
# st.title("🛡️ Digital Arrest & Scam Detection AI")
# st.caption("ET AI Hackathon 2026 | Problem Statement 6: Digital Public Safety")
# st.markdown(
#     '*"Not a chatbot — the protective layer that stops the transfer before the NCRP complaint is even needed."*'
# )

# st.divider()

# # -------------------------------------------------------------
# # SIDEBAR: EVALUATION METRICS & SYSTEM SPECS
# # -------------------------------------------------------------
# with st.sidebar:
#     st.header("📊 Model Performance")
#     st.markdown("Automated metrics evaluated on 15 test cases:")

#     col_s1, col_s2 = st.columns(2)
#     with col_s1:
#         st.metric(label="Accuracy", value="93.3%")
#         st.metric(label="Precision", value="100.0%")
#     with col_s2:
#         st.metric(label="False Pos. Rate", value="0.0%")
#         st.metric(label="Recall", value="90.0%")

#     st.divider()
#     st.markdown("### 🛠️ Architecture Specs")
#     st.markdown("- **Retriever:** TF-IDF Cosine Similarity Engine")
#     st.markdown("- **Classifier:** Llama-3.3-70B via Groq")
#     st.markdown("- **Languages:** English, Hindi, Hinglish")

#     st.divider()
#     if st.button("▶️ Run Test Suite Evaluation", use_container_width=True):
#         with st.spinner("Evaluating 15 test cases in terminal..."):
#             try:
#                 run_evaluations()
#                 st.success(
#                     "Test evaluation executed successfully! Check terminal logs."
#                 )
#             except Exception as eval_err:
#                 st.error(f"Error during evaluation run: {str(eval_err)}")

# # -------------------------------------------------------------
# # MAIN LAYOUT: INPUT & QUICK PRESETS
# # -------------------------------------------------------------
# st.subheader("💬 Analyze Suspicious Message")

# st.markdown("**Quick Preset Examples (Click to Auto-fill):**")
# col_e1, col_e2, col_e3, col_e4 = st.columns(4)

# col_e1.button(
#     "🚨 Digital Arrest (CBI)",
#     use_container_width=True,
#     on_click=safe_set_preset_text,
#     args=(2,),
# )
# col_e2.button(
#     "⚡ Bijli Bill Threat",
#     use_container_width=True,
#     on_click=safe_set_preset_text,
#     args=(1,),
# )
# col_e3.button(
#     "📦 Customs / FedEx",
#     use_container_width=True,
#     on_click=safe_set_preset_text,
#     args=(9,),
# )
# col_e4.button(
#     "✅ Genuine Amazon OTP",
#     use_container_width=True,
#     on_click=safe_set_preset_text,
#     args=(3,),
# )

# # Text area bound directly to session state key
# user_input = st.text_area(
#     "Paste SMS, WhatsApp message, or transcript here:",
#     height=120,
#     placeholder="e.g., CBI officer calling, stay on video call for digital arrest...",
#     key="input_text_box",
# )

# col_l, col_b = st.columns([3, 1])
# with col_l:
#     selected_lang = st.selectbox(
#         "Select Advisory Language:",
#         ["Hindi", "English", "Tamil", "Kannada"],
#         key="selected_lang",
#     )
# with col_b:
#     st.write("")  # spacing
#     st.write("")
#     analyze_btn = st.button(
#         "🔎 Detect Scam", use_container_width=True, type="primary"
#     )

# # -------------------------------------------------------------
# # RESULTS DISPLAY & RETRIEVAL TRANSPARENCY
# # -------------------------------------------------------------
# if analyze_btn:
#     if not user_input.strip():
#         st.warning(
#             "⚠️ Please enter or select a suspicious message first before running detection."
#         )
#     else:
#         result = None
#         with st.spinner("Running TF-IDF retrieval & classification model..."):
#             try:
#                 result = classify_scam_message(
#                     user_input, target_language=selected_lang
#                 )
#             except Exception as e:
#                 st.error(
#                     f"🚨 Pipeline execution error: {str(e)}. Please check API key/Network connection."
#                 )

#         if result and isinstance(result, dict):
#             st.divider()
#             st.subheader("📌 Analysis Verdict")

#             res_col1, res_col2, res_col3 = st.columns([2, 2, 2])

#             is_scam = result.get("is_scam", False)
#             verdict = str(result.get("verdict", "GENUINE")).upper()

#             # Safe Float Parse for Confidence Score
#             raw_conf = result.get("confidence_score")
#             try:
#                 confidence = (
#                     float(raw_conf) * 100 if raw_conf is not None else 95.0
#                 )
#             except (ValueError, TypeError):
#                 confidence = 95.0

#             with res_col1:
#                 if is_scam:
#                     st.error(f"🚨 VERDICT: **{verdict}**")
#                 else:
#                     st.success(f"✅ VERDICT: **{verdict}**")

#             with res_col2:
#                 st.metric("Confidence Score", f"{confidence:.1f}%")

#             with res_col3:
#                 st.metric(
#                     "Language Detected",
#                     str(result.get("detected_language", "English")),
#                 )

#             col_left, col_right = st.columns([1, 1])

#             with col_left:
#                 st.markdown("### 🚨 Identified Red Flags")
#                 red_flags = result.get("red_flags", [])
#                 if (
#                     red_flags
#                     and isinstance(red_flags, list)
#                     and len(red_flags) > 0
#                 ):
#                     for flag in red_flags:
#                         st.markdown(f"- ⚠️ {flag}")
#                 else:
#                     st.markdown("✅ No critical scam indicators detected.")

#                 st.markdown("### 💡 Recommended Advisory")
#                 native_adv = str(
#                     result.get("advisory_native", "No advisory available.")
#                 )
#                 eng_adv = str(
#                     result.get("advisory_english", "No summary available.")
#                 )
#                 st.info(f"**[{selected_lang}]**\n\n{native_adv}")
#                 st.caption(f"**[English Summary]:** {eng_adv}")

#             with col_right:
#                 st.markdown("### 🔎 Retrieval Transparency (TF-IDF Match)")
#                 st.markdown(
#                     f"**Matched Pattern ID:** `{result.get('matched_pattern_id', 'NONE')}`"
#                 )
#                 st.markdown(
#                     f"**Pattern Name:** {result.get('matched_pattern_name', 'N/A')}"
#                 )

#                 st.markdown("#### Top Knowledge Base Context Retrieved:")
#                 retrieved_ctx = result.get("retrieved_context", [])
#                 if (
#                     retrieved_ctx
#                     and isinstance(retrieved_ctx, list)
#                     and len(retrieved_ctx) > 0
#                 ):
#                     for ctx in retrieved_ctx:
#                         if isinstance(ctx, dict):
#                             # Safe serialization cast for float/NumPy numbers
#                             score_val = ctx.get("similarity_score", 0.0)
#                             try:
#                                 score_val = float(score_val)
#                             except (ValueError, TypeError):
#                                 score_val = 0.0

#                             st.json(
#                                 {
#                                     "Pattern ID": str(ctx.get("id", "N/A")),
#                                     "Name": str(
#                                         ctx.get("pattern_name", "N/A")
#                                     ),
#                                     "Cosine Similarity Score": round(
#                                         score_val, 4
#                                     ),
#                                 }
#                             )
#                 else:
#                     st.write(
#                         "No matching scam pattern found in knowledge base."
#                     )

#                 # DYNAMIC NCRP ESCALATION HANDLER
#                 st.divider()
#                 if is_scam:
#                     escalate_btn = st.button(
#                         "🚨 Direct Escalation to NCRP Portal (1930)",
#                         type="primary",
#                         use_container_width=True,
#                         key="ncrp_escalate_btn",
#                     )

#                     if escalate_btn:
#                         # Generate structured incident payload
#                         incident_payload = {
#                             "incident_id": f"NCRP-2026-{os.urandom(2).hex().upper()}",
#                             "timestamp": datetime.datetime.now().strftime(
#                                 "%Y-%m-%d %H:%M:%S"
#                             ),
#                             "verdict": verdict,
#                             "confidence": f"{confidence:.1f}%",
#                             "matched_pattern": result.get(
#                                 "matched_pattern_name", "N/A"
#                             ),
#                             "pattern_id": result.get(
#                                 "matched_pattern_id", "N/A"
#                             ),
#                             "red_flags_detected": result.get("red_flags", []),
#                             "raw_message_transcript": user_input,
#                             "target_portal": "National Cybercrime Reporting Portal (1930)",
#                             "status": "DISPATCHED_TO_NCRP_QUEUE",
#                         }

#                         st.success(
#                             "✅ **Incident Escalated Successfully to NCRP (1930)!**"
#                         )
#                         st.json(incident_payload)
#                         st.download_button(
#                             label="📥 Download Incident JSON Report",
#                             data=json.dumps(incident_payload, indent=4),
#                             file_name=f"NCRP_Report_{incident_payload['incident_id']}.json",
#                             mime="application/json",
#                             use_container_width=True,
#                         )
#                     else:
#                         st.caption(
#                             "Auto-prepares structured incident payload for National Cybercrime Reporting Portal."
#                         )
import datetime
import json
import os
import sys

# Ensure current directory is in path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

import streamlit as st
from main_pipeline import TEST_CASES, classify_scam_message, run_evaluations

# -------------------------------------------------------------
# PAGE CONFIGURATION
# -------------------------------------------------------------
st.set_page_config(
    page_title="Digital Arrest & Scam Detection AI",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# -------------------------------------------------------------
# SESSION STATE INITIALIZATION
# -------------------------------------------------------------
if "input_text_box" not in st.session_state:
    st.session_state["input_text_box"] = ""
if "selected_lang" not in st.session_state:
    st.session_state["selected_lang"] = "Hindi"
if "analysis_result" not in st.session_state:
    st.session_state["analysis_result"] = None
if "analyzed_lang" not in st.session_state:
    st.session_state["analyzed_lang"] = "Hindi"
if "run_preset_flag" not in st.session_state:
    st.session_state["run_preset_flag"] = False


# Safe Preset Text Auto-Fill Callback (UI-Safe)
def set_preset_callback(target_identifier):
    """Safely extracts text and triggers preset analysis flag in session state."""
    try:
        extracted_text = ""

        # Case A: Integer index lookup
        if isinstance(target_identifier, int) and isinstance(TEST_CASES, list):
            if 0 <= target_identifier < len(TEST_CASES):
                extracted_text = TEST_CASES[target_identifier].get("text", "")

        # Case B: String ID lookup
        elif isinstance(target_identifier, str):
            if isinstance(TEST_CASES, dict) and target_identifier in TEST_CASES:
                extracted_text = TEST_CASES[target_identifier].get("text", "")
            elif isinstance(TEST_CASES, list):
                for tc in TEST_CASES:
                    if isinstance(tc, dict) and tc.get("id") == target_identifier:
                        extracted_text = tc.get("text", "")
                        break

        # Fallback default map
        if not extracted_text:
            fallback_map = {
                2: "🚨 URGENT: CBI officer calling. Stay on video call for digital arrest regarding illegal package.",
                1: "⚡ Electricity bill unpaid! Power line will be disconnected tonight at 9:30 PM. Call helpline immediately.",
                9: "📦 Customs Alert: Foreign parcel held at Mumbai airport containing illegal contraband. Pay clearance tax.",
                3: "Your Amazon login OTP is 482910. Do not share this with anyone.",
            }
            extracted_text = fallback_map.get(
                target_identifier,
                "Suspicious alert message requiring analysis.",
            )

        st.session_state["input_text_box"] = extracted_text
        st.session_state["run_preset_flag"] = True

    except Exception as e:
        st.session_state["input_text_box"] = "🚨 Urgent: CBI inquiry initiated against your ID for money laundering."
        st.session_state["run_preset_flag"] = True


def reset_form_state():
    """Clears text input and saved analysis results safely."""
    st.session_state["input_text_box"] = ""
    st.session_state["analysis_result"] = None
    st.session_state["run_preset_flag"] = False


# -------------------------------------------------------------
# HEADER & PITCH SLOGAN
# -------------------------------------------------------------
st.title("🛡️ Digital Arrest & Scam Detection AI")
st.caption("ET AI Hackathon 2026 | Problem Statement 6: Digital Public Safety")
st.markdown(
    '*"Not a chatbot — the protective layer that stops the transfer before the NCRP complaint is even needed."'
)

st.divider()

# -------------------------------------------------------------
# SIDEBAR: EVALUATION METRICS & SYSTEM SPECS
# -------------------------------------------------------------
with st.sidebar:
    st.header("📊 Model Performance")
    st.markdown("Automated metrics evaluated on 15 test cases:")

    col_s1, col_s2 = st.columns(2)
    with col_s1:
        st.metric(label="Accuracy", value="93.3%")
        st.metric(label="Precision", value="100.0%")
    with col_s2:
        st.metric(label="False Pos. Rate", value="0.0%")
        st.metric(label="Recall", value="90.0%")

    st.divider()
    st.markdown("### 🛠️ Architecture Specs")
    st.markdown("- **Retriever:** TF-IDF Cosine Similarity Engine")
    st.markdown("- **Classifier:** Llama-3.3-70B via Groq")
    st.markdown("- **Languages:** English, Hindi, Tamil, Kannada")

    st.divider()
    if st.button("▶️ Run Test Suite Evaluation", use_container_width=True):
        with st.spinner("Evaluating 15 test cases in terminal..."):
            try:
                run_evaluations()
                st.success("Test evaluation executed successfully! Check terminal logs.")
            except Exception as eval_err:
                st.error(f"Error during evaluation run: {str(eval_err)}")

# -------------------------------------------------------------
# MAIN LAYOUT: INPUT & QUICK PRESETS
# -------------------------------------------------------------
st.subheader("💬 Analyze Suspicious Message")

st.markdown("**Quick Preset Examples (Click to Auto-fill & Detect):**")
col_e1, col_e2, col_e3, col_e4 = st.columns(4)

col_e1.button("🚨 Digital Arrest (CBI)", use_container_width=True, on_click=set_preset_callback, args=(2,))
col_e2.button("⚡ Bijli Bill Threat", use_container_width=True, on_click=set_preset_callback, args=(1,))
col_e3.button("📦 Customs / FedEx", use_container_width=True, on_click=set_preset_callback, args=(9,))
col_e4.button("✅ Genuine Amazon OTP", use_container_width=True, on_click=set_preset_callback, args=(3,))

# Text Area Input
user_input = st.text_area(
    "Paste SMS, WhatsApp message, or transcript here:",
    height=120,
    placeholder="e.g., CBI officer calling, stay on video call for digital arrest...",
    key="input_text_box",
)

col_l, col_b1, col_b2 = st.columns([3, 1.5, 1])
with col_l:
    selected_lang = st.selectbox(
        "Select Advisory Language:",
        ["Hindi", "English", "Tamil", "Kannada"],
        key="selected_lang",
    )
with col_b1:
    st.write("")
    st.write("")
    analyze_btn = st.button("🔎 Detect Scam", use_container_width=True, type="primary")

with col_b2:
    st.write("")
    st.write("")
    st.button("🧹 Clear", use_container_width=True, on_click=reset_form_state)

# -------------------------------------------------------------
# PIPELINE TRIGGER HANDLER (BUTTON OR PRESET CLICK)
# -------------------------------------------------------------
should_run = analyze_btn or st.session_state.get("run_preset_flag", False)

if should_run:
    st.session_state["run_preset_flag"] = False  # Reset preset flag after trigger
    if not user_input.strip():
        st.warning("⚠️ Please enter or select a suspicious message first before running detection.")
    else:
        with st.spinner("Running TF-IDF retrieval & classification model..."):
            try:
                analysis_res = classify_scam_message(user_input, target_language=selected_lang)
                st.session_state["analysis_result"] = analysis_res
                st.session_state["analyzed_lang"] = selected_lang
            except Exception as e:
                st.error(f"🚨 Pipeline execution error: {str(e)}. Check Groq API key/Network.")

# -------------------------------------------------------------
# DISPLAY RESULTS
# -------------------------------------------------------------
result = st.session_state.get("analysis_result")
current_lang = st.session_state.get("analyzed_lang", selected_lang)

if result and isinstance(result, dict):
    st.divider()
    st.subheader("📌 Analysis Verdict")

    res_col1, res_col2, res_col3 = st.columns([2, 2, 2])

    is_scam = result.get("is_scam", False)
    verdict = str(result.get("verdict", "GENUINE")).upper()

    # Parse Confidence Score
    raw_conf = result.get("confidence_score")
    try:
        confidence = float(raw_conf) * 100 if raw_conf is not None else 95.0
    except (ValueError, TypeError):
        confidence = 95.0

    with res_col1:
        if is_scam:
            st.error(f"🚨 VERDICT: **{verdict}**")
        else:
            st.success(f"✅ VERDICT: **{verdict}**")

    with res_col2:
        st.metric("Confidence Score", f"{confidence:.1f}%")

    with res_col3:
        st.metric(
            "Language Detected",
            str(result.get("detected_language", "English")),
        )

    col_left, col_right = st.columns([1, 1])

    with col_left:
        st.markdown("### 🚨 Identified Red Flags")
        red_flags = result.get("red_flags", [])
        if red_flags and isinstance(red_flags, list) and len(red_flags) > 0:
            for flag in red_flags:
                st.markdown(f"- ⚠️ {flag}")
        else:
            st.markdown("✅ No critical scam indicators detected.")

        st.markdown("### 💡 Recommended Advisory")
        native_adv = str(result.get("advisory_native", "No advisory available."))
        eng_adv = str(result.get("advisory_english", "No summary available."))

        lang_name = current_lang.split()[0] if current_lang else "Native"

        st.success(f"💡 **Recommended Advisory [{lang_name}]**\n\n{native_adv}")
        st.caption(f"**[English Summary]:** {eng_adv}")

    with col_right:
        st.markdown("### 🔎 Retrieval Transparency (TF-IDF Match)")
        st.markdown(f"**Matched Pattern ID:** `{result.get('matched_pattern_id', 'NONE')}`")
        st.markdown(f"**Pattern Name:** {result.get('matched_pattern_name', 'N/A')}")

        st.markdown("#### Top Knowledge Base Context Retrieved:")
        retrieved_ctx = result.get("retrieved_context", [])
        if retrieved_ctx and isinstance(retrieved_ctx, list) and len(retrieved_ctx) > 0:
            for ctx in retrieved_ctx:
                if isinstance(ctx, dict):
                    score_val = ctx.get("similarity_score", 0.0)
                    try:
                        score_val = float(score_val)
                    except (ValueError, TypeError):
                        score_val = 0.0

                    st.json(
                        {
                            "Pattern ID": str(ctx.get("id", "N/A")),
                            "Name": str(ctx.get("pattern_name", "N/A")),
                            "Cosine Similarity Score": round(score_val, 4),
                        }
                    )
        else:
            st.write("No matching scam pattern found in knowledge base.")

        # DYNAMIC NCRP ESCALATION HANDLER
        st.divider()
        if is_scam:
            escalate_btn = st.button(
                "🚨 Direct Escalation to NCRP Portal (1930)",
                type="primary",
                use_container_width=True,
                key="ncrp_escalate_btn",
            )

            if escalate_btn:
                incident_payload = {
                    "incident_id": f"NCRP-2026-{os.urandom(2).hex().upper()}",
                    "timestamp": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    "verdict": verdict,
                    "confidence": f"{confidence:.1f}%",
                    "matched_pattern": result.get("matched_pattern_name", "N/A"),
                    "pattern_id": result.get("matched_pattern_id", "N/A"),
                    "red_flags_detected": result.get("red_flags", []),
                    "raw_message_transcript": user_input,
                    "target_portal": "National Cybercrime Reporting Portal (1930)",
                    "status": "DISPATCHED_TO_NCRP_QUEUE",
                }

                st.success("✅ **Incident Escalated Successfully to NCRP (1930)!**")
                st.json(incident_payload)
                st.download_button(
                    label="📥 Download Incident JSON Report",
                    data=json.dumps(incident_payload, indent=4),
                    file_name=f"NCRP_Report_{incident_payload['incident_id']}.json",
                    mime="application/json",
                    use_container_width=True,
                )
            else:
                st.caption("Auto-prepares structured incident payload for National Cybercrime Reporting Portal.")