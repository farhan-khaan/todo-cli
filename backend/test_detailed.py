import sys
sys.path.insert(0, '.')

print("Step 1: Testing pydantic...")
try:
    import pydantic
    print(f"   Pydantic {pydantic.__version__} imported OK")
except Exception as e:
    print(f"   ERROR: {e}")
    import traceback
    traceback.print_exc()

print("\nStep 2: Testing pydantic_settings...")
try:
    import pydantic_settings
    print(f"   pydantic_settings {pydantic_settings.__version__} imported OK")
except Exception as e:
    print(f"   ERROR: {e}")
    import traceback
    traceback.print_exc()

print("\nStep 3: Testing BaseSettings import...")
try:
    from pydantic_settings import BaseSettings
    print("   BaseSettings imported OK")
except Exception as e:
    print(f"   ERROR: {e}")
    import traceback
    traceback.print_exc()

print("\nStep 4: Testing app.config import...")
try:
    from app import config
    print("   app.config module imported OK")
except Exception as e:
    print(f"   ERROR: {e}")
    import traceback
    traceback.print_exc()
