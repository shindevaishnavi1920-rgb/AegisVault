import streamlit as st
import os
from cryptography.fernet import Fernet

# 1. Page Configuration Setup
st.set_page_config(page_title="AegisVault Secure Locker", page_icon="🔐", layout="centered")

st.markdown("""
    <style>
    .title-text { color: #0284c7; font-weight: 800; font-family: monospace; }
    .success-box { background-color: #f0fdf4; border: 1px solid #bbf7d0; color: #166534; padding: 10px; border-radius: 6px; }
    </style>
""", unsafe_allow_html=True)

st.markdown('<h1 class="title-text">⚡ AEGIS.VAULT SYMMETRIC CRYPTO LOCKER</h1>', unsafe_allow_html=True)
st.caption("Military-Grade AES-256 Symmetric Data Encryption Vault")
st.write("---")

# 2. Resilient Key Management Logic
# This makes it work flawlessly on GitHub/Streamlit cloud platforms without missing files!
if 'secret_key' not in st.session_state:
    KEY_FILE = "secret.key"
    if os.path.exists(KEY_FILE):
        with open(KEY_FILE, "rb") as kf:
            st.session_state.secret_key = kf.read()
    else:
        generated_key = Fernet.generate_key()
        st.session_state.secret_key = generated_key
        with open(KEY_FILE, "wb") as kf:
            kf.write(generated_key)

fernet_engine = Fernet(st.session_state.secret_key)

# 3. WORKSPACE 1: DATA LOCKING PIPELINE
st.subheader("🔑 1. Lock Secure Message Container")
plaintext_input = st.text_area("Enter Plaintext String Target", placeholder="Type your highly confidential message or password credentials here...")

if st.button("Lock Container", type="primary"):
    if plaintext_input:
        try:
            # Execute AES-256 rounds
            encrypted_bytes = fernet_engine.encrypt(plaintext_input.encode())
            ciphertext = encrypted_bytes.decode()
            
            # Save ciphertext to session state memory so it passes automatically
            st.session_state.generated_ciphertext = ciphertext
            st.success("Message secure! Ciphertext data block generated successfully below.")
        except Exception as e:
            st.error(f"Encryption error: {str(e)}")
    else:
        st.warning("Please enter text inside the plaintext target container first.")

# 4. WORKSPACE 2: DATA UNLOCKING PIPELINE
st.write("---")
st.subheader("🔓 2. Unlock & Verify Scrambled String")

# Automatically pre-fills the ciphertext generated above to save time
saved_ciphertext = st.session_state.get('generated_ciphertext', '')
ciphertext_input = st.text_area("Enter AES-256 Ciphertext String", value=saved_ciphertext, placeholder="Paste your scrambled gAAAAAB... string block here")

if st.button("Unlock & Verify"):
    if ciphertext_input:
        try:
            # Reversing the cryptographic transformation rounds
            decrypted_bytes = fernet_engine.decrypt(ciphertext_input.encode())
            decrypted_text = decrypted_bytes.decode()
            
            st.markdown(f"""
                <div class="success-box">
                    <strong>✓ Verification Clean. Original Plaintext Restored:</strong><br>
                    {decrypted_text}
                </div>
            """, unsafe_allow_html=True)
        except Exception:
            st.error("🚨 Access Blocked: Invalid Cryptographic Key or Modified Ciphertext Block Tag!")
    else:
        st.warning("Please input an encrypted string to run decryption checks.")