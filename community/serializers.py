from rest_framework import serializers

from .models import Chief, CommunityEvent, NewsArticle, NewsComment, Product


class ImageUrlMixin(serializers.Serializer):
    image_url = serializers.SerializerMethodField()

    def get_image_url(self, obj):
        request = self.context.get("request")
        if obj.image and request:
            return request.build_absolute_uri(obj.image.url)
        return None


class ChiefSerializer(ImageUrlMixin, serializers.ModelSerializer):
    class Meta:
        model = Chief
        fields = ["id", "name", "position", "image", "image_url", "order"]
        extra_kwargs = {"image": {"write_only": True, "required": False}}


class ProductSerializer(ImageUrlMixin, serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = ["id", "name", "price", "contact", "image", "image_url", "posted_at"]
        extra_kwargs = {"image": {"write_only": True, "required": False}}


class NewsCommentSerializer(serializers.ModelSerializer):
    replies = serializers.SerializerMethodField()

    class Meta:
        model = NewsComment
        fields = ["id", "author", "message", "posted_at", "replies"]

    def get_replies(self, obj):
        return NewsCommentSerializer(obj.replies.all(), many=True, context=self.context).data


class NewsCommentWriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = NewsComment
        fields = ["author", "message", "parent"]


class NewsArticleSerializer(ImageUrlMixin, serializers.ModelSerializer):
    comments = serializers.SerializerMethodField()

    class Meta:
        model = NewsArticle
        fields = ["id", "title", "summary", "body", "image", "image_url", "published_at", "comments"]
        extra_kwargs = {"image": {"write_only": True, "required": False}}

    def get_comments(self, obj):
        top_level = obj.comments.filter(parent__isnull=True)
        return NewsCommentSerializer(top_level, many=True, context=self.context).data


class EventSerializer(ImageUrlMixin, serializers.ModelSerializer):
    class Meta:
        model = CommunityEvent
        fields = ["id", "title", "description", "location", "date", "image", "image_url"]
        extra_kwargs = {"image": {"write_only": True, "required": False}}
