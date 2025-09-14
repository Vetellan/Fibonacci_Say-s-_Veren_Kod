ğ = int(input("Fibonaccisini Öğrenmek İstediğin Sayı? \n"))     #Kullanıcıdan sayı alıp değişkene atıyoruz bu sayıyı.

a, b = 0, 1                                                     #Fibonacci Başlangıcı için ilk 2 değişkeni atamamız gerekiyor bu şekilde.

for i in range(ğ):                                              #Burada "girilen değişken kadar döngüyü sürdür" demiş oluyoruz.
    print(a)
    a,b = b, a + b                                              #Burada da döngüyü her tur ilerletebilmek için a'yı ve b'yi her tur değiştiriyoruz.




#Fonksiyon Halinde Yapmak İçin:


def fibonacci(ğ):
    a, b = 0 ,1                                                 #Başlangıç sayıları tanımlamaca
    for i in range(ğ):                                          #Girilen sayı kadar fibonacci üretmek için for döngüsü
        print(a)                                                #a eski b oluyor, b de toplamlar olduğu için fibonacciyi elde ediyoruz.
        a, b = b, a+b                                           #a eski b olsun, b de a+b olsun ki fibonacci verisi elde edelim.
                                                                #Buraya reklam verebilirsiniz.
ğ = int(input("Fibonaccisini Öğrenmek İstediğin Sayı? \n"))     #İnput'u fonksiyon dışında alıyoruz.
fibonacci(ğ)                                                    #Fonksiyonu çağırmazsak kod çalışmaz.
