from django.contrib import admin
from .models import (
    Category,
    Article,
    OrganizationProfile,
    BoardMember,
    OfficeLocation
)


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug')
    search_fields = ('name',)


@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = (
        'title',
        'category',
        'author',
        'status',
        'published_at'
    )

    list_filter = ('status', 'category')
    search_fields = ('title', 'content', 'author')
    prepopulated_fields = {'slug': ('title',)}


@admin.register(OrganizationProfile)
class OrganizationAdmin(admin.ModelAdmin):
    list_display = ('name',)


@admin.register(BoardMember)
class BoardMemberAdmin(admin.ModelAdmin):
    list_display = ('name', 'position', 'period')
    list_editable = ('position',)
    ordering = ('order',)


@admin.register(OfficeLocation)
class OfficeLocationAdmin(admin.ModelAdmin):
    list_display = ('address',)


admin.site.site_header = "ARRASAIL Administration"
admin.site.site_title = "ARRASAIL Admin"
admin.site.index_title = "Pengelolaan Portal Berita ARRASAIL"


# Register your models here.
