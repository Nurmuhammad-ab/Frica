from django.db import models

# Kategoriya modeli
class Category(models.Model):
    title = models.CharField(max_length=200)
    img1 = models.ImageField(upload_to='Category/')
    img2 = models.ImageField(upload_to='Category/')
    def __str__(self):
        return self.title

# Kompaniya modeli
class Company(models.Model):
    name = models.CharField(max_length=200)
    manzil = models.TextField()
    nomer = models.CharField(max_length=200)

class Computer(models.Model):
    name=models.CharField(max_length=20)
    img=models.ImageField(upload_to='Company/')
    narxi=models.DecimalField(max_digits=20, decimal_places=2)
    def __str__ (self):
        return self.name




class Product(models.Model):
    name = models.CharField(max_length=30)
    img = models.ImageField(upload_to='Product/')
    narxi = models.DecimalField(max_digits=20, decimal_places=2)
    company = models.ForeignKey(Company, on_delete=models.CASCADE)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    chegirma = models.IntegerField()
    chegirma_narxi = models.DecimalField(max_digits=20, decimal_places=2, null=True, blank=True)

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if self.chegirma > 0:
            self.chegirma_narxi = self.narxi - (self.narxi / 100 * self.chegirma)
        else:
            self.chegirma_narxi = self.narxi
        super(Product, self).save(*args, **kwargs)
