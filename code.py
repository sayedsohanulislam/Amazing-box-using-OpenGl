
from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import random
import time

# Here Sir, I am setting window dimensions
W_Width, W_Height = 500, 500

# Global variables
speed = 0.1
freeze = False
blinking = False
blink_timer = 0
blink_interval = 0.5

points = []

def draw_points(x, y, color):
    glColor3f(*color)
    glPointSize(5)  # Here Sir, I am setting point size to 5 pixels
    glBegin(GL_POINTS)
    glVertex2f(x, y)
    glEnd()

# Here Sir, I am setting up the OpenGL projection and viewport
def iterate():
    glViewport(0, 0, W_Width, W_Height)
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    glOrtho(0.0, W_Width, 0.0, W_Height, 0.0, 1.0)
    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()

# Here Sir, it is the display callback
def showScreen():
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)  #Here Sir, I am clearing the screen with black
    glLoadIdentity()
    iterate()
    current_time = time.time()
    for point in points:
        # If blinking is active, alternate between point color and background color
        if blinking and (current_time - blink_timer) % (2 * blink_interval) < blink_interval:
            draw_points(point['x'], point['y'], (0, 0, 0))  # Background color (black)
        else:
            draw_points(point['x'], point['y'], point['color'])  # Original color
    glutSwapBuffers()

# Here Sir, I am idling callback to update point positions
def animate():
    if not freeze:  #  update if not frozen
        for point in points:
            # Here Sir, I am updating position based on velocity and speed
            point['x'] += point['dx'] * speed
            point['y'] += point['dy'] * speed
            if point['x'] <= 0 or point['x'] >= W_Width:
                point['dx'] = -point['dx']
            if point['y'] <= 0 or point['y'] >= W_Height:
                point['dy'] = -point['dy']
    glutPostRedisplay()  # Here Sir, I am requesting a redraw

# Here Sir, I am using mouse callback to handle left and right clicks
def mouseListener(button, state, x, y):
    global blinking, blink_timer
    if state == GLUT_DOWN and not freeze:
        if button == GLUT_RIGHT_BUTTON:
            dir_x = random.choice([-1, 1])
            dir_y = random.choice([-1, 1])
            color = (random.random(), random.random(), random.random())
            points.append({
                'x': x,
                'y': W_Height - y,
                'dx': dir_x,
                'dy': dir_y,
                'color': color
            })
        elif button == GLUT_LEFT_BUTTON:
            blinking = not blinking
            if blinking:
                blink_timer = time.time()
    glutPostRedisplay()

def specialKeyListener(key, x, y):
    global speed
    if not freeze:
        if key == GLUT_KEY_UP:
            speed *= 1.5
        elif key == GLUT_KEY_DOWN:
            speed /= 1.5
    glutPostRedisplay()

def keyboardListener(key, x, y):
    global freeze
    if key == b' ':
        freeze = not freeze
    glutPostRedisplay()

glutInit()
glutInitDisplayMode(GLUT_RGBA | GLUT_DOUBLE)  # Here Sir, I am doubling buffering with RGBA
glutInitWindowSize(W_Width, W_Height)
glutInitWindowPosition(0, 0)
glutCreateWindow(b"Amazing Box Created By Sayed Sohanul Islm")  # Window title

# Here Sir, I am registering callback functions
glutDisplayFunc(showScreen)
glutIdleFunc(animate)
glutMouseFunc(mouseListener)
glutSpecialFunc(specialKeyListener)
glutKeyboardFunc(keyboardListener)

# Here Sir, I am setting background color to black
glClearColor(0, 0, 0, 0)

glutMainLoop()


