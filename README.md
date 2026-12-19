# Mahmoud Yalla Hooks Dashboard

Standalone Streamlit dashboard for fictional/anonymized marketing delivery data.

## Run locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

The app loads the sample CSVs in `client_drops/` by default. Use the sidebar uploaders to test replacement CSV ingestion. Regenerate sample files from the repository root with `python scripts/build_drops.py`.

## Deploy to Streamlit Community Cloud

Push this repository to GitHub, create an app at https://share.streamlit.io, select `app.py` as the entry point, and deploy.
