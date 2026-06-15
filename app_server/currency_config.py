"""
Storefront currency — Pakistani Rupees only (no USD/$).
Override with env if needed: SWIFTCART_CURRENCY_DISPLAY, SWIFTCART_CURRENCY_CODE
"""
import os

# Prefix used in prices, e.g. "Rs." or "Rs "
CURRENCY_DISPLAY = (os.environ.get("SWIFTCART_CURRENCY_DISPLAY") or "Rs.").strip() or "Rs."

# ISO code for labels / meta
CURRENCY_CODE = (os.environ.get("SWIFTCART_CURRENCY_CODE") or "PKR").strip() or "PKR"
