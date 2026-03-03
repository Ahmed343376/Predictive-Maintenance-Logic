def analyze_machine(machine_id, temp, hours):
    # منطق تنبؤي بسيط بناءً على معايير هندسية
    if temp > 85:
        return "CRITICAL: Overheating detected. Stop Machine!"
    elif hours > 500:
        return "WARNING: Maintenance cycle reached."
    else:
        return "Status: Optimal"

# اختبار النظام على ماكينات المصنع
test_machines = [
    {"ID": "CNC-Laser-01", "Temp": 72, "Hours": 150},
    {"ID": "Marble-Cutter-02", "Temp": 89, "Hours": 400},
    {"ID": "Polishing-03", "Temp": 75, "Hours": 550}
]

for m in test_machines:
    print(f"Machine {m['ID']}: {analyze_machine(m['ID'], m['Temp'], m['Hours'])}")
