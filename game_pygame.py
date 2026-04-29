import pygame, random, time, json, os

pygame.init()

# ===== SCREEN =====
screen = pygame.display.set_mode((0,0), pygame.FULLSCREEN)
WIDTH, HEIGHT = screen.get_size()
pygame.display.set_caption("AI Trading Simulator PRO")

clock = pygame.time.Clock()

# ===== COLORS =====
BG = (8,10,25)
CARD = (20,25,45)
GRID = (35,45,70)
GREEN = (34,197,94)
RED = (239,68,68)
CYAN = (0,245,212)
YELLOW = (250,204,21)
WHITE = (230,232,240)

font = pygame.font.SysFont("Segoe UI", 20)
big  = pygame.font.SysFont("Segoe UI", 46, True)

# ===== FILE =====
FILE = "scores.json"

# ===== SAFE LEADERBOARD =====
def save_score(score):
    data=[]
    if os.path.exists(FILE):
        try: data=json.load(open(FILE))
        except: data=[]

    data=[d for d in data if isinstance(d,int)]
    data.append(int(score))
    data=sorted(data,reverse=True)[:5]

    json.dump(data,open(FILE,"w"))

def get_scores():
    if os.path.exists(FILE):
        try:
            data=json.load(open(FILE))
            return [d for d in data if isinstance(d,int)]
        except:
            return []
    return []

# ===== BUTTON =====
class Button:
    def __init__(self,x,y,w,h,text,color):
        self.rect=pygame.Rect(x,y,w,h)
        self.text=text
        self.color=color

    def draw(self):
        pygame.draw.rect(screen,self.color,self.rect,border_radius=10)
        t=font.render(self.text,True,(0,0,0))
        screen.blit(t,(self.rect.x+15,self.rect.y+10))

    def click(self,e):
        return e.type==pygame.MOUSEBUTTONDOWN and self.rect.collidepoint(e.pos)

# ===== INDICATORS =====
def moving_avg(p,n=10):
    if len(p)<n: return p[-1]
    return sum(p[-n:])/n

def rsi(p,n=14):
    if len(p)<n+1: return 50
    g=l=0
    for i in range(-n,-1):
        d=p[i+1]-p[i]
        if d>=0: g+=d
        else: l-=d
    if l==0: return 100
    rs=g/(l+1e-6)
    return 100-(100/(1+rs))

def ai_signal(prices):
    ma=moving_avg(prices)
    r=rsi(prices)
    p=prices[-1]

    if r<30 and p>ma:
        return "STRONG BUY", GREEN, "Oversold + price above MA"
    if r>70 and p<ma:
        return "STRONG SELL", RED, "Overbought + below MA"
    if p>ma:
        return "BUY", GREEN, "Price above average"
    if p<ma:
        return "SELL", RED, "Price below average"
    return "HOLD", YELLOW, "No clear trend"

# ===== CANDLES =====
def build_candles(p,chunk=4):
    c=[]
    for i in range(0,len(p),chunk):
        b=p[i:i+chunk]
        if len(b)<2: continue
        c.append((b[0],max(b),min(b),b[-1]))
    return c

