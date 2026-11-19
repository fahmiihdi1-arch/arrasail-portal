from django.db import models
from django.utils.text import slugify

class Category(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True, blank=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name

class Article(models.Model):
    STATUS_CHOICES = [
        ('draft', 'Draft'),
        ('published', 'Published'),
    ]

    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True, blank=True)

    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    author = models.CharField(max_length=100)

    image = models.ImageField(
        upload_to='news/',
        blank=True,
        null=True
    )

    content = models.TextField()

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='draft'
    )

    created_at = models.DateTimeField(auto_now_add=True)
    published_at = models.DateTimeField(
        null=True,
        blank=True
    )

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)

        super().save(*args, **kwargs)

    def __str__(self):
        return self.title


class OrganizationProfile(models.Model):
    name = models.CharField(max_length=150)
    description = models.TextField()
    history = models.TextField(blank=True)
    vision = models.TextField(blank=True)
    mission = models.TextField(blank=True)

    logo = models.ImageField(
        upload_to='organization/',
        blank=True,
        null=True
    )

    def __str__(self):
        return self.name


class BoardMember(models.Model):
    name = models.CharField(max_length=150)
    position = models.CharField(max_length=100)
    period = models.CharField(max_length=50)

    photo = models.ImageField(
        upload_to='board/',
        blank=True,
        null=True
    )

    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f"{self.name} - {self.position}"


class OfficeLocation(models.Model):
    address = models.TextField()
    map_url = models.URLField(blank=True)

    def __str__(self):
        return "Lokasi Kantor ARRASAIL"

# Create your models here.
