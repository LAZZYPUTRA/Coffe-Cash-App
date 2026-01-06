print ("___MENU___")
menu = ["1.luwak = 10000" , "2.latte = 8000" , "3.americano = 5000"]
for list_menu in menu :
    print (list_menu)
total = 0
while True :
  pesanan = input("masukkan salah satu pesanan anda berdasarkan nomor menu -> 1, 2 , 3 : ")
  harga = 0
  if pesanan  in ["1","2","3"] :
      if pesanan == "1" :
        harga += 10000
      elif pesanan == "2" :
        harga += 8000   
      elif pesanan == "3":
        harga += 5000
      else :
        print ("pesanan tidak terdeteksi")
  else :
    print ('masukkan pesanan sesuai nomor yang tercantum')
    continue
      
  jumlah = int(input('masukkan jumlah pesanan: ')) 
  sub_total = harga * jumlah
  print (sub_total)
  total += sub_total
  pesan = input ('apakah pesanan anda sudah cukup?  jawab ya untuk berhenti memesan: ').lower()
  if pesan == "ya" :
    print (f"total harga = {total}")
    break
  


    

    

  