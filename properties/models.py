from django.db import models
from django.contrib.auth.models import User

class District(models.Model):
    name = models.CharField(max_length=100, verbose_name="Назва району")

    def __str__(self):
        return self.name

class Property(models.Model):
    TYPES = [('flat', 'Квартира'), ('house', 'Будинок')]
    title = models.CharField(max_length=200, verbose_name="Назва")
    description = models.TextField(verbose_name="Опис")
    prop_type = models.CharField(max_length=10, choices=TYPES, verbose_name="Тип")
    address = models.CharField(max_length=255, verbose_name="Адреса")
    price = models.DecimalField(max_digits=12, decimal_places=2, verbose_name="Ціна")
    district = models.ForeignKey(District, on_delete=models.CASCADE, verbose_name="Район")
    image = models.ImageField(upload_to='properties_images/', blank=True, null=True, verbose_name="Фото")

    def __str__(self):
        return self.title

class PropertyDetails(models.Model):
    property = models.OneToOneField(Property, on_delete=models.CASCADE, related_name='details')
    cadastral_number = models.CharField(max_length=50, verbose_name="Кадастровий номер")
    area = models.FloatField(verbose_name="Площа (кв.м)")
    rooms = models.IntegerField(verbose_name="Кількість кімнат")

class Apartment(models.Model):
    property = models.ForeignKey(Property, on_delete=models.CASCADE, related_name='apartments')
    number = models.CharField("№ Квартири", max_length=10)
    floor = models.IntegerField("Поверх")
    rooms = models.IntegerField("Кімнат")
    area = models.FloatField("Площа м²")
    price = models.DecimalField("Ціна", max_digits=12, decimal_places=2)
    
    # ДОДАЄМО НОВІ ПОЛЯ:
    description = models.TextField("Опис (що вбудовано, який ремонт)", blank=True)
    has_balcony = models.BooleanField("Є балкон?", default=False)
    is_available = models.BooleanField("Вільна для продажу", default=True)

    def __str__(self):
        return f"Кв. {self.number} - {self.property.title}"
class Comment(models.Model):
    property = models.ForeignKey(Property, on_delete=models.CASCADE, related_name='comments')
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    content = models.TextField(verbose_name="Відгук")
    created_at = models.DateTimeField(auto_now_add=True)