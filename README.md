# Md. Sajedul Islam: personal website

Personal portfolio: Senior Manager, Business Development at Robi Axiata PLC, working in data science and AI for sales and distribution.

The site is a single page (`index.html`). `streamlit_app.py` serves it on Streamlit Community Cloud.

## Run locally

```bash
pip install -r requirements.txt
streamlit run streamlit_app.py
```

## Deploy on Streamlit Community Cloud

1. Sign in at https://share.streamlit.io with GitHub.
2. Create app → Deploy a public app from GitHub.
3. Repository: this repo · Branch: `main` · Main file: `streamlit_app.py`.
4. Choose an App URL (for example `sajedul-islam`) and click Deploy.

To update the site, replace `index.html` (and any images) and push; Streamlit redeploys automatically.
