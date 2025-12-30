import sys
import traceback

sys.path.insert(0, '.')

print("Testing imports...")

try:
    print("\n1. Importing config...")
    from app.config import settings
    print("   OK - Config imported")
except Exception as e:
    print(f"   ERROR: {e}")
    traceback.print_exc()

try:
    print("\n2. Importing main...")
    from app.main import app
    print("   OK - Main imported")
except Exception as e:
    print(f"   ERROR: {e}")
    traceback.print_exc()
