"""
Cara Kwon
Code Toolkit: Python Spring 2026
Midterm: Feed the Fish
March 22, 2026
"""


# globals

gameState = "title"

canvasW = 900
canvasH = 700

fishX = 200
fishY = 350
fishSpeed = 5

score = 0
hits = 0
level = 1

bubbles = []
rocks = []

lastBubbleSpawn = 0
lastRockSpawn = 0

# info button on title screen
infoX = 780
infoY = 90
infoR = 24

# fish gets smaller at top and bigger at bottom
minFishScale = 0.18
maxFishScale = 0.55

# just to make water feel alive
smallParticles = []


def setup():
    size(canvasW, canvasH)
    smooth()
    textAlign(CENTER, CENTER)
    textSize(18)
    reset_game()


def reset_game():
    global fishX, fishY, score, hits, level
    global bubbles, rocks, lastBubbleSpawn, lastRockSpawn, smallParticles

    fishX = 200
    fishY = height / 2

    score = 0
    hits = 0
    level = 1

    bubbles = []
    rocks = []

    lastBubbleSpawn = millis()
    lastRockSpawn = millis()

    smallParticles = []
    make_background_particles()


def make_background_particles():
    global smallParticles

    for i in range(80):
        p = {
            "x": random(width),
            "y": random(height),
            "s": random(2, 6),
            "speed": random(0.3, 1.2),
            "a": random(40, 110)
        }
        smallParticles.append(p)


def draw():
    draw_water_bg()

    if gameState == "title":
        draw_title_screen()

    elif gameState == "info":
        draw_info_screen()

    elif gameState == "play":
        run_game()

    elif gameState == "level2":
        run_game()

    elif gameState == "gameover":
        draw_game_over()



# screens

def draw_title_screen():
    fill(255)
    textSize(52)
    text("FEED THE FISH", width / 2, height / 2 - 70)

    fill(210, 235, 255)
    textSize(18)
    text("Press ENTER to start", width / 2, height / 2)

    textSize(16)
    fill(180, 215, 235)
    text("Use arrow keys to move", width / 2, height / 2 + 35)

    # info button
    noStroke()
    fill(175, 220, 255)
    ellipse(infoX, infoY, infoR * 2, infoR * 2)
    fill(20, 40, 70)
    textSize(24)
    text("i", infoX, infoY - 2)

    fill(140, 180, 205)
    textSize(15)
    text("A fish trying to survive in increasingly polluted water", width / 2, height / 2 + 85)

    draw_fish(width / 2, height / 2 + 170, False, False)


def draw_info_screen():
    fill(255)
    textSize(34)
    text("How to Play", width / 2, 110)

    fill(220, 235, 245)
    textSize(18)

    infoText = (
        "Guide the fish with the arrow keys and eat the blue bubbles to survive."
        "At first the water is calmer and clean resources are easier to find."
        "As time goes on, bubbles become smaller and scarcer."
        "Gray trapezoids are harmful debris drifting through the water."
        "They stand in for man-made pollution and resource-heavy systems."
        "If the fish touches one rock, it gets sick."
        "If it gets hit a second time, the fish dies."
        "Level 2 begins after you eat 8 bubbles."
        "Press ENTER to begin."
    )

    textAlign(CENTER, CENTER)
    textSize(18)
    textLeading(26)
    text(infoText, width/2 - 250, height/2 - 150, 500, 300)
    draw_fish(width / 2, height - 110, False, False)


def draw_game_over():
    draw_bubbles()
    draw_rocks()
    draw_ui()

    draw_fish(fishX, fishY, True, True)

    fill(255)
    textSize(42)
    text("GAME OVER", width / 2, 120)

    fill(210, 220, 230)
    textSize(18)
    text("The water became unlivable.", width / 2, 160)

    text("Press R to restart", width / 2, 195)



# game

def run_game():
    move_fish()

    update_spawn_timers()
    update_bubbles()
    update_rocks()

    check_bubble_collision()
    check_rock_collision()
    check_level_change()

    draw_bubbles()
    draw_rocks()

    sick = hits >= 1
    draw_fish(fishX, fishY, sick, False)

    draw_ui()


def move_fish():
    global fishX, fishY

    if keyPressed:
        if keyCode == LEFT:
            fishX -= fishSpeed
        elif keyCode == RIGHT:
            fishX += fishSpeed
        elif keyCode == UP:
            fishY -= fishSpeed
        elif keyCode == DOWN:
            fishY += fishSpeed

    fishX = constrain(fishX, 50, width - 50)
    fishY = constrain(fishY, 50, height - 50)


