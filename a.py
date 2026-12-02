import json
from pathlib import Path


DATABASE_PATH = Path(__file__).with_name("oyuncular.json")
NORMAL_PUAN = 60

OZELLIK_GRUPLARI = {
	"Şut": {"bitiricilik": "Bitiricilik", "sut_gucu": "Şut gücü"},
	"Pas": {"kisa_pas": "Kısa pas", "uzun_pas": "Uzun pas"},
	"Hız": {"hizlanma": "Hızlanma", "depar_hizi": "Depar hızı"},
	"Fizik": {
		"guc": "Güç",
		"dayaniklilik": "Dayanıklılık",
		"zip jump": "Zıplama",
	},
	"Defans": {
		"markaj": "Markaj",
		"ayakta_mudahale": "Ayakta müdahale",
		"kayarak_mudahale": "Kayarak müdahale",
	},
	"Top hakimiyeti": {
		"top_kontrolu": "Top kontrolü",
		"dripling": "Dripling",
		"ceviklik": "Çeviklik",
	},
}


def ortalamalari_hesapla(ozellikler):
	ortalamalar = {}
	for grup, ozellikler_sozlugu in OZELLIK_GRUPLARI.items():
		puanlar = [ozellikler[kod] for kod in ozellikler_sozlugu]
		ortalamalar[grup] = round(sum(puanlar) / len(puanlar), 1)

	ortalamalar["OVR"] = round(
		sum(ortalamalar.values()) / len(ortalamalar), 1
	)
	return ortalamalar


def verileri_yukle():
	if not DATABASE_PATH.exists():
		return []

	with DATABASE_PATH.open("r", encoding="utf-8") as dosya:
		veri = json.load(dosya)

	if not isinstance(veri, dict) or not isinstance(veri.get("oyuncular"), list):
		raise ValueError("JSON veritabanı biçimi geçersiz.")
	return veri["oyuncular"]


def verileri_kaydet(oyuncular):
	with DATABASE_PATH.open("w", encoding="utf-8") as dosya:
		json.dump({"oyuncular": oyuncular}, dosya, ensure_ascii=False, indent=2)


def puan_al(etiket):
	while True:
		giris = input(f"{etiket} (0-100, boş bırakılırsa {NORMAL_PUAN}): ").strip()
		if not giris:
			return NORMAL_PUAN
		try:
			puan = int(giris)
		except ValueError:
			print("Lütfen tam sayı gir.")
			continue
		if 0 <= puan <= 100:
			return puan
		print("Puan 0 ile 100 arasında olmalı.")


def oyuncu_ekle(oyuncular):
	isim = input("İsim: ").strip()
	soyisim = input("Soyisim: ").strip()
	if not isim or not soyisim:
		print("İsim ve soyisim boş bırakılamaz.")
		return

	ozellikler = {}
	for ozellikler_sozlugu in OZELLIK_GRUPLARI.values():
		for kod, etiket in ozellikler_sozlugu.items():
			ozellikler[kod] = puan_al(etiket)

	oyuncu = {
		"isim": isim,
		"soyisim": soyisim,
		"ozellikler": ozellikler,
		"ortalamalar": ortalamalari_hesapla(ozellikler),
	}
	oyuncular.append(oyuncu)
	verileri_kaydet(oyuncular)
	print(f"{isim} {soyisim} kaydedildi. OVR: {oyuncu['ortalamalar']['OVR']}")


def oyunculari_listele(oyuncular):
	if not oyuncular:
		print("Henüz kayıtlı oyuncu yok.")
		return

	for oyuncu in oyuncular:
		print(f"\n{oyuncu['isim']} {oyuncu['soyisim']}")
		for grup, puan in oyuncu["ortalamalar"].items():
			print(f"  {grup}: {puan}")


def main():
	try:
		oyuncular = verileri_yukle()
	except (OSError, json.JSONDecodeError, ValueError) as hata:
		print(f"Veritabanı okunamadı: {hata}")
		return

	while True:
		print("\n1. Oyuncu ekle\n2. Oyuncuları listele\n3. Çıkış")
		secim = input("Seçimin: ").strip()
		if secim == "1":
			try:
				oyuncu_ekle(oyuncular)
			except OSError as hata:
				print(f"Veritabanı kaydedilemedi: {hata}")
		elif secim == "2":
			oyunculari_listele(oyuncular)
		elif secim == "3":
			break
		else:
			print("Geçersiz seçim.")


if __name__ == "__main__":
	main()