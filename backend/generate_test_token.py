#!/usr/bin/env python3
"""Generate a test JWT token for API testing"""

import sys
sys.path.insert(0, '.')

from app.core.security import create_access_token

# Generate token for test user
user_id = "123e4567-e89b-12d3-a456-426614174000"
token = create_access_token(user_id)

print("\n" + "="*60)
print("🔑 TEST JWT TOKEN")
print("="*60)
print("\nCopy this token and use it in Swagger UI:\n")
print(token)
print("\n" + "="*60)
print("\nHow to use in Swagger UI:")
print("1. Click the 'Authorize' button (top right)")
print("2. Paste this token in the 'Value' field")
print("3. Click 'Authorize'")
print("4. Click 'Close'")
print("5. Now you can test all endpoints!")
print("="*60 + "\n")
