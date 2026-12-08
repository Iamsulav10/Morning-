from datetime import datetime
from zoneinfo import ZoneInfo

now = datetime.now(ZoneInfo("Asia/Kathmandu"))

message = "Good morninggg! Have a beautiful day ahead ❤️"

print("Nepal time:", now)
print("Message:", message)
print("Scheduler is working!")
