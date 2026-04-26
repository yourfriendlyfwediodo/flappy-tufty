# The Tufty 2350 uses a different firmware (Badgeware OS) than the older Tufty 2040.
# It provides built-in objects like `screen`, `color`, and `io` instead of `picographics`.

from badgeware import run

def update():
    # Set the background to blue
    screen.pen = color.rgb(0, 0, 255)
    screen.clear()

    # Draw white text
    screen.pen = color.rgb(255, 255, 255)
    screen.text("Game Loading...", 10, 60)
    
    # Return None to keep the update loop running continuously
    return None

# Start the built-in game/app loop
run(update)
