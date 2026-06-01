# Video Time Cleaner

A tiny Streamlit app for cleaning messy raw video notes into one time range per
line, ready to paste into Excel.

## Run Locally

```bash
python -m pip install -r requirements.txt
streamlit run streamlit_app.py
```

## Deploy On Streamlit Community Cloud

1. Upload this folder to a GitHub repository.
2. In Streamlit Community Cloud, create a new app from that repo.
3. Set the main file path to `streamlit_app.py`.

## Example

Input:

```text
L 202-95 3:02.7-3:05.7, L 212-18 8:03.7-8:09.0, L 106-152 8:18.0-8:19.7
```

Output:

```text
3:02.7-3:05.7
8:03.7-8:09.0
8:18.0-8:19.7
```
