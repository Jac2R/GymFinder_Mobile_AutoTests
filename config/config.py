from dotenv import load_dotenv
import os


load_dotenv()


CLIENT_EMAIL = os.getenv("TEST_EMAIL")
CLIENT_PASSWORD = os.getenv("TEST_PASSWORD")

if not CLIENT_EMAIL:
    raise ValueError("  TEST_EMAIL is not set")

if not CLIENT_PASSWORD:
    raise ValueError("  TEST_PASSWORD is not set")