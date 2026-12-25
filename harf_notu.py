int(input("Not giriniz: "))
def harf_notu(ortalama):
	if ortalama >= 90 and ortalama <= 100:
		print("AA")
	elif ortalama >= 85 and ortalama < 90:
		print("BA")
	elif ortalama >= 80 and ortalama < 85:
		print("BB")
	elif ortalama >= 75 and ortalama < 80:
		print("CB")
	elif ortalama >= 70 and ortalama < 75:
		print("CC")
	elif ortalama >= 60 and ortalama < 70:
		print("DC")
	elif ortalama >= 50 and ortalama < 60:
		print("DD")
	elif ortalama >= 0 and ortalama < 50:
		print("FF")
	else:
		print("Not geçersiz!")

		