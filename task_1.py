minutes_sum = 0
time = '1h 45m,360s,25m,30m 120s,2h 60s'
for t in time.split(','):
    for i in t.split():
        if 'h' in i:
            minutes_sum += int(i.replace('h', ''))*60
        elif 'm' in i:
            minutes_sum += int(i.replace('m', ''))
        else:
            minutes_sum += int(i.replace('s', ''))/60
print(minutes_sum)