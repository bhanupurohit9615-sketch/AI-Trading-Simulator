import threading
import winsound

_running = False

def play_music():
    global _running
    if _running:
        return   # already running

    _running = True

    def loop():
        global _running
        while _running:
            winsound.Beep(180, 200)
            winsound.Beep(220, 200)

    threading.Thread(target=loop, daemon=True).start()


def stop_music():
    global _running
    _running = False


def buy_sound():
    winsound.Beep(1000, 100)

def sell_sound():
    winsound.Beep(600, 100)

def boss_sound():
    winsound.Beep(200, 200)
    winsound.Beep(150, 200)