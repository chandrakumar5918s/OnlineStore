from rest_framework.serializers import ModelSerializer, SerializerMethodField
from Magazine.models import Author, AuthorProfile, Book, Genre


class AuthorProfileSerializer(ModelSerializer):
    # bringing author details
    author_details = SerializerMethodField()

    def get_author_details(self, obj):
        author_instance = obj.author
        return {"name": author_instance.name, "bio": author_instance.bio}

    class Meta:
        model = AuthorProfile
        fields = "__all__"


class BookSerializer(ModelSerializer):
    class Meta:
        model = Book
        fields = "__all__"


class AuthorSerializer(ModelSerializer):
    class Meta:
        model = Author
        fields = ["name", "bio"]


class GenreSerializer(ModelSerializer):
    class Meta:
        model = Genre
        fields = "__all__"
