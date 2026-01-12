# Complete Sandbox Credentials List:
## 1. STK Push - Paybill (C2B Payment)
CONSUMER_KEY = 'Kdok4PpcVNG4pf7aCwHdFe3X7lo07kXY5xsCE2xc0vgMXLV1'
CONSUMER_SECRET = 'IsghzotYBLu8tbVsy3Zp7rXGMFajIg9hETS3lBcaqt4KGyAf2DU5IKxAu3OFF7Pr'
BUSINESS_SHORTCODE = '174379'
PASSKEY = 'bfb279f9aa9bdbcf158e97dd71a467cd2e0c893059b10f78e6b72ada1ed2c919'
TRANSACTION_TYPE = 'CustomerPayBillOnline'
## 2. STK Push - Till (C2B Payment)
CONSUMER_KEY = 'Kdok4PpcVNG4pf7aCwHdFe3X7lo07kXY5xsCE2xc0vgMXLV1'
CONSUMER_SECRET = 'IsghzotYBLu8tbVsy3Zp7rXGMFajIg9hETS3lBcaqt4KGyAf2DU5IKxAu3OFF7Pr'
BUSINESS_SHORTCODE = '174379'  # Same shortcode
PASSKEY = 'bfb279f9aa9bdbcf158e97dd71a467cd2e0c893059b10f78e6b72ada1ed2c919'
TRANSACTION_TYPE = 'CustomerBuyGoodsOnline'  # ← Only difference!
## 3. Query STK Status
CONSUMER_KEY = 'Kdok4PpcVNG4pf7aCwHdFe3X7lo07kXY5xsCE2xc0vgMXLV1'
CONSUMER_SECRET = 'IsghzotYBLu8tbVsy3Zp7rXGMFajIg9hETS3lBcaqt4KGyAf2DU5IKxAu3OFF7Pr'
BUSINESS_SHORTCODE = '174379'
PASSKEY = 'bfb279f9aa9bdbcf158e97dd71a467cd2e0c893059b10f78e6b72ada1ed2c919'
# Need: CheckoutRequestID from STK Push response
4. B2C Payment
CONSUMER_KEY = 'Kdok4PpcVNG4pf7aCwHdFe3X7lo07kXY5xsCE2xc0vgMXLV1'
CONSUMER_SECRET = 'IsghzotYBLu8tbVsy3Zp7rXGMFajIg9hETS3lBcaqt4KGyAf2DU5IKxAu3OFF7Pr'
BUSINESS_SHORTCODE = '600980'  # ← Different from STK Push!
INITIATOR_NAME = 'testapi'
SECURITY_CREDENTIAL = 'Safaricom999!*!'
COMMAND_ID = 'BusinessPayment'  # or SalaryPayment, PromotionPayment
5. B2C Refund
CONSUMER_KEY = 'Kdok4PpcVNG4pf7aCwHdFe3X7lo07kXY5xsCE2xc0vgMXLV1'
CONSUMER_SECRET = 'IsghzotYBLu8tbVsy3Zp7rXGMFajIg9hETS3lBcaqt4KGyAf2DU5IKxAu3OFF7Pr'
BUSINESS_SHORTCODE = '600980'
INITIATOR_NAME = 'testapi'
SECURITY_CREDENTIAL = 'Safaricom999!*!'
COMMAND_ID = 'BusinessPayment'
# Remarks auto-generated if not provided
6. B2B Pay Bill (Business to Business)
CONSUMER_KEY = 'Kdok4PpcVNG4pf7aCwHdFe3X7lo07kXY5xsCE2xc0vgMXLV1'
CONSUMER_SECRET = 'IsghzotYBLu8tbVsy3Zp7rXGMFajIg9hETS3lBcaqt4KGyAf2DU5IKxAu3OFF7Pr'
BUSINESS_SHORTCODE = '600980'  # Sender (PartyA)
RECEIVER_SHORTCODE = '600000'  # Receiver (PartyB)
INITIATOR_NAME = 'testapi'
SECURITY_CREDENTIAL = 'Safaricom999!*!'
COMMAND_ID = 'BusinessPayBill'
7. B2B Buy Goods (Business to Business Till)
CONSUMER_KEY = 'Kdok4PpcVNG4pf7aCwHdFe3X7lo07kXY5xsCE2xc0vgMXLV1'
CONSUMER_SECRET = 'IsghzotYBLu8tbVsy3Zp7rXGMFajIg9hETS3lBcaqt4KGyAf2DU5IKxAu3OFF7Pr'
BUSINESS_SHORTCODE = '600980'  # Sender (PartyA)
RECEIVER_TILL = '600000'  # Receiver Till (PartyB)
INITIATOR_NAME = 'testapi'
SECURITY_CREDENTIAL = 'Safaricom999!*!'
COMMAND_ID = 'BusinessBuyGoods'

Your Questions Answered:
Q1: STK Push - Paybill vs Till?
Answer: The STK Push you tested was Paybill (most common). Here's the difference:
FeaturePaybillTillTransactionTypeCustomerPayBillOnlineCustomerBuyGoodsOnlineUse CaseUtility bills, subscriptionsShop purchases, retailAccount ReferenceRequired (e.g., account number)OptionalEverything elseSame! Same shortcode, passkey, flow
They work almost identically - just change the TransactionType field!
Q2: B2C - Till vs Paybill?
Answer: B2C doesn't distinguish between Till and Paybill!

B2C is always business to personal phone number
It doesn't matter if your business uses a Paybill or Till
Same shortcode (600980) works for all B2C types
The money goes directly to the person's M-Pesa wallet


Key Differences Summary:
TransactionDirectionTill/Paybill Matter?STK PushCustomer → Business✅ YES (different TransactionType)B2CBusiness → Customer❌ NO (always to phone)B2BBusiness → Business✅ YES (PayBill vs BuyGoods)

If STK Push worked, what else will work?
✅ Query STK Status - Uses same credentials
✅ B2C Payment - Just needs different shortcode (600980)
✅ B2C Refund - Same as B2C Payment
✅ B2B - Needs both sender and receiver shortcodes
Bottom line: If STK Push is working with your Consumer Key/Secret, all other APIs will work too - you just need to use the right shortcode for each API type!
Want me to create test scripts for the other transaction types? 🚀Claude is AI and can make mistakes. Please double-check responses.