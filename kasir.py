total = 0
struk = []

nama= input("Siapa Namamu ? ")

while True:
    print("===WELCOME TO MINIMARCET HANSZ ONLINE ====")
    print("SILAHKAN PILIH BARANG DI BAWAH INI")
    print("1.MIE GORENG : Rp.4000")
    print("2.SUSU DANCOW 500g : Rp.85000")
    print("3.AIR MINERAL : Rp.3000")
    print("4.SNACK HELLO PANDA : Rp.12000")
    print("5.TEPUNG TERIGU : Rp.8000")
    print("6.SUSU UHT : Rp.8000")
    print("7.BISKUIT : Rp.8600")
    print("8.MINYAK GORENG 1 LITER : Rp.25000")
    print("9.SABUN MANDI : Rp.10500")
    print("10.PEMBALUT ISI 20 PCS : Rp.23750")
    print("SETELAH ANDA MEMILIH BEBERAPA BARANG MESIN KAMI AKAN MENTOTALKAN SEMUA BELAJAAN ANDA DENGAN INPUT ANGKA 11")
    print("11.AKHIRI PESANAN ANDA DAN TOTALKAN")
    
    pilihan = (input("masukan opsi yang mau anda pesan :"))
    
    if pilihan =="11":
        break
    
    jumlah = int(input("jumlah :"))
    
    if pilihan =="1":
        subtotal = 4000*jumlah
        total += subtotal
        struk.append(f" MIE GORENG {jumlah}* 4000 = {subtotal}")   
        
    elif pilihan =="2":
        subtotal = 85000*jumlah
        total += subtotal 
        struk.append (f"SUSU DANCOW {jumlah}* 85000 = {subtotal}")   
        
    elif pilihan =="3":
        subtotal = 3000*jumlah
        total += subtotal 
        struk.append(f"AIR MINERAL {jumlah}* 3000 = {subtotal}")   
               
    elif pilihan =="4":
        subtotal = 12000*jumlah
        total += subtotal 
        struk.append(f"SNACK HELLO PANDA {jumlah}* 12000 = {subtotal}")   
        
    elif pilihan =="5":
        subtotal = 8000*jumlah
        total += subtotal 
        struk.append(f"TEPUNG TERIGU {jumlah}* 8000 = {subtotal}")   
    elif pilihan =="6":
        subtotal = 8000*jumlah
        total += subtotal 
        struk.append(f"SUSU UHT {jumlah}* 8000 = {subtotal}")   
    elif pilihan =="7":
        subtotal = 8600*jumlah
        total += subtotal  
        struk.append(f"BISKUIT {jumlah}* 8600 = {subtotal}")   
    elif pilihan =="8":
        subtotal = 25000*jumlah
        total += subtotal 
        struk.append(f"MINYAK GORENG 1 LITER {jumlah}* 25000 = {subtotal}")     
    elif pilihan =="9":
        subtotal = 10500*jumlah
        total += subtotal 
        struk.append(f"SABUN MANDI {jumlah}* 10500 = {subtotal}")    
    elif pilihan =="10":
        subtotal = 23750*jumlah
        total += subtotal 
        struk.append(f"PEMBALUT {jumlah}* 23750 = {subtotal}")                
    else:
        print("Pilihan tidak valid")
   
print("============ STRUK BELANJA ============")     
for item in struk:
    print(item)
  
print("-----------------------------------")
print("Pesanan Milik : " ,nama)
print("TOTAL = Rp", total)
print("TERIMKASIH TELAH BERBELANJA")  
print("TOKO HANA STORE") 
print("By:Hana Purnama J")     