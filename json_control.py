import json
from datetime import datetime

def generate_payload(device, room, user):

    payload = {
        "command": "power_on",
        "device": device,
        "room": room,
        "requested_by": user,
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    return json.dumps(payload, indent=4)