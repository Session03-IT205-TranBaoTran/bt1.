print('---EMERGENCY TRIAGE SYSTEM---');
heart_rate = int(input('Enter patient is heart rate (bmp): '));

if heart_rate > 120:
    print('Priority: RED - Critical condition! Immediate action required');
elif heart_rate > 100:
    print('Priority: YELLOW - Abnormal. Monitor closely');
elif heart_rate < 60:
    print('Priority: BLUE - Bradycardia. Require ultrasound');
else:
    print('Priority: GREEN -  Ổn định, chờ theo thứ tự');

print('Triage process complete');
