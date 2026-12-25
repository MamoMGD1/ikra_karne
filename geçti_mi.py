def gecti_mi(notlar, ortalama, devamsizlik):
	# ortalama 50 den küçükse veya devamsızlık 8 e eşit yada büyükse yanlış diyor
	if ortalama < 50 or devamsizlik >= 8:
		return False

	# bütün elemanları sıraya alır ve not_ değişkeninin içine atar
	for not_ in notlar:
		if not_ < 30:
			return False

	return True

print(gecti_mi([100,90,80], 50, 2))