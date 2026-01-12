#!/usr/bin/env python3
"""
M-Pesa STK Push Implementation
Complete script for initiating M-Pesa STK Push payments
"""

import requests
import base64
import json
from datetime import datetime


class MpesaSTKPush:
    """
    M-Pesa STK Push (Lipa Na M-Pesa Online) implementation
    
    This class handles the complete flow of initiating an STK push payment
    including authentication and payment request.
    """
    
    def __init__(self, consumer_key, consumer_secret, shortcode, passkey, 
                 callback_url, environment='sandbox'):
        """
        Initialize M-Pesa STK Push
        
        Args:
            consumer_key: Your app consumer key from Daraja
            consumer_secret: Your app consumer secret from Daraja
            shortcode: Business shortcode (Paybill or Till number)
            passkey: Lipa Na M-Pesa Online Passkey
            callback_url: URL to receive payment notifications
            environment: 'sandbox' or 'production'
        """
        self.consumer_key = consumer_key
        self.consumer_secret = consumer_secret
        self.shortcode = shortcode
        self.passkey = passkey
        self.callback_url = callback_url
        
        # Set API endpoints based on environment
        if environment == 'sandbox':
            self.auth_url = 'https://sandbox.safaricom.co.ke/oauth/v1/generate?grant_type=client_credentials'
            self.stk_push_url = 'https://sandbox.safaricom.co.ke/mpesa/stkpush/v1/processrequest'
        else:
            self.auth_url = 'https://api.safaricom.co.ke/oauth/v1/generate?grant_type=client_credentials'
            self.stk_push_url = 'https://api.safaricom.co.ke/mpesa/stkpush/v1/processrequest'
    
    def get_access_token(self):
        """
        Generate OAuth access token for API authentication
        
        Returns:
            str: Access token or None if authentication fails
        """
        try:
            # Create base64 encoded credentials
            credentials = f"{self.consumer_key}:{self.consumer_secret}"
            encoded_credentials = base64.b64encode(credentials.encode()).decode()
            
            headers = {
                'Authorization': f'Basic {encoded_credentials}'
            }
            
            response = requests.get(self.auth_url, headers=headers)
            response.raise_for_status()
            
            result = response.json()
            access_token = result.get('access_token')
            
            if access_token:
                print("✓ Access token obtained successfully")
                return access_token
            else:
                print("✗ Failed to get access token")
                return None
                
        except requests.exceptions.RequestException as e:
            print(f"✗ Authentication error: {e}")
            return None
    
    def generate_password(self, timestamp):
        """
        Generate password for STK Push request
        
        Args:
            timestamp: Timestamp in format YYYYMMDDHHmmss
            
        Returns:
            str: Base64 encoded password
        """
        password_str = f"{self.shortcode}{self.passkey}{timestamp}"
        encoded_password = base64.b64encode(password_str.encode()).decode()
        return encoded_password
    
    def initiate_stk_push(self, phone_number, amount, account_reference, 
                         transaction_desc="Payment"):
        """
        Initiate STK Push payment request
        
        Args:
            phone_number: Customer phone number (format: 254XXXXXXXXX)
            amount: Amount to charge (minimum 1 KES)
            account_reference: Account reference (e.g., invoice number)
            transaction_desc: Transaction description
            
        Returns:
            dict: API response or None if request fails
        """
        # Get access token
        access_token = self.get_access_token()
        if not access_token:
            return None
        
        # Generate timestamp
        timestamp = datetime.now().strftime('%Y%m%d%H%M%S')
        
        # Generate password
        password = self.generate_password(timestamp)
        
        # Prepare request headers
        headers = {
            'Authorization': f'Bearer {access_token}',
            'Content-Type': 'application/json'
        }
        
        # Prepare request payload
        payload = {
            'BusinessShortCode': self.shortcode,
            'Password': password,
            'Timestamp': timestamp,
            'TransactionType': 'CustomerPayBillOnline',
            'Amount': int(amount),
            'PartyA': phone_number,
            'PartyB': self.shortcode,
            'PhoneNumber': phone_number,
            'CallBackURL': self.callback_url,
            'AccountReference': account_reference,
            'TransactionDesc': transaction_desc
        }
        
        try:
            print(f"\nInitiating STK Push...")
            print(f"Phone: {phone_number}")
            print(f"Amount: KES {amount}")
            print(f"Reference: {account_reference}")
            
            response = requests.post(
                self.stk_push_url,
                json=payload,
                headers=headers,
                timeout=30
            )
            
            result = response.json()
            
            # Check response
            if response.status_code == 200 and result.get('ResponseCode') == '0':
                print(f"\n✓ STK Push sent successfully!")
                print(f"CheckoutRequestID: {result.get('CheckoutRequestID')}")
                print(f"MerchantRequestID: {result.get('MerchantRequestID')}")
                print(f"Response: {result.get('CustomerMessage')}")
                return result
            else:
                print(f"\n✗ STK Push failed!")
                print(f"Error Code: {result.get('errorCode', 'N/A')}")
                print(f"Error Message: {result.get('errorMessage', result.get('ResponseDescription', 'Unknown error'))}")
                return result
                
        except requests.exceptions.RequestException as e:
            print(f"\n✗ Request error: {e}")
            return None


