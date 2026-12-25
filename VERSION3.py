import math
import time

ART = """              ⠐⠋⠁

⣿⣬⣭⠉
⣿⣿⠃          ⣀⣰⣶⣶⣶⣤⡀⡀
⣿⣿⠃          ⣀⣰⣶⣶⣶⣤⡀⡀
⣿⠏        ⣠⣴⣿⣿⣿⣿⣿⣿⣿⣿⣿⣷⣦⡀
⣿     ⢀⣠⣤⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣄
⠇     ⢼⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣦⣤⡀
⡇     ⢻⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣷
⠁    ⢠⣾⣿⠿⢿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣇ ⢀⣤
         ⠈⣽⣿⣿⣿⣿⣿⣿⣿⣿⣿⡿⠛⠩⣽⣭⣿⣿⣿⣿⣆⣸⣾⡇
      ⣴⣿⠟⣠⣬⣙⢿⣟⢿⣿⣿⣿⣿⣿⣿⣿⣿⣷⣾⣿⣿⣿⣿⣿⣿⣿⣿⣿⣇
      ⠙⠁⠈⠛⠛⣛⣟⣻⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿
      ⢀⡀ ⣦⣀⣤⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿
⠒⠂    ⣾⣷⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡇
    ⢠ ⢹⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣻⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡇
    ⢰⠆⢈⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣯⣭⣻⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡇
    ⠈⡉⢧⠘⢿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠁
    ⠘⠹⠂⠳⣀⠻⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿
     ⠄⠒ ⠉ ⠛⢻⣿⣿⣿⣿⣿⣿⣾⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣶⣶⣤⣄
    ⠐       ⠙⢿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣥⣄⢤⣦⣶⢀⢀⡀
              ⠙⠻⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣽⣿⣿⣿⣿⣶⣶⣶⣶⣬⣭⣧⣶⣶⣦⣀
              ⡾  ⣙⣛⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡛⣿⣿⣾⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣦⣄⡀⡀
     ⡀    ⣀⣀⣀⣴⠏⢠⣷⣙⢿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣾⣷
    ⢸⣶⣶⣾⣿⣿⣿⣿⣿⣿⣷⣾⣿⡇⣿⣷⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿
    ⢸⣿⣿⣿⣿⣿⣿⣿⣿⣿⣷⣶⣥⣿⣼⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿
⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿
⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿
⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿
⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿
⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿
⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿
⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿
⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿
⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿
⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿
⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿
⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿
⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿
⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿""".splitlines()

SHADES = """00000000000000433

4433
443000000000023344433
43000000003445556776444
3000002334466677899987643
30000034556677889aaa97665543
3000003456677799987534666665
30000334555689998655556667775045
000000000234568aa8754455579975454
0000003333433359a9975567899997577
00000022245553369999a99889aaa9777
0000002203345544799aaa999aaaaa8b7
320000334445665457999999bbbaaa988
0000303455666663469889aabbbbbaa4
00003333445556633369abbccbbbbba4
0000333344456665556887877aaaaa83
000033333445566554333357abbba97
00000330404455554444568bcccbaa9bcfc
0000300000004566666789bcccbaabb9ffcc4333233
000000000000004656778899988abcb9dd9ac978afecc97efc8
00000000000000300344555468abbbbabb79deeddefefcfffeeedd932
00000300005545445334444689aaaabddb656adcedfeedfffffffffd94
00008bbabbbbba98788545778899aabf6777cfdbeeffefffffffffffff
0000dcdfeefffeca779d67899aaaaabe968abeebffffffffffffffffff
bdeefedfffffffffb59a46cabbbaa9a87c8ffffcffffffffffffffffff
defffffffffffffffe975668caaaaaffe9afffedffffffffedefffffff
cefffffffffffffffff69479bebaacfecacdffedeffffffddddeefffff
defffffffffffffffffca7448aebacca7cfeffeeeefffffeccccefffff
defffffffffffffffffffccfc6cd897abcfdfffeeeefffefcbbdddfffe
defffffffffffffffffffbbdddc77bdfdffffeeefffeeb9bcbefede
effffffffffffffffffffffdcffc8cbbccefffeefffffda99baedded
efffffffffffffffffffffffcfff968bbaeffffffffffea98aacdddc
effffffffffffffffffffffffac8767ffbeffffefffffdaa87abcbbb
effffffffffffffffffffffffea6769fdceffffeeffffd999bbaaaba
defffffffffffffffffffffffffa78c6ffccdeffffeeffffa989aaabaa
efffffffffffffffffffffffffee7dffbcdefffeeeffffd988899a9a
effffffffffffffffffffffffbba7bb9accdefeeeeefffb887779b79""".splitlines()

MESSAGE = "Love You SONAM ♥"
GREY = [232,234,236,238,240,242,244,246,247,248,249,250,251,252,254,255]
PINK = [205,206,212,213,218,219]

def frame(t, slow=False):
    sway = round(math.sin(t * 0.7) * 2)
    hearts = {}
    for i in range(7):
        hx = 4 + i * 9 + round(math.sin(t + i) * 2)
        hy = int((t * 2 + i * 6) % len(ART))
        hearts[(hy, hx)] = "♥"
    print("\033[H", end="")
    for y, row in enumerate(ART):
        hair = round(math.sin(t * 1.4 + y * 0.35)) if y < 18 else 0
        print(" " * max(0, 3 + sway + hair), end="")
        shade = SHADES[y] if y < len(SHADES) else ""
        for x, ch in enumerate(row):
            if (y, x) in hearts:
                print("\033[38;5;213m♥\033[0m", end="", flush=slow)
            elif ch == " ":
                print(" ", end="", flush=slow)
            else:
                level = int(shade[x], 16) if x < len(shade) else 8
                glow = (x + y + int(t * 4)) % 23 == 0
                colour = PINK[int(t * 2) % len(PINK)] if glow else GREY[level]
                print(f"\033[38;5;{colour}m{ch}\033[0m", end="", flush=slow)
            if slow:
                time.sleep(0.0015)
        print()
    print()
    print(" " * 18 + f"\033[38;5;213m{MESSAGE}\033[0m")

print("\033[2J\033[H\033[?25l", end="")
try:
    frame(0, slow=True)
    time.sleep(0.6)
    start = time.time()
    while True:
        frame(time.time() - start)
        time.sleep(0.12)
except KeyboardInterrupt:
    print("\033[?25h\033[0m")