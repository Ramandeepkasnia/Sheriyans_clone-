from django.db import models
from django.utils.text import slugify


class Course(models.Model):
    title = models.CharField(max_length=255)
    slug = models.SlugField(unique=True, blank=True)

    description = models.TextField(blank=True)  # ✅ ADD THIS

    thumbnail = models.ImageField(upload_to="courses/")
    language = models.CharField(max_length=50)

    tag = models.CharField(max_length=50, blank=True)
    is_live = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)

    original_price = models.IntegerField()
    discounted_price = models.IntegerField()
    discount_text = models.CharField(max_length=50, default="Limited Time Discount")

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title
    

    @property
    def discount_percent(self):
        if self.original_price > self.discounted_price:
            return int(
                ((self.original_price - self.discounted_price)
                / self.original_price) * 100
            )
        return 0
