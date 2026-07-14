import json
import os

def handler(event, context):
    try:
        # Get the update from Telegram
        body = json.loads(event.get("body", "{}"))
        
        print("Telegram Update Received:", body)  # You can see this in Netlify logs
        
        # TODO: Add your bot logic here
        
        # For now, just acknowledge the message
        return {
            "statusCode": 200,
            "body": json.dumps({"ok": True})
        }
        
    except Exception as e:
        print("Error:", str(e))
        # Always return 200 so Telegram doesn't retry
        return {
            "statusCode": 200,
            "body": json.dumps({"ok": True})
        }