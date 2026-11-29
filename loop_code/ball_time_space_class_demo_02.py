import pymel.core as pm

fr_ground = 0.2  # ground friction
fr_air = 0.1  
rest_y = 0.0001  # rest position
pos = 12.0  # starting position 
time_interval = 11  # time between each bounce 

# --- X-Axis Motion Parameters ---
start_x = 0.0
end_x = 10.0  # Total distance the ball travels forward on the X-axis

# --- Grab currently selected object in Maya ---
selected_objects = pm.selected()
if not selected_objects:
    raise RuntimeError("Please select your bouncing ball object in the Maya viewport first!")
ball_geo = selected_objects[0]

pos_list = [pos]  # empty list to start with, list height points after each bounce
time_list = []  # list the time for each bounce
curr_time = 1  # starting at frame 1 
time_list.append(1)  # set key frame
curr_time += time_interval  # update time 

"""For the number of keyframe position entries"""
while pos >= rest_y:  # the moment the height is lower than 0 it stops
    pos_list.append(0.0)  # lowest point of bounce
    pos *= (1 - fr_ground)  # energy decay
    if pos > rest_y:  # record high point, ignore lower than 0
        pos_list.append(pos)

pos_list.append(0.0)  # object at rest
print(f"Total positions: {len(pos_list)}")

"""Timing for each ball bounce"""
for i in range(1, len(pos_list)):
    if (i % 2) != 0:  # skip odd numbers on iterations = should simulate every 2 frames
        continue
    # minimum position and ball is rising
    curr_time = round(curr_time)
    time_list.append(curr_time)
    time_interval *= (1 - fr_air)  # decay
    curr_time += time_interval
    # maximum position and ball is falling
    curr_time = round(curr_time)
    time_list.append(curr_time)
    curr_time += time_interval 

print(f"Total times: {len(time_list)}")

# Safety check to match list lengths
total_keys = min(len(pos_list), len(time_list))

"""Set keys for both Y (height) and X (forward movement)"""
for i in range(0, total_keys):
    pm.currentTime(time_list[i])
    
    # Calculate linear progress (from 0.0 to 1.0) based on current key index
    progress = i / float(total_keys - 1) if total_keys > 1 else 1.0
    current_x = start_x + (end_x - start_x) * progress
    
    # Set values and keys for both attributes
    ball_geo.ty.set(pos_list[i])
    ball_geo.tx.set(current_x)
    
    pm.setKeyframe(ball_geo.ty)  # set height key
    pm.setKeyframe(ball_geo.tx)  # set forward movement key