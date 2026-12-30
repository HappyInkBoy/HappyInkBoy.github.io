import pyglet
from pyglet.math import Vec2, Vec3
from settings import *

from mathObjects import ProjectionFunctions3D

# –––––––––––––––– #
# Global Variables #
# –––––––––––––––– #

ZERO_VECTOR = Vec2()
BATCH = pyglet.graphics.Batch() # Each animation file should come with its own batches. This will allow you to better manage individual animations and drawing batches of different animation files in the main.py

BACKGROUND = pyglet.graphics.Group(0)
FOREGROUND = pyglet.graphics.Group(1)

cameraPosition = Vec3(0,50,-200)
cameraDestination = Vec3(0,0,0)

cubeVertices3D = [
	Vec3(100,100,100),
	Vec3(100,100,-100),
	Vec3(100,-100,100),
	Vec3(100,-100,-100),
	Vec3(-100,100,100),
	Vec3(-100,100,-100),
	Vec3(-100,-100,100),
	Vec3(-100,-100,-100)
]

cubeVertices2D = [ProjectionFunctions3D.project3DOnto2D(cameraPosition, cameraDestination, cubeVertices3D[i]) for i in range(len(cubeVertices3D))]
circleList = []

# –––––––––––––––– #
# Drawable Objects #
# –––––––––––––––– #

for i in range(len(cubeVertices2D)):
	print(cubeVertices2D[i])
	positionVector = 50*cubeVertices2D[i] + CENTER
	circleList.append(pyglet.shapes.Circle(positionVector[0], positionVector[1], 1.0, batch=BATCH))