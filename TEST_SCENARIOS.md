# Test Scenarios Documentation

This document outlines the test scenarios for the Customer Support Chatbot to ensure all functionality works as expected.

## Test Credentials

| Email | PIN | Customer Name |
|-------|-----|---------------|
| donaldgarcia@example.net | 7912 | Donald Garcia |
| michellejames@example.com | 1520 | Michelle James |
| laurahenderson@example.org | 1488 | Laura Henderson |
| spenceamanda@example.org | 2535 | Spence Amanda |
| glee@example.net | 4582 | Glee |
| williamsthomas@example.net | 4811 | Williams Thomas |
| justin78@example.net | 9279 | Justin |
| jason31@example.com | 1434 | Jason |
| samuel81@example.com | 4257 | Samuel |
| williamleon@example.net | 9928 | William Leon |

## Test Scenarios

### 1. Authentication Tests

#### 1.1 Valid Login
**Steps:**
1. Open the chatbot application
2. Enter email: `donaldgarcia@example.net`
3. Enter PIN: `7912`
4. Click "Login"

**Expected Result:**
- ✅ Authentication successful message displayed
- ✅ Chat interface becomes visible
- ✅ Login form is hidden
- ✅ User can now send messages

#### 1.2 Invalid Email Format
**Steps:**
1. Enter invalid email: `invalid-email`
2. Enter PIN: `7912`
3. Click "Login"

**Expected Result:**
- ✅ Error message: "Please enter a valid email address (e.g., yourname@example.com)."
- ✅ Login form remains visible
- ✅ Chat interface remains hidden

#### 1.3 Invalid PIN Format
**Steps:**
1. Enter email: `donaldgarcia@example.net`
2. Enter invalid PIN: `123` (less than 4 digits)
3. Click "Login"

**Expected Result:**
- ✅ Error message: "PIN must be exactly 4 digits. Please check and try again."
- ✅ Login form remains visible

#### 1.4 Invalid Credentials
**Steps:**
1. Enter email: `donaldgarcia@example.net`
2. Enter wrong PIN: `9999`
3. Click "Login"

**Expected Result:**
- ✅ Error message: "The email or PIN you entered is incorrect. Please check your credentials and try again."
- ✅ Login form remains visible

#### 1.5 Empty Fields
**Steps:**
1. Leave email and PIN empty
2. Click "Login"

**Expected Result:**
- ✅ Error message: "Please enter both your email address and PIN to continue."

#### 1.6 Logout
**Steps:**
1. Login successfully
2. Click "Logout"

**Expected Result:**
- ✅ User is logged out
- ✅ Login form becomes visible again
- ✅ Chat interface is hidden
- ✅ Chat history is cleared

### 2. Product Search Tests

#### 2.1 List All Products
**Steps:**
1. Login successfully
2. Send message: "Show me available products"
3. Or: "List products"

**Expected Result:**
- ✅ Bot responds with list of available products
- ✅ Products include SKU, name, price, and availability
- ✅ Response is formatted clearly

#### 2.2 Search Products by Keyword
**Steps:**
1. Login successfully
2. Send message: "Search for monitors"
3. Or: "Find printers"

**Expected Result:**
- ✅ Bot responds with products matching the search term
- ✅ Results are relevant to the query
- ✅ Product details are displayed

#### 2.3 Get Product by SKU
**Steps:**
1. Login successfully
2. Send message: "What is MON-0054?"
3. Or: "Show me details for PRT-0012"

**Expected Result:**
- ✅ Bot responds with detailed product information
- ✅ Includes SKU, name, description, price, stock
- ✅ Information is accurate

#### 2.4 Product Search Without Login
**Steps:**
1. Do NOT login
2. Try to send message: "Show me monitors"

**Expected Result:**
- ✅ Bot responds: "Please login first using your email and PIN to start chatting."
- ✅ User is prompted to login

### 3. Order Management Tests

#### 3.1 List Customer Orders
**Steps:**
1. Login with: `donaldgarcia@example.net` / `7912`
2. Send message: "Show my orders"
3. Or: "What are my orders?"

