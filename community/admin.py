from django.contrib import admin

from .models import Chief, CommunityEvent, NewsArticle, NewsComment, Product


@admin.register(Chief)
class ChiefAdmin(admin.ModelAdmin):
    list_display = ("name", "position", "order")
    list_editable = ("order",)
    search_fields = ("name", "position")
    ordering = ("order", "name")


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("name", "price", "contact", "posted_at", "is_published")
    list_editable = ("is_published",)
    list_filter = ("is_published",)
    search_fields = ("name", "contact")


class NewsCommentInline(admin.TabularInline):
    model = NewsComment
    extra = 0
    fields = ("author", "message", "parent", "posted_at")
    readonly_fields = ("posted_at",)


@admin.register(NewsArticle)
class NewsArticleAdmin(admin.ModelAdmin):
    list_display = ("title", "published_at")
    search_fields = ("title", "summary", "body")
    inlines = [NewsCommentInline]


@admin.register(NewsComment)
class NewsCommentAdmin(admin.ModelAdmin):
    list_display = ("article", "author", "message", "parent", "posted_at")
    list_filter = ("article",)
    search_fields = ("author", "message")


@admin.register(CommunityEvent)
class CommunityEventAdmin(admin.ModelAdmin):
    list_display = ("title", "date", "location")
    search_fields = ("title", "location", "description")
    ordering = ("date",)
