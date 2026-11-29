import pymel.core as pm

# --- X-Axis Motion & Object Parameters ---
ball_name = "bouncing_ball"
start_x = 10
end_x = -10          # Total distance the ball travels forward on the X-axis
start_frame = 1
end_frame = 50        # Total duration in frames

# --- Step 1: Create the Ball ---
# Creates a polygon sphere in the scene
ball_geo = pm.polySphere(name=ball_name)[0]

# --- Step 2: Animate Forward Movement ---
# Set starting key at frame 1
pm.currentTime(start_frame)
ball_geo.tx.set(start_x)
pm.setKeyframe(ball_geo.tx)

# Set ending key at the final frame
pm.currentTime(end_frame)
ball_geo.tx.set(end_x)
pm.setKeyframe(ball_geo.tx)


fr_ground = 0.2 # ground friction
fr_air = 0.1 
rest_y = 0.0001 # rest position
ball_radius = 1.0 # to offset the dip below the grid
pos = 12.0 + ball_radius # starting position (factored with radius) 
time_interval = 11 # time between each bounce 
pos_list = [pos] # empty list to start with, list height points after each bounce
time_list = [] # list the time for each bounce
curr_time = 1 # starting at frame 1 
time_list.append(1) # set key frame
curr_time += time_interval # update time 

"""For the number of keyframe position entries"""
while (pos - ball_radius) >= rest_y: # the moment the height is lower than 0 it stops
    pos_list.append(ball_radius) # lowest point of bounce (offset by radius)
    raw_pos = pos - ball_radius
    raw_pos *= (1 - fr_ground) # energy decay
    pos = raw_pos + ball_radius # reassign decayed height back to pos
    if (pos - ball_radius) > rest_y: # record high point, ignore lower than 0
        pos_list.append(pos)

pos_list.append(ball_radius) # object at rest
print(len(pos_list))

   
"""Timing for each ball bounce"""
ro = range (0, 53)
for i in range (1, len(pos_list)):
    if (i % 2) != 0: # skip odd numbers on iterations = should simulate every 2 frames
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

# Safety check to prevent index out-of-bounds crash
total_keys = min(len(pos_list), len(time_list))

for i in range (0, total_keys):
    pm.currentTime(time_list[i])
    ball_geo.ty.set(pos_list[i])
    pm.setKeyframe(ball_geo.ty) # set key