def update_spawn_timers():
    global lastBubbleSpawn, lastRockSpawn

    bubbleInterval = 5000
    rockInterval = 3200

    if level == 2:
        bubbleInterval = 3500
        rockInterval = 2200

    if millis() - lastBubbleSpawn > bubbleInterval:
        spawn_bubble_group()
        lastBubbleSpawn = millis()

    if millis() - lastRockSpawn > rockInterval:
        spawn_rock()
        lastRockSpawn = millis()


def spawn_bubble_group():
    howMany = int(random(2, 4))

    for i in range(howMany):
        if level == 1:
            s = random(45, 80) - score * 1.8
            s = max(22, s)
        else:
            s = random(22, 45) - (score - 8) * 0.8
            s = max(14, s)

        b = {
            "x": random(140, width - 140),
            "y": random(120, height - 120),
            "size": s,
            "alive": True,
            "driftX": random(-0.6, 0.6),
            "driftY": random(-0.4, 0.4)
        }
        bubbles.append(b)


def spawn_rock():
    r = {
        "x": width + random(40, 140),
        "y": random(90, height - 90),
        "w": random(45, 80),
        "h": random(30, 55),
        "speed": random(2.2, 4.2)
    }

    if level == 2:
        r["speed"] = random(3.5, 5.4)

    rocks.append(r)


def update_bubbles():
    global bubbles

    for b in bubbles:
        if b["alive"]:
            b["x"] += b["driftX"]
            b["y"] += b["driftY"]

            b["x"] = constrain(b["x"], 80, width - 80)
            b["y"] = constrain(b["y"], 80, height - 80)

    aliveList = []
    for b in bubbles:
        if b["alive"]:
            aliveList.append(b)

    bubbles = aliveList


def update_rocks():
    global rocks

    for r in rocks:
        r["x"] -= r["speed"]

    newRocks = []
    for r in rocks:
        if r["x"] > -100:
            newRocks.append(r)

    rocks = newRocks


def get_fish_scale(y):
    fishScale = map(y, 0, height, minFishScale, maxFishScale)
    fishScale = constrain(fishScale, minFishScale, maxFishScale)
    return fishScale


def check_bubble_collision():
    global score

    fishScale = get_fish_scale(fishY)
    fishRadius = 140 * fishScale

    for b in bubbles:
        if b["alive"]:
            d = dist(fishX, fishY, b["x"], b["y"])
            if d < fishRadius + b["size"] / 2:
                b["alive"] = False
                score += 1


def check_rock_collision():
    global hits, gameState

    fishScale = get_fish_scale(fishY)
    fishRadius = 120 * fishScale

    for r in rocks:
        d = dist(fishX, fishY, r["x"], r["y"])
        if d < fishRadius + r["w"] / 2:
            hits += 1
            r["x"] = -999

            if hits >= 2:
                gameState = "gameover"


def check_level_change():
    global level, gameState

    if score >= 8 and level == 1:
        level = 2
        gameState = "level2"



# drawing

def draw_water_bg():
    if gameState == "level2" or level == 2:
        background(10, 28, 46)
    else:
        background(14, 45, 70)

    noStroke()

    fill(30, 80, 120, 90)
    rect(0, 0, width, height * 0.35)

    fill(18, 58, 92, 90)
    rect(0, height * 0.35, width, height * 0.65)

    for p in smallParticles:
        fill(180, 220, 240, p["a"])
        ellipse(p["x"], p["y"], p["s"], p["s"])

        p["x"] -= p["speed"]

        if p["x"] < -10:
            p["x"] = width + 10
            p["y"] = random(height)


def draw_bubbles():
    noStroke()

    for b in bubbles:
        if b["alive"]:
            fill(90, 185, 255, 75)
            ellipse(b["x"], b["y"], b["size"], b["size"])

            fill(160, 220, 255, 100)
            ellipse(b["x"] - b["size"] * 0.18, b["y"] - b["size"] * 0.18,
                    b["size"] * 0.28, b["size"] * 0.28)


def draw_rocks():
    for r in rocks:
        draw_one_rock(r)


def draw_one_rock(r):
    stroke(80, 80, 80)
    strokeWeight(2)

    fill(145, 145, 145)
    beginShape()
    vertex(r["x"] - r["w"] / 2, r["y"] + r["h"] / 2)
    vertex(r["x"] + r["w"] / 2, r["y"] + r["h"] / 2)
    vertex(r["x"] + r["w"] / 3, r["y"] - r["h"] / 2)
    vertex(r["x"] - r["w"] / 3, r["y"] - r["h"] / 2)
    endShape(CLOSE)

    noStroke()
    fill(110, 110, 110, 90)
    ellipse(r["x"] - 8, r["y"] + 2, r["w"] * 0.35, r["h"] * 0.35)


