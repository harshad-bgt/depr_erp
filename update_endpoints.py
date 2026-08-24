import os
import re
import json

replacements = {
    r"GET\s+/student/face-challenge": "POST /api/v1/student/face-verification/challenge",
    r"POST\s+/student/verify-face": "POST /api/v1/student/face-verification/verify",
    r"POST\s+/student/attendance": "POST /api/v1/student/attendance/mark",
    r"GET\s+/auth/me": "GET /api/v1/mobile/me",
    r"POST\s+/faculty/session/start": "POST /api/v1/faculty/attendance-sessions",
    r"GET\s+/faculty/session/active": "GET /api/v1/faculty/attendance-sessions/{session_id}",
    r"POST\s+/faculty/session/refresh-qr/?(?:\{session_id\})?": "GET /api/v1/faculty/attendance-sessions/{session_id}/qr",
    r"GET\s+/faculty/session/live-attendance/?(?:\{session_id\})?": "GET /api/v1/faculty/attendance-sessions/{session_id}/live",
    r"POST\s+/faculty/session/end/?(?:\{session_id\})?": "POST /api/v1/faculty/attendance-sessions/{session_id}/end",
    
    # Simple path replacements (for JSON keys, etc.)
    r"/student/face-challenge": "/student/face-verification/challenge",
    r"/student/verify-face": "/student/face-verification/verify",
    r"/student/attendance": "/student/attendance/mark",
    r"/auth/me": "/mobile/me",
    r"/faculty/session/start": "/faculty/attendance-sessions",
    r"/faculty/session/active": "/faculty/attendance-sessions/{session_id}",
    r"/faculty/session/refresh-qr": "/faculty/attendance-sessions/{session_id}/qr",
    r"/faculty/session/live-attendance": "/faculty/attendance-sessions/{session_id}/live",
    r"/faculty/session/end": "/faculty/attendance-sessions/{session_id}/end"
}

directories = [
    r"E:\DEV\SecureAttend\backend",
    r"E:\DEV\SecureAttend\apk_build"
]

files_changed = 0

for d in directories:
    for root, _, files in os.walk(d):
        for file in files:
            if file.endswith(".md") or file.endswith(".json"):
                filepath = os.path.join(root, file)
                
                try:
                    with open(filepath, 'r', encoding='utf-8') as f:
                        content = f.read()
                        
                    new_content = content
                    for pattern, replacement in replacements.items():
                        new_content = re.sub(pattern, replacement, new_content)
                        
                    if new_content != content:
                        with open(filepath, 'w', encoding='utf-8') as f:
                            f.write(new_content)
                        print(f"Updated: {filepath}")
                        files_changed += 1
                except Exception as e:
                    print(f"Error processing {filepath}: {e}")

print(f"Total files updated: {files_changed}")
