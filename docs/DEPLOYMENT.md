# TRACE — Streamlit Community Cloud Deployment

## Current app
The project is designed for Streamlit Community Cloud with `app.py` as the entrypoint.

## Deployment settings
- Repository: `koshithchowdary/trace-investigation`
- Branch: `main`
- Main file: `app.py`
- Visibility: public repository / public app
- Python: use a currently supported Streamlit Community Cloud Python version (default is currently Python 3.12)

## Deploy
1. Open https://share.streamlit.io/
2. Sign in with GitHub and authorize Streamlit for the repository.
3. Select **Create app**.
4. Choose **Yup, I have an app**.
5. Repository: `koshithchowdary/trace-investigation`
6. Branch: `main`
7. File: `app.py`
8. Choose a custom subdomain if available.
9. Click **Deploy**.

## Dependency management
`requirements.txt` is in the repository root. Streamlit Community Cloud detects dependency changes and redeploys automatically.

Current direct dependencies:
- streamlit
- pandas
- reportlab
- python-docx

## Updating the deployed app
Push changes to `main`. Community Cloud monitors the connected GitHub repository and normally reflects application code changes automatically. Dependency changes trigger a dependency rebuild.

## Troubleshooting
If startup fails:
1. Open **Manage app** from the deployed application.
2. Review the deployment logs.
3. Confirm `app.py` exists at repository root.
4. Confirm `requirements.txt` exists at repository root.
5. Confirm package imports are relative to the repository and `trace/__init__.py` exists.
6. Reboot the app after correcting the repository.

## Production notes
The current prototype uses public-source discovery. Production deployment should add API credentials through Streamlit Secrets rather than committing keys to GitHub. High-impact claims should be verified against primary documents and every report should preserve provenance.
