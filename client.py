import socket
from cryptography.fernet import Fernet
from stegano import lsb


ANAHTAR = b'MTIzNDU2Nzg5MDEyMzQ1Njc4OTAxMjM0NTY3ODkwMTI='
fernet = Fernet(ANAHTAR)

HOST = '127.0.0.1' 
PORT = 5000


ORIJINAL_RESIM = r"c:\Users\umitm\OneDrive\Masaüstü\ağ güvenliği\orijinal.png"
GIZLI_RESIM = r"c:\Users\umitm\OneDrive\Masaüstü\ağ güvenliği\gizli_resim.png"

def mesaji_gonder():
    
    gizli_mesaj = input("Gönderilecek gizli mesajı yazın: ")
    sifreli_mesaj = fernet.encrypt(gizli_mesaj.encode()).decode()
    print(f"\n[*] Şifrelenmiş anlamsız metin: {sifreli_mesaj}")

    
    print("[*] Şifreli mesaj resmin piksellerine gömülüyor (Steganografi)...")
    secret = lsb.hide(ORIJINAL_RESIM, sifreli_mesaj)
    secret.save(GIZLI_RESIM)
    print("[+] Mesaj resme görünmez şekilde işlendi.")

    
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        print(f"[*] {HOST}:{PORT} adresine bağlanılıyor...")
        s.connect((HOST, PORT))
        
        with open(GIZLI_RESIM, 'rb') as f:
            resim_verisi = f.read()
            s.sendall(resim_verisi)
            
        print("[+] Resim karşı tarafa başarıyla iletildi!")

if __name__ == "__main__":
    mesaji_gonder()