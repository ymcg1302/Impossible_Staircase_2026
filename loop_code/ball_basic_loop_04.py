import sys
import math
import pymel.core as pm  # import pyMel

# import scripts from current workspace
sys.path.append(pm.workspace(expandName='scripts'))


# create the ball geometry
ball_radius = 0.4  # smaller radius so the ball fits comfortably on each step
ball_geo = pm.polySphere(name='ball_geo', radius=ball_radius)[0]


time = 1  # staring time
time_interval = 8  # from starting height to the ground
ball_height = 12  # starting height of the ball
ground_height = 1  # ground height

bounce_arc = 1.5
current_x = 0.0
target_x = 0.0
current_z = 0.0
target_z = 0.0

# Grab and sort all locators numerically
locators = pm.ls('locator*', type='transform')
locators.sort(key=lambda loc: int(''.join(filter(str.isdigit, loc.name())) or 0))

# Going down (skipping every other step) + climbing back up (reversed, skipping every other step)
down_path = locators[:15:2]
up_path = locators[15:][::-2]
path_locators = down_path + up_path

def rise_fall_keys():
    '''set the keys for a rising and falling ball'''
    # set key as ball rises
    global time
    global time_interval
    global ball_height
    global ground_height
    global current_x
    global target_x
    global current_z
    global target_z

   # set key as ball rises (reaches peak halfway across X and Z)
    pm.currentTime(math.floor(time))  # move to correct frame
    mid_x = (current_x + target_x) / 2.0
    mid_z = (current_z + target_z) / 2.0
    ball_geo.tx.set(mid_x)
    ball_geo.ty.set(ball_height)  # position the ball
    ball_geo.tz.set(mid_z)
    pm.setKeyframe(ball_geo, attribute=['tx', 'ty', 'tz'])
    time += time_interval  # update the time interval

    # set keys as ball falls (lands on target X/Z at ground_height)
    pm.currentTime(math.floor(time))
    ball_geo.tx.set(target_x)
    ball_geo.ty.set(ground_height)
    ball_geo.tz.set(target_z)
    pm.setKeyframe(ball_geo, attribute=['tx', 'ty', 'tz'])

    # keep the tangents linear as the ball touches the floor
    pm.keyTangent(
    ball_geo,
    attribute=['translateX', 'translateY', 'translateZ'],
    t=(math.floor(time),),
    itt='linear',
    ott='linear'
    )

    time += time_interval  # update the time interval

start_pos = pm.xform(path_locators[0], query=True, worldSpace=True, translation=True)
pm.currentTime(math.floor(time))
ball_geo.tx.set(start_pos[0])
ball_geo.ty.set(start_pos[1] + ball_radius)
ball_geo.tz.set(start_pos[2])
pm.setKeyframe(ball_geo, attribute=['tx', 'ty', 'tz'])
time += time_interval

for i in range(len(path_locators) - 1):
    if time >= 240:
        break

    pos_a = pm.xform(path_locators[i], query=True, worldSpace=True, translation=True)
    pos_b = pm.xform(path_locators[i + 1], query=True, worldSpace=True, translation=True)

    current_x = pos_a[0]
    current_z = pos_a[2]
    target_x = pos_b[0]
    target_z = pos_b[2]

    ground_height = pos_b[1] + ball_radius
    ball_height = max(pos_a[1], pos_b[1]) + ball_radius + bounce_arc


    print(f"i={i}, time={time}, cur=({current_x:.2f}, {current_z:.2f}), tgt=({target_x:.2f}, {target_z:.2f}), peak={ball_height:.2f}, land={ground_height:.2f}")
    print(f"Current: {current_x:.2f}, {current_z:.2f}")
    print(f"Target : {target_x:.2f}, {target_z:.2f}")

rise_fall_keys()
