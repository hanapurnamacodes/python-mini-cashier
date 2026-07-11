total = 0
struk = []
print("="*40)
print("HANA SHOP MINIMARKET".center(40))
print("="*40)
nama = input("Siapa Nama Anda  :  ").title()


def penghitung_belanja(pilihan,jumlah):
    global total
    if pilihan == "1":
        subtotal = 8000*jumlah
        total += subtotal
        struk.append(f"Buku : {jumlah} * 8000 = {subtotal}")
        return subtotal
        
    elif pilihan == "2":
        subtotal = 5000*jumlah
        total+=subtotal
        struk.append(f"Pensil : {jumlah} * 5000 = {subtotal}")
        return subtotal
    
    elif pilihan == "3":
        subtotal = 12000*jumlah
        total+=subtotal
        struk.append(f"Pensil Warna : {jumlah} * 12000 = {subtotal}") 
        return subtotal
    
    elif pilihan == "4":
        subtotal = 10000*jumlah
        total+=subtotal
        struk.append(f"Penggaris : {jumlah} * 10000 = {subtotal}") 
        return subtotal
    
    else:
        print("Pilihan tidak valid")

def diskon(total):
    if total >=100000:
        diskon_belanja = int(total) * 10 / 100
        return diskon_belanja
    else :
        return 0


    
while True:
    print("1.Buku")
    print("2.Pulpen")
    print("3.Pensil  Warna")
    print("4.Penggaris")
    print("5.Totalkan")
    
    pilihan = input("Masukan Urut Berapa Yang Ingin Anda Beli --->  ")
    
    if pilihan == "5":
        break
    
    jumlah = int(input("Jumlah Yang Ingin Dibeli : "))
    
    if jumlah <= 0:
        print("Angka Tidak Valid")
    
    else:
        penghitung_belanja(pilihan,jumlah)

total_bayar = int(total) - diskon(total)

diss = diskon(total)
totalnih = total_bayar
print("============ STRUK BELANJA ============")     
for item in struk:
    print(item)

print("-----------------------------------")
print(f"Pesanan Milik : {nama} ")
print(f"Total  = Rp {total}")
print(f"Diskon = {diss}")
print(f"Total Bayar = {totalnih}")
print("TERIMKASIH TELAH BERBELANJA")  
print("-----------------------------------")
print("TOKO HANA STORE") 
print("By:Hana Purnama J")     