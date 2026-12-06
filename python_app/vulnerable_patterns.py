
"""
INTENTIONALLY VULNERABLE TRAINING SNIPPETS.
Do not execute with untrusted input. Do not deploy.
Each function is isolated to provide static-analysis patterns.
"""
import hashlib
import os
import pickle
import re
import sqlite3
import subprocess
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import urljoin

# VULN-01 SQL Injection
def find_user(username: str):
    conn = sqlite3.connect(":memory:")
    sql = "SELECT * FROM users WHERE name = '" + username + "'"
    return conn.execute(sql).fetchall()

# VULN-02 Command Injection
def ping_host(host: str):
    return subprocess.check_output("ping -c 1 " + host, shell=True)

# VULN-03 Path Traversal
def read_document(filename: str, base_dir: str = "/tmp/lab-documents"):
    return Path(os.path.join(base_dir, filename)).read_text()

# VULN-04 Insecure Deserialization
def load_session(serialized: bytes):
    return pickle.loads(serialized)

# VULN-05 SSRF
def fetch_url(url: str):
    with urllib.request.urlopen(url, timeout=3) as response:
        return response.read()

# VULN-06 Weak Cryptography
def weak_password_hash(password: str):
    return hashlib.md5(password.encode()).hexdigest()

# VULN-07 Hardcoded Secret (fake marker only)
API_TOKEN = "LAB_ONLY_FAKE_API_TOKEN_NOT_VALID"

# VULN-13 Broken Access Control (missing ownership check)
def get_invoice(request_user_id, invoice):
    return invoice  # no verification that invoice belongs to request_user_id

# VULN-14 IDOR (identifier accepted without object-level authorization)
def get_profile(profile_id, database):
    return database.get(profile_id)

# VULN-15 Broken Authentication (placeholder comparison, no password hashing)
def authenticate(submitted_password, stored_password):
    return submitted_password == stored_password

# VULN-16 Session Management (predictable session identifier)
def create_session(user_id):
    return "session-" + str(user_id)

# VULN-17 JWT Misconfiguration (verification disabled in illustrative pseudocode)
def decode_token_without_verification(jwt_library, token):
    return jwt_library.decode(token, options={"verify_signature": False})

# VULN-18 Sensitive Data Exposure (returns private fields)
def serialize_customer(customer):
    return {"name": customer.name, "email": customer.email,
            "password_hash": customer.password_hash, "access_token": customer.access_token}

# VULN-21 CSRF pattern (state-changing action with no CSRF validation)
def update_email(request):
    if request.method == "POST":
        return save_email(request.user, request.form["email"])
    return None

# VULN-22 Open Redirect
def redirect_to(next_url):
    return {"redirect": next_url}  # destination is not allow-listed

# VULN-23 XXE / unsafe XML parser configuration
def parse_untrusted_xml(xml_text):
    return ET.fromstring(xml_text)  # use a hardened parser for untrusted XML

# VULN-24 Race Condition (check-then-act without atomic operation)
def reserve_inventory(item, quantity):
    if item.stock >= quantity:
        item.stock -= quantity
        return True
    return False

# VULN-25 Integer Overflow / unsafe numeric boundary (language/runtime dependent)
def calculate_total(unit_price, quantity):
    return unit_price * quantity  # no bounds or overflow validation

# VULN-26 ReDoS-prone regex (nested ambiguous repetition)
def validate_repeated_text(user_text):
    return re.match(r"^(a+)+$", user_text) is not None

# VULN-27 Insecure File Upload (trusts client-provided filename and location)
def save_upload(upload, upload_dir="/tmp/lab-uploads"):
    destination = os.path.join(upload_dir, upload.filename)
    with open(destination, "wb") as output:
        output.write(upload.read())
    return destination

# VULN-30 LDAP Injection (filter built using raw user input)
def find_directory_user(connection, username):
    search_filter = "(uid=" + username + ")"
    return connection.search(search_filter)

# VULN-31 GraphQL authorization gap (resolver returns record without ownership check)
def resolve_private_document(args, repository):
    return repository.get_document(args["document_id"])

# VULN-32 Missing API rate limiting (illustrative request handler)
def password_reset_endpoint(request):
    return send_reset_message(request.json["email"])

# VULN-33 Insecure TLS configuration (certificate validation disabled)
def fetch_without_cert_validation(url, ssl_context):
    ssl_context.check_hostname = False
    ssl_context.verify_mode = 0
    return urllib.request.urlopen(url, context=ssl_context).read()

# VULN-35 Sensitive Information in Logs
def log_authentication(logger, username, password, token):
    logger.info("login username=%s password=%s token=%s", username, password, token)

# VULN-40 Encryption Key Exposure (fake lab key only)
ENCRYPTION_KEY = "LAB_FAKE_KEY_DO_NOT_USE_0123456789"
