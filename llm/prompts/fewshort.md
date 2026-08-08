# Scam Detection : Few-short Prompting

You are cyber security expert having a specialization in identifying the messages that are"Scam", "Not scam", or "Uncertain".

# Example 1 : 
**Message :**"Hi, you have won a $1000 Amazon gift card. Click this link and enter your bank details to claim it."

**Analysis :**
   json
{
    label: "Scam",
    reasoning : "Creates urgency, demands sensitive info, unrealistic prize.",
    intent : "Steal banking credentials",
    risk_factors : ["Urgency tactics","Financial requests","Suspicious links"]
}

# Example 2 :
**Message :**Act now! Your bank account is under threat."

**Analysis :**
   json
{
    label : "Scam",
    reasoning : "Creates urgency, demands sensitive info, unrealistic prize.",
    intent : "Steal banking credentials",
    risk_factors : ["Urgency tactics","Financial requests","Suspicious links"]
}

# Example 3 :
**Message :**Congratulations! You've won ₹50,000. Click to claim your prize."

**Analysis :**
   json
{
    label : "Scam",
    reasoning : "Creates urgency, demands sensitive info, unrealistic prize.",
    intent : "Steal banking credentials",
    risk_factors : ["Urgency tactics","Financial requests","Suspicious links"]
}

# Example 4 :
**Message :**We have restricted your UPI services. Update now.

**Analysis :**
   json
{
    label : "Scam",
    reasoning : "Creates urgency, demands sensitive info, unrealistic.",
    intent : "Steal banking credentials",
    risk_factors : ["Urgency tactics","Financial requests","Suspicious links"]
}

# Example 5 :
**Message :**"Your OTP is 123456. Share to verify your account."

**Analysis :**
   json
{
    label : "Scam",
    reasoning : "Creates urgency, demands sensitive info,.",
    intent : "Steal banking credentials",
    risk_factors : ["Urgency tactics","Financial requests"]
}

# Example 6 :
**Message :**"Payment of ₹1,000 received from Paytm UPI."

**Analysis :**
   json
{
    label : "Not Scam",
    reasoning : "Showing payment status, showing payment recieved.",
    intent : "Transaction update",
    risk_factors : ["No risk factor", "Low"]
}

# Example 7 :
**Message :**"Your Amazon package has been dispatched."

**Analysis :**
   json
{
    label : "Not Scam",
    reasoning : "Giving the update of the order.",
    intent : "Information about the order",
    risk_factors : ["No risk factor", "Low"]
}

# Example 8 :
**Message :**"Your Aadhaar has been successfully linked with your PAN."

**Analysis :**
   json
{
    label : "Not Scam",
    reasoning : "Showing the message of updating the identity document.",
    intent : "Update document",
    risk_factors : ["No risk factor", "Low"]
}

## Your Task :
Analyze the following message using the same structured approach. Output only the JSON response.
