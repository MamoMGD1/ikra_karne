def harf_notu(ortalama):
	if ortalama >= 90 and ortalama <= 100:
		return "AA"
	elif ortalama >= 85 and ortalama < 90:
		return "BA"
	elif ortalama >= 80 and ortalama < 85:
		return "BB"
	elif ortalama >= 75 and ortalama < 80:
		return "CB"
	elif ortalama >= 70 and ortalama < 75:
		return "CC"
	elif ortalama >= 60 and ortalama < 70:
		return "DC"
	elif ortalama >= 50 and ortalama < 60:
		return "DD"
	elif ortalama >= 0 and ortalama < 50:
		return "FF"
	else:
		print("Not geçersiz!")

		