def draw_fish(x, y, sick, dead):
    pushMatrix()
    translate(x, y)

    fishScale = get_fish_scale(y)
    scale(fishScale)

    if dead:
        scale(1, -1)

    if not dead:
        draw_glow_outline(sick)

    draw_fish_main(sick, dead)

    popMatrix()


def draw_glow_outline(sick):
    noFill()

    if sick:
        glow_colors = [
            color(150, 200, 200, 40),
            color(110, 170, 200, 60),
            color(80, 140, 180, 80)
        ]
        glow_weights = [25, 18, 10]
    else:
        glow_colors = [
            color(180, 255, 255, 50),
            color(136, 200, 243, 80),
            color(91, 174, 231, 100),
            color(47, 149, 219, 150),
            color(2, 123, 206, 200)
        ]
        glow_weights = [35, 28, 20, 12, 6]

    for i in range(len(glow_colors)):
        stroke(glow_colors[i])
        strokeWeight(glow_weights[i])
        fish_shape()


def draw_fish_main(sick, dead):
    if dead:
        fill(130, 130, 130)
        stroke(80)
    elif sick:
        fill(120, 165, 185)
        stroke(60, 100, 120)
    else:
        fill(91, 174, 231)
        stroke(2, 53, 86)

    strokeWeight(6)
    fish_shape()
    fish_details(sick, dead)


def fish_shape():
    beginShape()
    vertex(-260, -40)
    bezierVertex(-140, -120, 120, -120, 260, -20)
    bezierVertex(300, 20, 240, 110, 140, 95)
    bezierVertex(40, 120, -160, 120, -250, 35)
    endShape(CLOSE)

    beginShape()
    vertex(-250, 10)
    vertex(-350, -90)
    vertex(-320, -10)
    vertex(-350, 90)
    vertex(-250, -10)
    endShape(CLOSE)

    strokeWeight(4)
    line(-260, -10, -340, -80)
    line(-255, 0, -330, 0)
    line(-260, 10, -340, 80)

    strokeWeight(6)


def fish_details(sick, dead):
    if dead:
        mainStroke = color(70)
        eyeFill = color(80)
    elif sick:
        mainStroke = color(60, 100, 120)
        eyeFill = color(30)
    else:
        mainStroke = color(2, 53, 86)
        eyeFill = color(2, 53, 86)

    stroke(mainStroke)
    strokeWeight(4)
    line(-220, 0, 215, 0)

    # eye
    fill(255)
    stroke(mainStroke)
    strokeWeight(5)
    ellipse(230, -10, 36, 36)

    fill(eyeFill)
    noStroke()
    ellipse(236, -10, 12, 12)

    # mouth
    noFill()
    stroke(mainStroke)
    strokeWeight(5)
    arc(250, 25, 60, 45, radians(190), radians(320))

    # scales
    stroke(mainStroke)
    strokeWeight(4)

    for i in range(4):
        for j in range(6):
            arc(-120 + j * 20, 35 + i * 16, 18, 12, 0, PI)

    for i in range(4):
        for j in range(4):
            arc(80 + j * 18, 25 + i * 16, 16, 10, 0, PI)

    for k in range(4):
        arc(-30 + k * 18, -55, 16, 10, 0, PI)

    # sick eye mark
    if sick and not dead:
        stroke(80, 160, 110)
        strokeWeight(5)
        line(220, -18, 250, 0)
        line(250, -18, 220, 0)


def draw_ui():
    fill(255)

    textAlign(LEFT, CENTER)
    textSize(18)
    text("Score: " + str(score), 24, 30)

    textAlign(CENTER, CENTER)
    text("Level " + str(level), width / 2, 30)

    textAlign(RIGHT, CENTER)
    text("Hits: " + str(hits) + " / 2", width - 24, 30)

    textAlign(CENTER, CENTER)
    fill(190, 215, 230)
    textSize(14)

    if level == 1:
        text("Eat 8 bubbles to reach level 2", width / 2, height - 26)
    else:
        text("Water is getting worse. Survive as long as you can.", width / 2, height - 26)



# input

def keyPressed():
    global gameState

    if gameState == "title":
        if key == ENTER or key == RETURN:
            reset_game()
            gameState = "play"

    elif gameState == "info":
        if key == ENTER or key == RETURN:
            reset_game()
            gameState = "play"

    elif gameState == "gameover":
        if key == 'r' or key == 'R':
            reset_game()
            gameState = "title"


def mousePressed():
    global gameState

    if gameState == "title":
        d = dist(mouseX, mouseY, infoX, infoY)
        if d < infoR:
            gameState = "info"
