
import os
import sys
import time
import math

def bear():
    def animate_bear(duration=10):

        bear = [
            "                             .-##############-.",
            "                  .-###############      ##############-.",
            "                 ###########                 ###########",
            "                ### ####                     ###     ####",
            "                ######                                 ##",
            "                #####                                  ###",
            "                 ###                                 ####",
            "                 ##                                 #####",
            "                ###                                    ###",
            "                ###                                     ##",
            "                ###                                     ##",
            "               ###     ###       ####                   ##",
            "               ##      ### ####  ####                   ##",
            "            #####          ####                       ###",
            "          ########                                   ####",
            "         ###    #####                               ####",
            "         ###      #######                           #######",
            "          ####    ##                                     ######",
            "           ##### ###                                        ####",
            "              #####                                           ##",
            "                ###                                           ##",
            "                ##                                          ####",
            "                ##                                #############",
            "                ##                                ########",
            "                ##                                     #####",
            "                ###                                    ## ##",
            "                ####                                     ###",
            "               #######                            ## #######",
            "             ####  ####                           ########",
            "             ####         ###########             ###",
            "              #####       ###########             ##",
            "                 ###########        ##          ####",
            "                   ########         ###############",
            "                                     #########",
        ]

        os.system("")

        RESET = "\033[0m"
        BLACK = "\033[38;2;30;30;30m"

        width = max(len(line) for line in bear)
        height = len(bear)

        start = time.time()
        frame = 0

        sys.stdout.write("\033[?25l")

        try:
            while time.time() - start < duration:

                t = frame / 30

                # Main dance cycle
                cycle = t * 2 * math.pi * 0.85

                hip = math.sin(cycle)
                shoulder = math.sin(cycle + math.pi * 0.65)

                # Squashing and bouncing
                bounce = abs(math.sin(cycle * 2)) * 1.5
                squash = abs(math.sin(cycle)) * 0.7

                canvas = [
                    [" "] * (width + 16)
                    for _ in range(height + 5)
                ]

                for y, line in enumerate(bear):

                    for x, char in enumerate(line):

                        if char == " ":
                            continue

                        # Movement spreads gradually from head to hips
                        if y < 10:
                            movement = shoulder * 0.35
                        elif y < 19:
                            movement = shoulder * 0.5 + hip * 0.5
                        else:
                            movement = hip * 2.5

                        # Body bending
                        movement += math.sin(cycle) * max(0, y - 12) * 0.035

                        new_x = round(x + movement)

                        # Legs move slightly with the dance
                        new_y = y

                        if y >= 27:
                            new_x += round(
                                math.sin(cycle + (0 if x < width / 2 else math.pi))
                                * 0.8
                            )

                        # Vertical body movement
                        if y >= 15:
                            new_y = round(y + squash - bounce * 0.5)

                        new_y = max(0, min(height + 3, new_y))
                        new_x = max(0, min(width + 15, new_x))

                        canvas[new_y][new_x] = char

                # Draw frame
                sys.stdout.write("\033[H\033[2J")

                for row in canvas:
                    sys.stdout.write(
                        BLACK + "".join(row).rstrip() + RESET + "\n"
                    )

                # Animated dance caption
                captions = [
                    "WIGGLE",
                    "WIGGLE",
                    "WIGGLE",
                    "WIGGLE",
                ]

                caption = captions[frame % len(captions)]

                sys.stdout.write(
                    "\n          <3  " + caption + "  <3\n"
                )

                sys.stdout.flush()

                time.sleep(1 / 30)
                frame += 1

        finally:
            sys.stdout.write("\033[?25h" + RESET + "\n")
            sys.stdout.flush()

    while True:
        animate_bear()
bear()