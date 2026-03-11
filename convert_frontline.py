from PIL import Image
import os

input_path = r'C:\Users\Admin\.gemini\antigravity\brain\125877c2-fabd-4574-a3f4-05f1769e4a30\frontline_teams_meeting_1773136580627.png'
output_path = r'c:\Users\Admin\Desktop\meeing app like microsoft team\assets\frontline-meeting.webp'

with Image.open(input_path) as img:
    img.save(output_path, 'WEBP', quality=85)

print(f"Successfully saved to {output_path}")
print(f"File size: {os.path.getsize(output_path) // 1024} KB")
