from django.db import models

# Create your models here.
class ItemList(models.Model):
    Category_name=models.CharField(max_length=15)
    
    
    
    def __str__(self):
        return self.Category_name
    



class  Item(models.Model):
    Item_name=models.CharField(max_length=25)
    description=models.TextField(blank=False)
    price=models.IntegerField()
    Category=models.ForeignKey(ItemList,related_name='Name',on_delete=models.CASCADE)
    Image=models.ImageField(upload_to='Items/')
    
    
    
    
    
    def __str__(self):
        return self.Item_name

    


class AboutUs(models.Model):
    Description=models.TextField(blank=False)
    
   


class Feedback(models.Model):
     User_name=models.CharField(max_length=15)
     
     Description=models.TextField(blank=False)
     Rating=models.IntegerField()
     Image=models.ImageField(upload_to='Items/',blank=True)
     
     def __str__(self):
        return self.User_name
    
    

class BookTable(models.Model):
    Name=models.CharField(max_length=40)
    Phone_number=models.IntegerField()
    Total_person=models.IntegerField()
    Email = models.EmailField(default='example@email.com')

    Booking_date=models.DateField()
    
    def __str__(self):
        return self.Name
    
    
    
    # http://127.0.0.1:8000/admin/Base_App/item/add/
    