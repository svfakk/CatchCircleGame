import turtle
import random

# Ekran ayarları
ekran = turtle.Screen()
ekran.setup(width=600, height=600)
ekran.title("Catch Circle")

# Değişkenler
skor = 0
sure = 30  # Saniye cinsinden
oyun_aktif = True

# Simge oluşturma
simge = turtle.Turtle()
simge.shape("circle")
simge.penup()

# Skoru ve süreyi yazacak kalem oluşturma
bilgi_kalemi = turtle.Turtle()
bilgi_kalemi.hideturtle()
bilgi_kalemi.penup()

def yazilari_guncelle():
    # Eski yazıyı silip yenisini yazar
    bilgi_kalemi.clear()
    bilgi_kalemi.goto(0, 260)
    bilgi_kalemi.write(f"Skor: {skor}   Süre: {sure}", align="center", font=("Arial", 16, "normal"))

def simge_tiklandi(x, y):
    global skor
    # Sadece süre bitmediyse çalışır
    if oyun_aktif:
        skor += 1
        yazilari_guncelle()
        
        # Simgeyi gizle, yeni yere taşı, tekrar göster
        simge.hideturtle()
        yeni_x = random.randint(-270, 270)
        yeni_y = random.randint(-270, 240) # Üst kısmı yazılara ayırdık
        simge.goto(yeni_x, yeni_y)
        simge.showturtle()

def geri_sayim():
    global sure, oyun_aktif
    if sure > 0:
        sure -= 1
        yazilari_guncelle()
        ekran.ontimer(geri_sayim, 1000) # 1 saniye sonra tekrar çağır
    else:
        # Süre bitince oyunu durdur
        oyun_aktif = False
        simge.hideturtle()
        bilgi_kalemi.goto(0, 0)
        bilgi_kalemi.write("Oyun Bitti!", align="center", font=("Arial", 24, "bold"))

# Tıklama olayını bağla
simge.onclick(simge_tiklandi)

# Oyunu başlat
yazilari_guncelle()
geri_sayim()

ekran.mainloop()