def draw_candles(candles):
    if not candles: return
    vals=[v for c in candles for v in c]
    mx,mn=max(vals),min(vals)
    w=max(5,(WIDTH-100)//len(candles))

    for i,(o,h,l,c) in enumerate(candles):
        x=50+i*w
        def ty(v):
            return HEIGHT-((v-mn)/(mx-mn+0.01))*(HEIGHT-260)

        color=GREEN if c>=o else RED
        pygame.draw.line(screen,color,(x,ty(h)),(x,ty(l)),2)
        pygame.draw.rect(screen,color,(x-4,ty(max(o,c)),8,abs(ty(o)-ty(c))))

# ===== LEVEL MENU =====
def level_menu():
    while True:
        screen.fill(BG)
        screen.blit(big.render("SELECT LEVEL",True,CYAN),(WIDTH//2-200,100))

        b1=Button(WIDTH//2-100,260,200,50,"EASY",GREEN)
        b2=Button(WIDTH//2-100,340,200,50,"MEDIUM",YELLOW)
        b3=Button(WIDTH//2-100,420,200,50,"HARD",RED)

        exit_btn=Button(40,40,180,50,"MAIN MENU",RED)
        lb_btn=Button(40,110,180,50,"LEADERBOARD",CYAN)

        for e in pygame.event.get():
            if e.type==pygame.QUIT:
                pygame.quit(); exit()
            if b1.click(e): return 0
            if b2.click(e): return 1
            if b3.click(e): return 2
            if exit_btn.click(e):
                pygame.quit()
                import ui
                ui.main_menu()
                exit()
            if lb_btn.click(e): leaderboard()

        b1.draw(); b2.draw(); b3.draw()
        exit_btn.draw(); lb_btn.draw()

        pygame.display.update()
        clock.tick(60)

# ===== LEADERBOARD =====
def leaderboard():
    while True:
        screen.fill(BG)
        screen.blit(big.render("LEADERBOARD",True,YELLOW),(WIDTH//2-200,100))

        scores=get_scores()
        for i,s in enumerate(scores):
            screen.blit(font.render(f"{i+1}. ₹ {s}",True,WHITE),(WIDTH//2-50,200+i*40))

        back=Button(40,40,150,50,"BACK",RED)

        for e in pygame.event.get():
            if e.type==pygame.QUIT:
                pygame.quit(); exit()
            if back.click(e): return

        back.draw()
        pygame.display.update()
        clock.tick(60)

# ===== GAME =====
def run_game(level):
    price=100
    prices=[price]
    balance=10000
    shares=0
    trend=random.uniform(-0.3,0.3)
    start=time.time()
    last=time.time()

    action=None
    game_over=False

    buy=Button(400,HEIGHT-80,120,50,"BUY",GREEN)
    sell=Button(540,HEIGHT-80,120,50,"SELL",RED)
    hold=Button(680,HEIGHT-80,120,50,"HOLD",CYAN)
    exit_btn=Button(WIDTH-220,20,180,50,"EXIT",RED)

    target=[500,1500,3000][level]

    while True:
        screen.fill(BG)

        # grid
        for i in range(0,WIDTH,80):
            pygame.draw.line(screen,GRID,(i,200),(i,HEIGHT-120),1)

        for e in pygame.event.get():
            if e.type==pygame.QUIT:
                pygame.quit(); exit()
            if e.type==pygame.KEYDOWN:
                if e.key==pygame.K_ESCAPE: return
                if e.key==pygame.K_r: return "restart"

            if buy.click(e): action="buy"
            if sell.click(e): action="sell"
            if hold.click(e): action="hold"
            if exit_btn.click(e): return

        t_left=max(0,25-int(time.time()-start))

        if not game_over and time.time()-last>0.4:
            trend+=random.uniform(-0.05,0.05)
            price+=trend+random.uniform(-2,2)
            price=max(price,1)

            prices.append(price)
            if len(prices)>120: prices.pop(0)

            if action=="buy" and balance>=price:
                shares+=1; balance-=price
            elif action=="sell" and shares>0:
                shares-=1; balance+=price

            action=None
            last=time.time()

        pnl=balance+shares*price-10000

        if t_left<=0 and not game_over:
            game_over=True
            save_score(pnl)

        # chart
        candles=build_candles(prices)
        draw_candles(candles)

        # ===== LEFT PANEL =====
        pygame.draw.rect(screen,CARD,(10,10,280,190),border_radius=12)
        screen.blit(big.render("TRADING",True,CYAN),(20,20))
        screen.blit(font.render(f"TARGET: ₹{target}",True,YELLOW),(20,90))
        screen.blit(font.render(f"TIME: {t_left}",True,WHITE),(20,120))

        pnl_color=GREEN if pnl>=0 else RED
        pygame.draw.rect(screen,pnl_color,(20,150,240,30),border_radius=8)
        screen.blit(font.render(f"PnL: ₹{round(pnl,2)}",True,(0,0,0)),(30,155))

        # ===== RIGHT PANEL (AI) =====
        pygame.draw.rect(screen,CARD,(WIDTH-300,10,280,200),border_radius=12)

        sig,color,reason=ai_signal(prices)
        pygame.draw.rect(screen,color,(WIDTH-280,40,240,40),border_radius=8)
        screen.blit(font.render(sig,True,(0,0,0)),(WIDTH-260,50))

        screen.blit(font.render("WHY:",True,WHITE),(WIDTH-280,100))
        screen.blit(font.render(reason,True,YELLOW),(WIDTH-280,130))

        # buttons
        buy.draw(); sell.draw(); hold.draw(); exit_btn.draw()

        if game_over:
            msg="SUCCESS" if pnl>=target else "FAILED"
            c=GREEN if pnl>=target else RED
            screen.blit(big.render(msg,True,c),(WIDTH//2-150,HEIGHT//2))
            screen.blit(font.render("Press R",True,WHITE),(WIDTH//2-50,HEIGHT//2+60))

        pygame.display.update()
        clock.tick(60)

# ===== MAIN =====
while True:
    lvl=level_menu()
    while True:
        r=run_game(lvl)
        if r=="restart": continue
        else: break