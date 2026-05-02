from django.db import models
from django.urls import reverse
from django.core.validators import MinLengthValidator
from django.conf import settings

class PublishedManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(is_published=Service.Status.PUBLISHED)

class Service(models.Model):
    published = PublishedManager()
    
    class Status(models.IntegerChoices):
        DRAFT = 0, 'Черновик'
        PUBLISHED = 1, 'Опубликовано'
    
    title = models.CharField(max_length=255, verbose_name="Название услуги")
    slug = models.SlugField(max_length=255, db_index=True, unique=True, verbose_name="URL",validators=[MinLengthValidator(3, message="Минимум 3 символа")])
    description = models.TextField(blank=True, verbose_name="Описание")
    price = models.CharField(max_length=100, verbose_name="Стоимость")
    price_from = models.BooleanField(default=True, verbose_name="Цена от")
    image = models.ImageField(upload_to='services/', blank=True, null=True, verbose_name="Изображение")
    time_create = models.DateTimeField(auto_now_add=True, verbose_name="Время создания")
    time_update = models.DateTimeField(auto_now=True, verbose_name="Время обновления")
    is_published = models.IntegerField(choices=Status.choices, default=Status.DRAFT, verbose_name="Статус")
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, related_name='services', verbose_name="Автор")
    
    objects = models.Manager()
    
    class Meta:
        ordering = ['time_create']
        verbose_name = "Услуга"
        verbose_name_plural = "Услуги"
        indexes = [
            models.Index(fields=['time_create']),
        ]
    
    def get_absolute_url(self):
        return reverse('service_detail', kwargs={'service_slug': self.slug})
    
    def __str__(self):
        return self.title
    
    cat = models.ForeignKey('Category', on_delete=models.PROTECT, related_name='services', verbose_name="Категория")
    tags = models.ManyToManyField('TagPost', related_name='services', blank=True, verbose_name="Теги")
    
class Category(models.Model):
    name = models.CharField(max_length=100, db_index=True, verbose_name="Название категории")
    slug = models.SlugField(max_length=255, unique=True, db_index=True, verbose_name="URL")

    class Meta:
        verbose_name = "Категория"
        verbose_name_plural = "Категории"
        ordering = ['name']

    def get_absolute_url(self):
        from django.urls import reverse
        return reverse('category', kwargs={'cat_slug': self.slug})

    def __str__(self):
        return self.name

class TagPost(models.Model):
    tag = models.CharField(max_length=100, db_index=True, verbose_name="Тег")
    slug = models.SlugField(max_length=255, unique=True, db_index=True, verbose_name="URL")

    class Meta:
        verbose_name = "Тег"
        verbose_name_plural = "Теги"
        ordering = ['tag']

    def get_absolute_url(self):
        from django.urls import reverse
        return reverse('tag', kwargs={'tag_slug': self.slug})

    def __str__(self):
        return self.tag