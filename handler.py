import json
import requests

def send_email(event, context):
    print("LAMBDA STARTED")
    try:
        body = json.loads(event.get("body", "{}"))
        receiver = (body.get("receiver_email") or "").strip()
        subject = (body.get("subject") or "").strip()
        body_text = (body.get("body_text") or "").strip()

        missing = [k for k, v in {
            "receiver_email": receiver, "subject": subject, "body_text": body_text
        }.items() if not v]
        if missing:
            return {"statusCode": 400, "body": json.dumps({"message": f"Missing required fields: {', '.join(missing)}"})}

        url = "https://api.mailersend.com/v1/email"
        api_key = "mlsn.c5f2b20cec6e01d374fe734028cc3c55c216cedce8e5bf74fed9806dbe581d5d"

        payload = {
            "from": {"email": "no-reply@test-3m5jgro1jmzgdpyo.mlsender.net"},
            "to": [{"email": receiver}],
            "subject": subject,
            "text": body_text
        }
        headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "Accept": "application/json"
        }

        resp = requests.post(url, json=payload, headers=headers, timeout=20)
        print("STATUS:", resp.status_code)
        if resp.status_code in (200, 202):
            return {"statusCode": 200, "body": json.dumps({"message": "Email queued successfully", "provider_status": resp.status_code})}
        try:
            err = resp.json()
        except Exception:
            err = {"raw": resp.text}
        return {"statusCode": 502, "body": json.dumps({"message": "Provider rejected the request", "provider_status": resp.status_code, "error": err})}
    except requests.Timeout:
        return {"statusCode": 504, "body": json.dumps({"message": "Upstream timeout"})}
    except Exception as e:
        return {"statusCode": 500, "body": json.dumps({"message": "Internal error", "error": str(e)})}
