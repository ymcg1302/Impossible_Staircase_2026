
fr_ground = 0.2 # ground friction
fr_air = 0.1 
rest_y = 0.0001 # rest position
pos = 12.0 # starting position 
time_interval = 11 # time between each bounce 
pos_list = [pos] # empty list to start with, list height points after each bounce
time_list = [] # list the time for each bounce
curr_time = 1 # starting at frame 1 
time_list.append(1) # set key frame
curr_time += time_interval # update time 

"""For the number of keyframe position entries"""
while pos >= rest_y: # the moment the height is lower than 0 it stops
    pos_list.append(0.0) # lowest point of bounce
    pos *= (1 - fr_ground) # energy decay
    if pos > rest_y: # record high point, ignore lower than 0
        pos_list.append(pos)

pos_list.append(0.0) # object at rest
print(len(pos_list))

   
"""Timing for each ball bounce"""
ro = range (0, 53)
for i in range (1, len(pos_list)):
    if (i % 2) != 0: # skip odd numbers on interations = should simulate every 2 frames
        continue
    # minimum position and ball is rising
    curr_time = round(curr_time)
    time_list.append(curr_time)
    time_interval *= (1 - fr_air) # decay
    curr_time += time_interval
    # maximum position and ball is falling
    curr_time = round(curr_time)
    time_list.append(curr_time)
    curr_time += time_interval 

print(len(time_list))

for i in range (0, len(pos_list)):
    pm.currentTime(time_list[i])
    ball_geo.ty.set(pos_list[i])
    pm.setKeyframe(ball_geo.ty) # set key
    
        
   
