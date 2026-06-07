def calc_minutes(timeline):
    timeline = timeline.replace(',', ' ').split()

    hours = 0
    min = 0
    sec = 0

    for t in timeline:
        time = t[-1]
        if 'h' in time:
            hours += int(t[:-1])
        elif 'm' in time:
            min += int(t[:-1])
        else:
            sec += int(t[:-1])
            
    return str(int(hours*60 + min + sec/60)) + ' - общее количество минут'

print(calc_minutes("1h 45m,360s,25m,30m 120s,2h 60s"))