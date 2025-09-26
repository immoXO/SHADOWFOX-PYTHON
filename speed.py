# calculating the speed 
distance_m = 490
time_min = 7

# convert minutes to seconds
time_s = time_min * 60   # 7 * 60 = 420

#compute speed in m/s
speed_m_s = distance_m / time_s  # 490 / 420 = 1.1666...

# print speed_m_s
print("Speed (m/s) without decimal point:", int(speed_m_s))
