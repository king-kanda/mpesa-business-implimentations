import base64
import json
import requests
from datetime import datetime


class MpesaAuthorization:

    def __init__(self):
        super().__init__()
        
    @staticmethod
    def generate_access_token():
        consumer_key = "yourConsumerKey"
        consumer_secret = "yourConsumerSecret"

        #sandbox
        url = "https://sandbox.safaricom.co.ke/oauth/v1/generate?grant_type=client_credentials"
        # #live
        # url = "https://api.safaricom.co.ke/oauth/v1/generate?grant_type=client_credentials"

        try:

            encoded_credentials = base64.b64encode(
                f"{consumer_key}:{consumer_secret}".encode()).decode()

            headers = {
                "Authorization": f"Basic {encoded_credentials}",
                "Content-Type": "application/json"
            }

            # Send the request and parse the response
            response = requests.get(url, headers=headers).json()

            # Check for errors and return the access token
            if "access_token" in response:
                return response["access_token"]
            else:
                raise Exception("Failed to get access token: " +
                                response["error_description"])
        except Exception as e:
            raise Exception("Failed to get access token: " + str(e))

    @staticmethod
    def _get_timestamp():
        now = datetime.now()
        timestamp = now.strftime("%Y%m%d%H%M%S")
        return timestamp

    @staticmethod
    def generate_password(business_short_code, passkey):
        timestamp = MpesaAuthorization._get_timestamp()
        data_to_encode = business_short_code + passkey + timestamp
        encoded_string = base64.b64encode(
            data_to_encode.encode()).decode("utf-8")
        return encoded_string
