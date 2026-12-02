metin = input("Metni girin: ")
ikili = " ".join(format(bayt, "08b") for bayt in metin.encode("utf-8"))
print(ikili)