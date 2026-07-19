import os

class GymInformation:
    FILE_NAME="members.txt"
    def __init__(self):
        if not os.path.exists(self.FILE_NAME):#böyle bir dosyam varsa burası çalışmaycak alt satırda yazdığım kod ile yoksa açılacak
            with open(self.FILE_NAME,"w",encoding="utf-8") as f:
                pass
    
    def add_member(self,firstname,lastname,phone,period):
        with open(self.FILE_NAME,"a",encoding="utf-8") as f: #a dosyayı ekleme modunda aç demek
            f.write(f"{firstname},{lastname},{phone},{period}\n")
        print(f"{firstname} {lastname} has been added to the sport information")

    def list_member(self):
        with open(self.FILE_NAME,"r",encoding="utf-8") as f:
            lines=f.readlines() #çok satırda dosya olacagı için variable olusturduk
            if not lines:#lines kısmı boş ise
                print("The sport information is empty")
            else:
                print("\nGym Information:")
                for line in lines:
                    firstname,lastname,phone,period=line.strip().split(",")
                    print(f"{firstname} {lastname} - {phone} {period}")
    
    def delete_member(self,Uphone):
        with open(self.FILE_NAME,"r",encoding="utf-8") as f:
            lines=f.readlines()
        contact_found=False
        with open(self.FILE_NAME,"w",encoding="utf-8") as f:
            for line in lines:
                firstname,lastname,phone,period=line.strip().split(",")
                if(phone != Uphone):
                    f.write(line)
                else:
                    contact_found=True
        if (contact_found):
            print(f"Contact phone {Uphone} has been deleted from the gym information")
        else:
            print(f"No contact phone {Uphone} was found")