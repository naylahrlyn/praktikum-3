PIN = '2015'
kesempatan = 3

for i in range (kesempatan):
	pin = input('masukkan 4 digit terakhir NIM Anda sebagai PIN: ')
	if pin == PIN:
		break
	else:
		print('PIN Anda salah! kesempatan memasukkan ulang pin:', kesempatan - (i+1))
else:
	print('Anda salah memasukkan PIN lebih dari 3 kali. Program berhenti.')
	exit()

list_film = {
	1:('Spirited Away', 37000),
	2:('My Neighbor Totoro', 45000),
	3:('How To Train Your Dragon', 40000),
	4:('When Marnie Was There', 35000),
}

total_keseluruhan=0 

while True:
	print(' ')
	print('----LIST FILM YANG TERSEDIA SAAT INI----')
	for kode, (film, harga) in (list_film).items():
		print(kode, film,'- harga:Rp',harga,)
		
	print(' ')	
	pilih = int(input ('masukkan list film yang ingin Anda tonton: '))
	print(' ')
	if pilih in list_film:
			film, harga = list_film [pilih]
			print('Judul film:',film)
			print('Harga:Rp',harga)
			jumlah_tiket_yang_dibeli=int(input('jumlah tiket yang Anda pesan: '))
			total=jumlah_tiket_yang_dibeli*harga
			print('total harga tiket: ',total)
			total_keseluruhan+=total
	else:
		print('PILIHAN TIDAK TERSEDIA!')
		continue
		print(' ')

	ulang = input('apakah ingin melakukan transaksi lagi? (ya/tidak): ').lower()
	if ulang != 'ya':
			print(' ')
			print('total harga tiket Anda adalah: ',total_keseluruhan)
			print('terimakasih atas transaksi Anda kali ini!')
			break