**Expected Result:**
- ✅ Bot responds with list of orders for the authenticated customer
- ✅ Orders include order ID, status, date, total
- ✅ Only shows orders for the logged-in customer

#### 3.2 Get Order Details
**Steps:**
1. Login successfully
2. First get order list (from test 3.1)
3. Send message: "Show me order [order-id]" (use actual order ID from previous response)

**Expected Result:**
- ✅ Bot responds with detailed order information
- ✅ Includes order items, quantities, prices
- ✅ Shows order status and payment information

#### 3.3 Order Status Query
**Steps:**
1. Login successfully
2. Send message: "What's the status of my orders?"
3. Or: "Show me pending orders"

**Expected Result:**
- ✅ Bot responds with orders filtered by status (if applicable)
- ✅ Or shows all orders with their statuses

#### 3.4 Orders Without Authentication
**Steps:**
1. Do NOT login
2. Try to send: "Show my orders"

**Expected Result:**
- ✅ Bot responds: "Please authenticate first to view your orders. Use your email and PIN to login."

### 4. Multi-Turn Conversation Tests

#### 4.1 Product Follow-up Questions
**Steps:**
1. Login successfully
2. Send: "Show me monitors"
3. Send: "What's the price of the first one?"
4. Send: "Is it in stock?"

**Expected Result:**
- ✅ Bot maintains conversation context
- ✅ Follow-up questions are answered appropriately
- ✅ Responses are coherent and relevant

#### 4.2 Switching Topics
**Steps:**
1. Login successfully
2. Send: "Show me printers"
3. Send: "Now show my orders"
4. Send: "What about monitors?"

**Expected Result:**
- ✅ Bot handles topic switches smoothly
- ✅ Each query is processed correctly
- ✅ No confusion between different request types

#### 4.3 Conversation History
**Steps:**
1. Login successfully
2. Send multiple messages in sequence
3. Verify chat history is maintained

**Expected Result:**
- ✅ All messages and responses are visible in chat history
- ✅ History persists during the session
- ✅ History is cleared on logout

### 5. Error Handling Tests

#### 5.1 Network Timeout Simulation
**Note:** This may require network conditions that cause timeouts

**Expected Result:**
- ✅ User-friendly error message displayed
- ✅ No technical error details exposed
- ✅ User is prompted to try again

#### 5.2 Invalid Product SKU
**Steps:**
1. Login successfully
2. Send: "Show me product XXX-9999" (non-existent SKU)

**Expected Result:**
- ✅ Bot handles error gracefully
- ✅ Informs user that product was not found
- ✅ Suggests alternative actions

#### 5.3 Empty Messages
**Steps:**
1. Login successfully
2. Send empty message or just spaces

**Expected Result:**
- ✅ Message is ignored
- ✅ No error displayed
- ✅ Chat history unchanged

### 6. Edge Cases

#### 6.1 Very Long Messages
**Steps:**
1. Login successfully
2. Send a very long message (500+ characters)

**Expected Result:**
- ✅ Bot processes the message
- ✅ Response is generated (may be truncated if needed)
- ✅ No errors occur

#### 6.2 Special Characters
**Steps:**
1. Login successfully
2. Send: "Show me products with 'special' characters & symbols!"

**Expected Result:**
- ✅ Bot handles special characters correctly
- ✅ Query is processed without errors

#### 6.3 Multiple Rapid Messages
**Steps:**
1. Login successfully
2. Send multiple messages quickly in succession

**Expected Result:**
- ✅ All messages are processed
- ✅ Responses are generated for each
- ✅ No race conditions or errors

## Test Execution Checklist

Before deployment, verify:

- [ ] All authentication scenarios work
- [ ] Product search returns accurate results
- [ ] Order lookup works for authenticated users
- [ ] Multi-turn conversations maintain context
- [ ] Error messages are user-friendly
- [ ] Logout clears session properly
- [ ] All test credentials work
- [ ] UI is responsive and clear
- [ ] No technical errors are exposed to users

## Notes

- Test with different browsers if possible
- Verify on both local and deployed environments
- Test with slow network conditions if available
- Document any issues found during testing

