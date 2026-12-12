from pynput.mouse import Button,Controller
mouse = Controller()
mouse.move(1280,720)
mouse.press(Button.left)
mouse.release(Button.left)