import requests
from datetime import datetime
from app.core.mpesa.authorization import MpesaAuthorization


class ManageTransactions:

    def __init__(self):
        self.token = MpesaAuthorization.generate_access_token()
        self.timestamp = datetime.now().strftime('%Y%m%d%H%M%S')
        self.shortCode = "600999"  #sandbox -174379
        self.passkey = "YOUR_PASSKEY"
        self.stk_password = MpesaAuthorization.generate_password(
            self.shortCode, self.passkey)

    def sendStkPush(self):

        #choose one depending on you development environment
        #sandbox
        url = "https://sandbox.safaricom.co.ke/mpesa/stkpush/v1/processrequest"
        # #live
        # url = "https://api.safaricom.co.ke/mpesa/stkpush/v1/processrequest"

        headers = {
            'Authorization': 'Bearer ' + self.token,
            'Content-Type': 'application/json'
        }

        requestBody = {
            "BusinessShortCode": self.shortCode,
            "Password": self.stk_password,
            "Timestamp": self.timestamp,
            "TransactionType":
            "CustomerPayBillOnline",  #till "CustomerBuyGoodsOnline"
            "Amount": "10",
            "PartyA": "254708374149",
            "PartyB": self.shortCode,
            "PhoneNumber": "254708374149",
            "CallBackURL": "https://yourwebsite.co.ke/callbackurl",
            "AccountReference": "account",
            "TransactionDesc": "test"
        }

        try:
            response = requests.post(url, json=requestBody, headers=headers)
            print(response.json())
            return response.json()
        except Exception as e:
            print('Error:', str(e))
