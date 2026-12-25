from karsilama import karsilama
from notlari_al import notlari_al
from ortalama_hesapla import ortalama_hesapla	
from harf_notu import harf_notu
from gecti_mi import gecti_mi



while True:
	karsilama()
	notlar = notlari_al()
	ortalama = ortalama_hesapla(notlar)
	harf_notu = harf_notu(sayi)
	devamsızlık = int(input("Kaç devamsızlığın var?'Yalan söylersen evini basarım': "))
	t_f = gecti_mi(notlar,harf_notu,devamsızlık)

	print(f"Sizin notlarınız {notlar}\nBuna göre ortalamanız {ortalama}\nHarf notunuz 	{harf_notu} ")

	if ortalama >= 50:
		print("Geçtiniz. 👍:-D ")
	else:
		print("Kaldınız. 👎:-( ")
	baska_ogrenci = input("Başka öğrenci var mı? (e/h): ")
	if baska_ogrenci == "h":
		break
