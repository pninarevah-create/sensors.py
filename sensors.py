import random

class NeuralisSensors:
    def __init__(self, user_id):
        self.user_id = user_id

    def read_focus_level(self):
        # סימולציה של ניתוח נקודות פנים וזרימת דם דרך המצלמה
        focus_score = random.randint(1, 100)
        print(f"[Neuralis Sensors] User {self.user_id} Focus Score: {focus_score}%")
        
        if focus_score > 75:
            return "Focus"
        return "Idle"

# בדיקה קצרה לחיישן
sensor_check = NeuralisSensors(user_id=101)
current_state = sensor_check.read_focus_level()
