#!/usr/bin/env python3
"""
M-Pesa B2C Payment Script
Complete working example with your credentials
"""

import requests
import base64
import json
from datetime import datetime


def get_access_token(consumer_key, consumer_secret, environment='sandbox'):
    """
    Step 1: Get access token from M-Pesa API
    """
    print("=" * 60)
    print("STEP 1: Getting Access Token...")
    print("=" * 60)
    
    # Set auth URL based on environment
    if environment == 'sandbox':
        auth_url = 'https://sandbox.safaricom.co.ke/oauth/v1/generate?grant_type=client_credentials'
    else:
        auth_url = 'https://api.safaricom.co.ke/oauth/v1/generate?grant_type=client_credentials'
    
    try:
        # Create base64 encoded credentials
        credentials = f"{consumer_key}:{consumer_secret}"
        encoded_credentials = base64.b64encode(credentials.encode()).decode()
        
        print(f"Consumer Key: {consumer_key}")
        print(f"Consumer Secret: {consumer_secret[:10]}...")
        print(f"Encoded Credentials: {encoded_credentials[:50]}...")
        
        # Make request
        headers = {
            'Authorization': f'Basic {encoded_credentials}'
        }
        
        print(f"\nRequesting: {auth_url}")
        response = requests.get(auth_url, headers=headers)
        
        print(f"Status Code: {response.status_code}")
        
        # Parse response
        result = response.json()
        print(f"Response: {json.dumps(result, indent=2)}")
        
        if response.status_code == 200 and 'access_token' in result:
            access_token = result['access_token']
            expires_in = int(result.get('expires_in', 3599))
            
            print(f"\n✓ SUCCESS! Access Token obtained")
            print(f"Token: {access_token[:50]}...")
            print(f"Expires in: {expires_in} seconds ({expires_in/60:.1f} minutes)")
            
            return access_token
        else:
            print(f"\n✗ FAILED to get access token")
            print(f"Error: {result}")
            return None
            
    except Exception as e:
        print(f"\n✗ ERROR: {e}")
        return None


def send_b2c_payment(access_token, initiator_name, security_credential, 
                     shortcode, phone_number, amount, command_id,
                     remarks, occasion, queue_timeout_url, result_url,
                     environment='sandbox'):
    """
    Step 2: Send B2C payment request
    """
    print("\n" + "=" * 60)
    print("STEP 2: Sending B2C Payment Request...")
    print("=" * 60)
    
    # Set B2C URL based on environment
    if environment == 'sandbox':
        b2c_url = 'https://sandbox.safaricom.co.ke/mpesa/b2c/v1/paymentrequest'
    else:
        b2c_url = 'https://api.safaricom.co.ke/mpesa/b2c/v1/paymentrequest'
    
    try:
        # Prepare headers
        headers = {
            'Authorization': f'Bearer {access_token}',
            'Content-Type': 'application/json'
        }
        
        # Prepare payload
        payload = {
            'InitiatorName': initiator_name,
            'SecurityCredential': security_credential,
            'CommandID': command_id,
            'Amount': int(amount),
            'PartyA': shortcode,
            'PartyB': phone_number,
            'Remarks': remarks,
            'QueueTimeOutURL': queue_timeout_url,
            'ResultURL': result_url,
            'Occasion': occasion
        }
        
        print(f"Request URL: {b2c_url}")
        print(f"\nRequest Payload:")
        print(json.dumps(payload, indent=2))
        
        # Make request
        print(f"\nSending request...")
        response = requests.post(b2c_url, json=payload, headers=headers, timeout=30)
        
        print(f"Status Code: {response.status_code}")
        
        # Parse response
        result = response.json()
        print(f"\nResponse:")
        print(json.dumps(result, indent=2))
        
        # Check if successful
        if response.status_code == 200 and result.get('ResponseCode') == '0':
            print(f"\n✓ SUCCESS! B2C Payment request sent")
            print(f"ConversationID: {result.get('ConversationID')}")
            print(f"OriginatorConversationID: {result.get('OriginatorConversationID')}")
            print(f"Message: {result.get('ResponseDescription')}")
            return result
        else:
            print(f"\n✗ FAILED!")
            error_code = result.get('errorCode', result.get('ResponseCode', 'Unknown'))
            error_msg = result.get('errorMessage', result.get('ResponseDescription', 'Unknown error'))
            print(f"Error Code: {error_code}")
            print(f"Error Message: {error_msg}")
            return result
            
    except Exception as e:
        print(f"\n✗ ERROR: {e}")
        return None


