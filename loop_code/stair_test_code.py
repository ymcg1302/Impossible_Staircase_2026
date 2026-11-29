import pymel.core as pm

# 1. Your existing variables
time = 1
time_interval = 8
ball_radius = 1.0

# 2. Grab and sort the locators from your Outliner
locators = pm.ls('locator*', type='transform')
locators.sort(key=lambda loc: int(''.join(filter(str.isdigit, loc.name())) or 0))

# 3. Print them out to verify
for loc in locators:
    pos = pm.xform(loc, query=True, worldSpace=True, translation=True)
    print(f"{loc.name()} is at X:{pos[0]:.2f}, Y:{pos[1]:.2f}, Z:{pos[2]:.2f}")

