'''Maya utils for this project'''
import sys
import pymel.core as pm  # import PyMel
import pymel.core.nodetypes as nt

# import scripts from current workspace
if pm.workspace(expandName='scripts') not in sys.path:
    sys.path.append(pm.workspace(expandName='scripts'))


def lerp(start, end, prc):
    '''linear interpolation function in Python

        start: float, marks a starting position on the number line
        end: float, marks an ending position along the number line
        prc: float, a value (normally) within the range of [0, 1]; the lambda
             or percentage of the distance between the start and end points on
             the number line.

        On Exit:
            The floating point number at 'prc' of the distance between start
            and end points.
    '''
    # weighted sum form: (end * prc) + start (1 - prc)
    return start + (end - start) * prc


def lerpn(start, end, prc):
    '''n-vector linear interpolation

        start: list of 'n' float values, stores the coordinates of an
               n-dimensional vector that marks the starting position of an
               n-dimensional line segment
        end: list of 'n' float values, stores the coordinates of an
             n-dimensional vector that marks the end position of an
             n-dimensional line segment
        prc: float, a value (normally) within the range of [0, 1]; the lambda
             or percentage of the distance between the start and end points on
             the line.

        On Exit:
            The n-dimensional point at 'prc' of the distance between start
            and end points on the line.
    '''
    new_pos = []  # list to store interpolated result
    for i, start_val in enumerate(start):  # loops over the coordinates
        i_coord = lerp(start_val, end[i], prc)  # next interpolated co-ordinate
        new_pos.append(i_coord)  # append next coordinate in the result list
    return new_pos


def circle_2_joint(jnt, normal=(1, 0, 0), radius=2, colour=13):
    '''attach/parent an NURBS circle shape to a joint

        jnt: string, or PyNode of type Joint, this is the name
             of the joint or a PyNode instance to a Joint.
        normal: 3-float list/tuple, holds the 3D coordinates of
                the normal to the circle's shape.
        radius: float, the circle shapes's radius.
        colour: integer in the range [0, 31], this is the colour index
                for the circle shape's draw-override colour attribute.

        On Exit:
            The joint 'jnt' has a NURBS circle shape attached to it with the
            specified circle attributes.
    '''
    jnt = pm.PyNode(jnt)  # if this is a string turn it to a PyNode object
    print(jnt.name())  # print the 'jnt' object's name
    # create a NRUBS circle
    c1 = pm.circle(name=jnt.name(), normal=normal, r=radius)[0]
    print(c1.name())  # print circle's name
    # get the circle's shape
    shape = c1.getShape()
    # parent the circle's shape to the joint
    pm.parent(shape, jnt, r=True, shape=True)
    # assign a colour to the NURBS circle shape
    shape.overrideEnabled.set(True)
    shape.overrideColor.set(colour)
    pm.delete(c1)  # delete the temporary transform node


def curve_2_joint(jnt, crv, scale=(1, 1, 1), offset=(0, 0, 0), colour=13):
    '''attach/parent an NURBS circle shape to a joint

        jnt: string, or PyNode of type Joint, this is the name
             of the joint or a PyNode instance to a Joint.
        crv: string, or PyNode of type NURBS Curve, this is the name
             of the curve or a PyNode instance to a NURBS curve.
        scale: 3-float list/tuple, scale vector
        move: 3-float list/tuple, move/translation vector
        colour: integer in the range [0, 31], this is the colour index
                for the curve's shape draw-override colour attribute.

        On Exit:
            The joint 'jnt' has a NURBS curve shape attached to it with the
            specified scale, offset and colour attributes.
    '''
    crv = pm.PyNode(crv)  # if this is a string turn it to a PyNode object
    print(crv.name())  # print the curve object's name

    # transform its CVs, by scale and move
    # crv.getShape().getCVs()
    # crv.getShape().cv.count()
    # crv.getShape().cv.indices()
    pm.select(crv.getShape().cv[:], r=True)
    pm.scale(scale[0], scale[1], scale[2])
    pm.move(offset[0], offset[1], offset[2], r=True)  # relative move r=True
    pm.select(clear=True)

    # get the curve's shape
    shape = crv.getShape()

    # parent the circle's shape to the joint
    pm.parent(shape, jnt, r=True, shape=True)

    # assign a colour to the NURBS curve shape
    shape.overrideEnabled.set(True)
    shape.overrideColor.set(colour)


# import maya.api.OpenMaya as om

def bake_offset_matrix(node_t):
    '''bake local transforms to offset parent matrix

       node_t: string/PyNode joint instance, name or instance of a joint

       Notes:
       the code in this function is based on:
       https://gist.github.com/Muream/b4255ec4f690222d92fe794be249b7f1

       One Exit:
           local transforms are baked in the offset parent matrix
    '''
    try:
        node_t = pm.PyNode(node_t)
    except pm.MayaObjectError as er:
        raise er

    if not isinstance(node_t, (nt.Joint, nt.Transform)):
        msg = f'Error in \'bake_offset_matrix\': {node_t} is '
        msg += f'of type {type(node_t)}, and the function input '
        msg += 'has to be of type \'Joint\' or \'Transform\'.'
        raise pm.MayaObjectError(msg)

    if isinstance(node_t, nt.Joint):
        # read the joint orient, and store in temp variable
        j_orient = node_t.jointOrient.get()
        node_t.jointOrient.set((0, 0, 0))  # set joint orient to zero

    # loc = om.MMatrix(node_t.matrix.get())  # read local transform matrix
    loc = node_t.matrix.get()  # read local transform matrix
    # read offset parent matrix
    # offset = om.MMatrix(node_t.offsetParentMatrix.get())
    offset = node_t.offsetParentMatrix.get()
    v = loc * offset  # concatenate local and offset parent matrices
    node_t.offsetParentMatrix.set(v)  # assign back to offset parent matrix

    if isinstance(node_t, nt.Joint):
        node_t.jointOrient.set(j_orient)  # restore joint orient

    # clear local transform matrix
    node_t.t.set((0, 0, 0))  # translation
    node_t.r.set((0, 0, 0))  # rotation
    node_t.s.set((1, 1, 1))  # scale
    node_t.sh.set((0, 0, 0))  # shear


if __file__ == '__main__':
    print('Project Utils')
