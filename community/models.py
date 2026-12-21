from django.db import models


class Chief(models.Model):
    name = models.CharField(max_length=150)
    position = models.CharField(max_length=150)
    image = models.ImageField(upload_to="chiefs/", blank=True, null=True)
    order = models.PositiveIntegerField(default=0, help_text="Lower numbers appear first in the carousel.")

    class Meta:
        ordering = ["order", "name"]

    def __str__(self):
        return f"{self.name} ({self.position})"


class Product(models.Model):
    name = models.CharField(max_length=150)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    contact = models.CharField(max_length=50)
    image = models.ImageField(upload_to="products/", blank=True, null=True)
    posted_at = models.DateTimeField(auto_now_add=True)
    is_published = models.BooleanField(default=True, help_text="Uncheck to hide until payment is confirmed.")

    class Meta:
        ordering = ["-posted_at"]

    def __str__(self):
        return self.name


class NewsArticle(models.Model):
    title = models.CharField(max_length=200)
    summary = models.CharField(max_length=300)
    body = models.TextField()
    image = models.ImageField(upload_to="news/", blank=True, null=True)
    published_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-published_at"]

    def __str__(self):
        return self.title


class NewsComment(models.Model):
    article = models.ForeignKey(NewsArticle, related_name="comments", on_delete=models.CASCADE)
    parent = models.ForeignKey(
        "self", related_name="replies", on_delete=models.CASCADE, blank=True, null=True
    )
    author = models.CharField(max_length=100)
    message = models.TextField()
    posted_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["posted_at"]

    def __str__(self):
        return f"{self.author}: {self.message[:40]}"


class CommunityEvent(models.Model):
    title = models.CharField(max_length=150)
    description = models.TextField()
    location = models.CharField(max_length=150)
    date = models.DateTimeField()
    image = models.ImageField(upload_to="events/", blank=True, null=True)

    class Meta:
        ordering = ["date"]

    def __str__(self):
        return self.title
