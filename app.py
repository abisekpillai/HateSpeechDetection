import streamlit as st
import json
from main import run_agent

st.set_page_config(page_title="Hate Speech Detector", layout="centered")

st.title("🛡️ Hate Speech Detection Agent")
st.write("Built with CrewAI + OpenRouter")

user_input = st.text_area("Enter text to analyze", height=150)

def _extract_payload(result):
    """Extract a JSON-friendly payload from CrewAI result objects."""
    if isinstance(result, dict):
        return result
    if isinstance(result, str):
        return result

    # CrewAI may return structured objects (e.g., CrewOutput / TaskOutput).
    json_dict = getattr(result, "json_dict", None)
    if json_dict:
        return json_dict

    pydantic_obj = getattr(result, "pydantic", None)
    if pydantic_obj and hasattr(pydantic_obj, "model_dump"):
        return pydantic_obj.model_dump()

    raw = getattr(result, "raw", None)
    if raw:
        return raw

    return str(result)

def safe_parse(result):
    payload = _extract_payload(result)

    if isinstance(payload, dict):
        return payload

    try:
        return json.loads(payload)
    except Exception:
        return {
            "label": "ERROR",
            "reason": str(payload)
        }

if st.button("Analyze"):
    if user_input.strip():
        with st.spinner("Analyzing..."):
            raw_result = run_agent(user_input)
        #st.write(type(raw_result))
        #st.write(raw_result)
        result = safe_parse(raw_result)

        st.write(result.get("reason", "No explanation available"))

    else:
        st.warning("Please enter some text.")
