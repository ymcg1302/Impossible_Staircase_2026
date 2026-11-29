
''' Bouncing ball key frames script ''' 
import sys
import pymel.core as pm

# import pymel.core.nodetypes as nt
# import pymel.core.datatypes as dt

# from importlib import reload

# import scripts from current workspace
if pm.workspace(expandName='scripts') not in sys.path:
    sys.path.append(pm.workspace(expandName='scripts'))


def bouncing_ball(obj_name='ball_geo'):
    '''test bouncing ball code

       obj_name: string, name of the ball geometry
    '''
    # read ball geometry object as PyNode instance
    ball_geo = pm.PyNode(obj_name)

    # spacing --
    fr_ground = 0.2  # friction with ground - scale of bounce
    pos_y = 12  # ball y-coord
    rest_y = 0.01  # can't be zero
    pos_list = []  # store the ball's max height and ground positions
    while pos_y > rest_y:  # iterate through fall and bounce actions
        pos_list.append(pos_y)  # max height - falling
        pos_list.append(0)  # ball hits the ground and bounces
        # apply friction
        pos_y *= (1 - fr_ground)

    for i, p in enumerate(pos_list):
        textv = f'position number {i+1:#>2} '
        textv += f'position coordinate {p:#>7.3f}.'
        # print(textv)

    # timing --
    intr_time = 10  # number of frames it takes the ball to fall.
    fr_air = 0.1  # % reduction in frames it takes to fall - ball timing
    time_list = []  # store the ball's key timings
    curr_time = 1  # initialise current frame

    # iterate through (pairs of) fall and bounce actions
    for i in range(0, len(pos_list)//2):
        # ball at maximum Y-coord position
        curr_time = round(curr_time)  # keys at integer values
        time_list.append(curr_time)  # store key at maximum height
        curr_time += intr_time  # update current time - fall
        # ball on the ground and at its minimum Y-coord position
        curr_time = round(curr_time)  # keys at integer values
        time_list.append(curr_time)  # store key at rest/ground position
        intr_time *= (1.0 - fr_air)  # decrease interval - apply friction
        curr_time += intr_time  # update current time - bounce

    for pos, time in zip(pos_list, time_list):
        textv = f'List number {i+1:#>2} position coordinate '
        textv += f'{pos:#>7.3f} at time {time:#>3}.'
        # print(textv)

    # print the lengths of the two lists
    textv =  f'time list length = {len(time_list)}, '
    textv += f'position list length = {len(pos_list)}'
    # print(textv)

    # seting keys --
    pm.select(ball_geo, r=True)
    for pos, time in zip(pos_list, time_list):
        textv = f'List number {i+1:#>2} position coordinate '
        textv += f'{pos:#>7.3f} at time {time:#>3}.'
        # print(textv)
        pm.currentTime(time)
        ball_geo.ty.set(pos)
        pm.setKeyframe(ball_geo.ty)



    # adjust key tangents --
    pm.keyTangent(ball_geo, lock=False)  # unlock key tangents
    angle = 69  # degrees - initialise in tangnet angle
    for i, time in enumerate(time_list):
        textv = f'List number {i+1:#>2} position coordinate '
        textv += f'{pos_list[i]:#>7.3f} at time {time:#>3}.'
        # print(textv)
        if i % 2 != 0: # ball bounces at odd keyframes
            pm.selectKey(ball_geo, clear=True)  # clear selection of keys
            # select the in tangent (it) for this anim curve at the
            # specified time
            pm.selectKey(ball_geo, attribute='translateY',
                         it=True, r=True, t=(time,))
            pm.keyTangent(ball_geo, e=True, attribute='translateY',
                          t=(time,), inAngle=-angle, inWeight=1)

            # time which marks "percentage" of the sequence
            # t_perc = lambda perc : round(perc * time_list[-1])
            def t_perc(percentage):
                '''time which marks "percentage" of the sequence'''
                return round(percentage*time_list[-1])

            # specify out tangent angle as a function of time
            if time < t_perc(0.32): # until < 32% of the sequence
                angle = 69 # degrees tangent angle
            elif t_perc(0.32) <= time < t_perc(0.54): # < 54%
                angle = 54 # degrees tangent angle
            elif t_perc(0.54) <= time < t_perc(0.72): # < 72%
                angle = 45 # degrees tangent angle
            elif t_perc(0.72) <= time < t_perc(0.82): # < 82%
                angle = 27  # degrees tangent angle
            elif t_perc(0.82) <= time < t_perc(0.95): # < 95%
                angle = 10  # degrees tangent angle
            else: # >= 95%
                angle = 4  # degrees tangent angle

            # select the out tangent (ot) for this anim curve at the
            # specified time
            pm.selectKey(ball_geo, attribute='translateY',
                         ot=True, r=True, t=(time,))
            pm.keyTangent(ball_geo, e=True, attribute='translateY',
                          t=(time,), outAngle=angle, outWeight=1)

    pm.keyTangent(ball_geo, lock=True)
    pm.selectKey(ball_geo, clear=True)

def test_ball():
    '''test bouncing ball'''
    if not pm.objExists('ball_geo'):
        # create polygonal ball geometry
        ball = pm.polySphere(name='ball_geo')[0]
        ball.ty.set(1)  # set ball to lie on the Maya grid
        # make this its default position
        pm.makeIdentity(ball, apply=True, t=True)
    bouncing_ball(obj_name=ball)

if __name__ == '__main__':
    test_ball()  # test bouncing ball