def main():
    """
    Main function - Configure your credentials and test the STK Push
    """
    
    print("=" * 60)
    print("M-PESA STK PUSH - LIPA NA M-PESA ONLINE")
    print("=" * 60)
    
    # ========================================================================
    # CONFIGURATION - Replace with your actual credentials
    # ========================================================================
    
    # Get these from Daraja Portal: https://developer.safaricom.co.ke/
    CONSUMER_KEY = 'Kdok4PpcVNG4pf7aCwHdFe3X7lo07kXY5xsCE2xc0vgMXLV1'
    CONSUMER_SECRET = 'IsghzotYBLu8tbVsy3Zp7rXGMFajIg9hETS3lBcaqt4KGyAf2DU5IKxAu3OFF7Pr'
    
    # Business Shortcode (Paybill or Till Number)
    BUSINESS_SHORTCODE = '174379'  # Sandbox shortcode
    
    # Lipa Na M-Pesa Online Passkey
    PASSKEY = 'bfb279f9aa9bdbcf158e97dd71a467cd2e0c893059b10f78e6b72ada1ed2c919'  # Sandbox passkey
    
    # Callback URL - Must be publicly accessible (use ngrok for testing)
    CALLBACK_URL = 'https://your-domain.com/callback'
    
    # Environment: 'sandbox' or 'production'
    ENVIRONMENT = 'sandbox'
    
    # ========================================================================
    # PAYMENT DETAILS
    # ========================================================================
    
    # Phone number in format 254XXXXXXXXX (Kenya format)
    PHONE_NUMBER = '254759626677'  # Replace with actual phone number
    
    # Amount in KES (minimum 1)
    AMOUNT = 1
    
    # Account reference (e.g., invoice number, order ID)
    ACCOUNT_REFERENCE = 'INV-001'
    
    # Transaction description
    TRANSACTION_DESC = 'Payment for goods'
    
    # ========================================================================
    # INITIATE STK PUSH
    # ========================================================================
    
    # Initialize STK Push
    mpesa = MpesaSTKPush(
        consumer_key=CONSUMER_KEY,
        consumer_secret=CONSUMER_SECRET,
        shortcode=BUSINESS_SHORTCODE,
        passkey=PASSKEY,
        callback_url=CALLBACK_URL,
        environment=ENVIRONMENT
    )
    
    # Send STK Push
    response = mpesa.initiate_stk_push(
        phone_number=PHONE_NUMBER,
        amount=AMOUNT,
        account_reference=ACCOUNT_REFERENCE,
        transaction_desc=TRANSACTION_DESC
    )
    
    # Display full response
    if response:
        print("\n" + "=" * 60)
        print("FULL API RESPONSE:")
        print("=" * 60)
        print(json.dumps(response, indent=2))
    
    print("\n" + "=" * 60)
    print("NOTES:")
    print("=" * 60)
    print("1. For sandbox testing, use the test credentials provided")
    print("2. For production, get credentials from Daraja Portal")
    print("3. Phone number must be in format 254XXXXXXXXX")
    print("4. Callback URL must be publicly accessible")
    print("5. Use ngrok or similar service for local testing")
    print("=" * 60)


if __name__ == '__main__':
    main()