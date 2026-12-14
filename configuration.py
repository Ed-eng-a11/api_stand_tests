import os

# Base URL of the Urban Grocers test server, without a trailing slash.
# Read from the URL_SERVICE environment variable (each server instance has its own URL).
URL_SERVICE = os.getenv(
    "URL_SERVICE", "https://your-server.containerhub.tripleten-services.com"
).rstrip("/")

DOC_PATH = "/docs/"
LOG_MAIN_PATH = "/api/logs/main/"
USERS_TABLE_PATH = "/api/db/resources/user_model.csv"
CREATE_USER_PATH = "/api/v1/users/"
PRODUCTS_KITS_PATH = "/api/v1/products/kits/"
