from django.urls import path, include
from Magazine.views import (
    author_ops,
    author_detail_ops,
    BookView,
    AuthorProfileViewset,
    GenreCreateView,
    GenreDetailView,
)
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register("profile", AuthorProfileViewset)

urlpatterns = [
    path("authors/", author_ops, name="author-operations"),
    path("authors/<int:pk>/", author_detail_ops, name="author-detail-operations"),
    path("books/", BookView.as_view(), name="book-list"),
    path("books/<int:pk>", BookView.as_view(), name="book-list"),
    path("", include(router.urls)),
    path("genres/", GenreCreateView.as_view(), name="genre-create"),
    path("genres/<int:pk>/", GenreDetailView.as_view(), name="genre-detail"),
]
