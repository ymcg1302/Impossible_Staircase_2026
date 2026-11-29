import sys
import math
import pymel.core as pm  # import pyMel

# import scripts from current workspace
sys.path.append(pm.workspace(expandName='scripts'))


# create the ball geometry
ball_geo = pm.polySphere(name='ball_geo')[0]


time = 1  # staring time
time_interval = 8  # from starting height to the ground
ball_height = 12  # starting height of the ball
ground_height = 1  # ground height
friction = 0.2  # 20% friction with the ground


def rise_fall_keys():
    '''set the keys for a rising and falling ball'''
    # set key as ball rises
    global time
    global time_interval
    global ball_height
    pm.currentTime(math.floor(time))  # move to correct frame
    ball_geo.ty.set(ball_height)  # position the ball
    pm.setKeyframe(ball_geo.ty)  # set the key
    time += time_interval  # update the time interval

    # set keys as ball falls

    pm.currentTime(math.floor(time))
    ball_geo.ty.set(ground_height)
    pm.setKeyframe(ball_geo.ty)

    # keep the tangents linear as the ball touches the floor
    pm.keyTangent(
    ball_geo,
    attribute='translateY',
    t=(math.floor(time),),
    itt='linear',
    ott='linear'
    )

    time += time_interval  # update the time interval
    
for i in range(0, 21):
    if time >= 240:
        break
    rise_fall_keys()
