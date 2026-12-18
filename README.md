# UniPay – Student Digital Wallet Prototype

UniPay is an educational Streamlit prototype for a proposed university-integrated
digital wallet, initially designed around a pilot at the University of Central Punjab.

## Features
- Demo student account selection and student ID display
- Simulated wallet top-ups
- Simulated student-to-student transfers
- Simulated campus merchant payments
- Simulated university fee payments
- Transaction history with filters and CSV export
- Spending analytics and budget tracking
- Revenue simulation for merchant commissions and university service fees

## Run locally
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Deployment
Upload `app.py`, `requirements.txt`, and this README to a public GitHub repository.
In Streamlit Community Cloud, create an app using that repository and select `app.py`
as the main file.

## Important
This is an educational prototype. It uses fictional student data and session-based
simulated balances. It does not connect to banks, store real funds, or process real
payments. A production service would require university agreements, security review,
and an appropriately authorized financial institution or EMI partner.
