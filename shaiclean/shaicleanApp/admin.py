from django.contrib import admin
from django.contrib.admin import SimpleListFilter
from .models import Service, Category, TagPost
from django.utils.html import format_html


class PriceFilter(SimpleListFilter):
    title = 'Стоимость'
    parameter_name = 'price_range'
    
    def lookups(self, request, model_admin):
        return [
            ('cheap', 'До 5000 ₽'),
            ('medium', '5000 - 15000 ₽'),
            ('expensive', 'От 15000 ₽'),
        ]
    
    def queryset(self, request, queryset):
        if self.value() == 'cheap':
            return queryset.filter(price__regex=r'^\d+$', price__lte='5000')
        if self.value() == 'medium':
            return queryset.filter(price__regex=r'^\d+$', price__gte='5000', price__lte='15000')
        if self.value() == 'expensive':
            return queryset.filter(price__regex=r'^\d+$', price__gte='15000')
        return queryset


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'image_preview', 'price', 'is_published', 'time_create', 'cat', 'brief_info')
    list_display_links = ('id', 'title')
    list_editable = ('is_published',)
    ordering = ('-time_create', 'title')
    search_fields = ('title', 'description', 'cat__name')
    list_filter = ('is_published', 'cat', 'time_create', PriceFilter)
    list_per_page = 10
    prepopulated_fields = {'slug': ('title',)}
    filter_horizontal = ('tags',)
    autocomplete_fields = ('cat',)
    readonly_fields = ('time_create', 'time_update')
    actions = ['set_published', 'set_draft']
    fieldsets = (
        ('Основная информация', {
            'fields': ('title', 'slug', 'description', 'image')
        }),
        ('Цена и статус', {
            'fields': ('price', 'price_from', 'is_published'),
        }),
        ('Категории и теги', {
            'fields': ('cat', 'tags'),
        }),
        ('Даты', {
            'fields': ('time_create', 'time_update'),
            'classes': ('collapse',),
        }),
    )
    
    @admin.display(description="Краткое описание")
    def brief_info(self, obj: Service):
        if obj.description:
            desc = obj.description[:50] + '...' if len(obj.description) > 50 else obj.description
            return desc
        return "Нет описания"
    
    @admin.action(description="✅ Опубликовать выбранные услуги")
    def set_published(self, request, queryset):
        count = queryset.update(is_published=Service.Status.PUBLISHED)
        self.message_user(request, f"✅ Опубликовано {count} услуг(а/и).")
    
    @admin.action(description="📝 Снять с публикации выбранные услуги")
    def set_draft(self, request, queryset):
        count = queryset.update(is_published=Service.Status.DRAFT)
        self.message_user(request, f"📝 {count} услуг(а/и) сняты с публикации.")

    @admin.display(description="Иконка", ordering='image')
    def image_preview(self, obj):
        if obj and obj.image and obj.image.url:
            return format_html(
                '<img src="{}" style="width: 50px; height: 50px; object-fit: cover; border-radius: 8px;" />',
                obj.image.url
            )
        return "🧹"


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'slug')
    list_display_links = ('id', 'name')
    search_fields = ('name',)
    prepopulated_fields = {'slug': ('name',)}
    ordering = ('name',)


@admin.register(TagPost)
class TagPostAdmin(admin.ModelAdmin):
    list_display = ('id', 'tag', 'slug')
    list_display_links = ('id', 'tag')
    search_fields = ('tag',)
    prepopulated_fields = {'slug': ('tag',)}
    ordering = ('tag',)

if not admin.site.is_registered(Service):
    admin.site.register(Service, ServiceAdmin)