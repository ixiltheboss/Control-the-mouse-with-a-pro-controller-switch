import pygame
import pynput
import time as t

pygame.init()
pygame.joystick.init()
js = pygame.joystick.Joystick(0)
js.init()
mouse = pynput.mouse.Controller()
is_pressed = False

while True:
    pygame.event.pump()
    axis_x = round(js.get_axis(0), 1)
    if -0.2 <= axis_x <= 0.2:
        axis_x = 0
    axis_y = round(js.get_axis(1), 1)
    if -0.2 <= axis_y <= 0.2:
        axis_y = 0
    if js.get_button(0):
        if not is_pressed:
            mouse.press(pynput.mouse.Button.left)
            is_pressed = True
    elif is_pressed:
        mouse.release(pynput.mouse.Button.left)
        is_pressed = False
    mouse.move(axis_x * 8, axis_y * 8)
    t.sleep(0.01)