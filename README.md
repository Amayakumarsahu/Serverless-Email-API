Serverless Email API:-
 A simple Serverless REST API built using AWS Lambda + API Gateway (via Serverless Offline) that allows sending emails using an external email provider.

Features:-
 Built with Python (AWS Lambda runtime)
 Uses Serverless Framework
 Fully working REST API endpoint
 Accepts JSON input: receiver_email, subject, body_text
 Sends emails using an email provider API (MailerSend)
 Includes complete error handling
 Supports local testing using serverless-offline
 Runs locally without AWS account

API Endpoint:-
 POST /dev/send-email

Request Body (JSON):-
 {
  "receiver_email": "example@example.com",
  "subject": "Hello!",
  "body_text": "This is a test email."
}

Success Response:-
 {
  "message": "Email sent successfully",
  "provider_response": "202 Accepted"
}
