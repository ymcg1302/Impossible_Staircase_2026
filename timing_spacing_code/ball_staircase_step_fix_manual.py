import sys
import math
import pymel.core as pm  # import pyMel

# import scripts from current workspace
sys.path.append(pm.workspace(expandName='scripts'))


# create the ball geometry
ball_radius = 0.4  # smaller radius so the ball fits comfortably on each step
ball_geo = pm.polySphere(name='ball_geo', radius=ball_radius)[0]
time = 1  # staring time
time_interval = 6  # from starting height to the ground
ground_height = 1  # ground height
bounce_arc = 2.0

# Find all locators
locators = pm.ls('locator*', type='transform')
locator_dict = {loc.name(): loc for loc in locators}

# List the locators
path_locators = (
    [
    locator_dict["locator1"],
    locator_dict["locator3"],
    locator_dict["locator5"],
    locator_dict["locator7"],
    locator_dict["locator9"],
    locator_dict["locator11"],
    locator_dict["locator13"],
    locator_dict["locator15"],
    locator_dict["locator28"],
    locator_dict["locator25"],
    locator_dict["locator22"],
    locator_dict["locator19"],
    locator_dict["locator16"],
    locator_dict["locator20"],
    locator_dict["locator1"],
    ]
)

def rise_fall_keys(pos):
    '''set the keys for a rising and falling ball'''
    # set key as ball rises
    global time
    global time_interval
    global bounce_height
    global ground_height
    pm.currentTime(math.floor(time))  # move to correct frame
    ball_geo.tx.set(pos[0])
    ball_geo.ty.set(bounce_height)  # position the ball
    ball_geo.tz.set(pos[2])
    pm.setKeyframe(ball_geo.tx)  # set the key
    pm.setKeyframe(ball_geo.ty)
    pm.setKeyframe(ball_geo.tz)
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


# Test locator positions
for loc in path_locators:
    pos = pm.xform(
        loc,
        query=True,
        worldSpace=True,
        translation=True
    )

    #update the ground and bounce height as the ball bounces on the staircase

    ground_height = pos[1] + ball_radius
    bounce_height = ground_height + bounce_arc
    
    rise_fall_keys(pos)

