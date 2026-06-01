import streamlit as st

from time_cleaner import extract_time_ranges, format_time_ranges


EXAMPLE_DISPLAY = """L 202-95 3:02.7-3:05.7,
L 212-18 8:03.7-8:09.0,
L 106-152 8:18.0-8:19.7"""


st.set_page_config(page_title="Video Time Cleaner", layout="centered")

st.title("Video Time Cleaner")
st.caption("Paste messy video notes. Copy the cleaned time ranges into Excel.")

with st.sidebar:
    st.header("Options")
    normalize_dot_separator = st.checkbox(
        "Fix dot typos like 24.15.10",
        value=True,
        help="Changes a time like 24.15.10 into 24:15.10.",
    )
    dedupe = st.checkbox(
        "Remove duplicate time ranges",
        value=False,
        help="Keeps the first copy and removes repeated identical ranges.",
    )

    st.divider()
    st.write("Example")
    st.code(EXAMPLE_DISPLAY, language="text")


with st.form("cleaner_form"):
    raw_text = st.text_area(
        "Paste raw notes",
        value="",
        height=230,
        placeholder=(
            "hospital, R 162-P24 9:39.5-9:45.0, L1, R2, "
            "L 202-95 3:02.7-3:05.7"
        ),
    )
    st.form_submit_button("Clean")

results = extract_time_ranges(
    raw_text,
    normalize_dot_separator=normalize_dot_separator,
    dedupe=dedupe,
)
output = format_time_ranges(results)

left, right = st.columns(2)
left.metric("Time ranges found", len(results))
right.metric("Output rows", len(output.splitlines()) if output else 0)

st.text_area(
    "Cleaned output",
    value=output,
    height=280,
    placeholder="Cleaned time ranges will appear here, one per row.",
)

st.download_button(
    "Download .txt",
    data=output,
    file_name="cleaned_video_times.txt",
    mime="text/plain",
    disabled=not output,
)

if results:
    with st.expander("Review what was extracted"):
        st.dataframe(
            [{"Output": item.cleaned, "Matched text": item.original} for item in results],
            hide_index=True,
            width="stretch",
        )
elif raw_text.strip():
    st.warning("No video time ranges found. Check that each range has a start and end time.")