def main():
    """
    Main function - Run the complete B2C flow
    """
    print("\n" + "=" * 60)
    print("M-PESA B2C PAYMENT SCRIPT")
    print("=" * 60)
    
    # ========================================================================
    # YOUR CREDENTIALS (Already filled in)
    # ========================================================================
    
    CONSUMER_KEY = 'Kdok4PpcVNG4pf7aCwHdFe3X7lo07kXY5xsCE2xc0vgMXLV1'
    CONSUMER_SECRET = 'IsghzotYBLu8tbVsy3Zp7rXGMFajIg9hETS3lBcaqt4KGyAf2DU5IKxAu3OFF7Pr'
    
    # Sandbox B2C credentials
    INITIATOR_NAME = 'testapi'
    SECURITY_CREDENTIAL = 'Safaricom999!*!'
    BUSINESS_SHORTCODE = '600980'
    
    # Callback URLs (can be dummy for testing)
    QUEUE_TIMEOUT_URL = 'https://mydomain.com/b2c/queue'
    RESULT_URL = 'https://mydomain.com/b2c/result'
    
    ENVIRONMENT = 'sandbox'
    
    # ========================================================================
    # PAYMENT DETAILS - CHANGE THESE!
    # ========================================================================
    
    # ⚠️ IMPORTANT: Change this to YOUR phone number!
    PHONE_NUMBER = '254759626677'  # Format: 254XXXXXXXXX
    
    # Amount (minimum 10 KES for B2C)
    AMOUNT = 10
    
    # Command ID options: BusinessPayment, SalaryPayment, PromotionPayment
    COMMAND_ID = 'BusinessPayment'
    
    # Additional details
    REMARKS = 'Test B2C payment'
    OCCASION = 'Testing'
    
    # ========================================================================
    # RUN THE PAYMENT FLOW
    # ========================================================================
    
    print(f"\nPayment Details:")
    print(f"  Recipient: {PHONE_NUMBER}")
    print(f"  Amount: KES {AMOUNT}")
    print(f"  Type: {COMMAND_ID}")
    print(f"  Remarks: {REMARKS}")
    
    # Step 1: Get access token
    access_token = get_access_token(CONSUMER_KEY, CONSUMER_SECRET, ENVIRONMENT)
    
    if not access_token:
        print("\n" + "=" * 60)
        print("❌ FAILED: Could not get access token")
        print("=" * 60)
        print("\nPossible reasons:")
        print("1. Wrong consumer key or secret")
        print("2. App not active in Daraja portal")
        print("3. Network issues")
        print("\nPlease check your credentials and try again.")
        return
    
    # Step 2: Send B2C payment
    result = send_b2c_payment(
        access_token=access_token,
        initiator_name=INITIATOR_NAME,
        security_credential=SECURITY_CREDENTIAL,
        shortcode=BUSINESS_SHORTCODE,
        phone_number=PHONE_NUMBER,
        amount=AMOUNT,
        command_id=COMMAND_ID,
        remarks=REMARKS,
        occasion=OCCASION,
        queue_timeout_url=QUEUE_TIMEOUT_URL,
        result_url=RESULT_URL,
        environment=ENVIRONMENT
    )
    
    # Final summary
    print("\n" + "=" * 60)
    print("FINAL SUMMARY")
    print("=" * 60)
    
    if result and result.get('ResponseCode') == '0':
        print("✓ Payment request submitted successfully!")
        print("\nWhat happens next:")
        print("1. Customer will receive M-Pesa payment on their phone")
        print("2. Transaction results will be sent to your ResultURL")
        print("3. Check your M-Pesa business account for balance deduction")
    else:
        print("✗ Payment request failed")
        print("\nCommon issues:")
        print("1. Insufficient balance in business account")
        print("2. Invalid phone number format (must be 254XXXXXXXXX)")
        print("3. Amount less than minimum (10 KES)")
        print("4. Business shortcode not B2C enabled")
    
    print("=" * 60)


if __name__ == '__main__':
    main()