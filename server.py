import socket
from cryptography.fernet import Fernet
from stegano import lsb


ANAHTAR = b'MTIzNDU2Nzg5MDEyMzQ1Njc4OTAxMjM0NTY3ODkwMTI='
fernet = Fernet(ANAHTAR)

HOST = '0.0.0.0'
PORT = 5000


KAYIT_YERI = r"c:\Users\umitm\OneDrive\Masaüstü\ağ güvenliği\alinan_resim.png"

def sunucuyu_baslat():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind((HOST, PORT))
        s.listen()
        print(f"[*] Sunucu {PORT} portunda dinleniyor... Bekleniyor...")
        
        conn, addr = s.accept()
        with conn:
            print(f"[+] Bağlantı yakalandı: {addr}")
            
            
            with open(KAYIT_YERI, 'wb') as f:
                while True:
                    veri = conn.recv(4096)
                    if not veri:
                        break
                    f.write(veri)
            print(f"[*] Resim ağdan başarıyla alındı ve klasörüne kaydedildi.")
            
            
            try:
                sifreli_mesaj = lsb.reveal(KAYIT_YERI)
                if sifreli_mesaj:
                    print(f"[*] Resimden çıkarılan anlamsız (şifreli) veri: {sifreli_mesaj}")
                    
                    
                    orijinal_mesaj = fernet.decrypt(sifreli_mesaj.encode()).decode()
                    print(f"\n[!!!] GİZLİ MESAJ ÇÖZÜLDÜ: {orijinal_mesaj}\n")
                else:
                    print("[-] Resimde gizli bir mesaj bulunamadı.")
            except Exception as e:
                print(f"[-] Mesaj çıkarılırken hata oluştu: {e}")

if __name__ == "__main__":
    sunucuyu_baslat()