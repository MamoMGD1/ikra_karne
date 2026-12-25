def notlari_al():
	notlar = []
	while True:
		not_ = int(input(f"Not giriniz [Çıkış için 1000]: "))

		if not_ == 1000:
			break
		elif 0 <= not_ <= 100:
			notlar.append(not_),
		else:
			print("Hatalı giriş! 0-100 arasında not giriniz.")
	return notlar









           

      


















































 
