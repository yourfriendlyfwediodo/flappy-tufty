from badgeware import run

def update():
    screen.pen = color.rgb(0, 0, 255)
    screen.clear()

    screen.pen = color.rgb(255, 255, 255)
    screen.text("Game Loading...", 10, 50)

    return None

run(update)
