# django rest framework views
from rest_framework.decorators import api_view
from rest_framework.response import Response
from Magazine.models import Author, AuthorProfile, Book, Genre
from Magazine.serializers import (
    AuthorProfileSerializer,
    BookSerializer,
    AuthorSerializer,
    GenreSerializer,
)
from rest_framework import status
from rest_framework.views import APIView
from rest_framework.viewsets import ModelViewSet
from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView
from rest_framework.decorators import action
from rest_framework.pagination import PageNumberPagination


@api_view(["GET", "POST"])
def author_ops(request):
    if request.method == "GET":
        authors = Author.objects.all()
        serializer = AuthorSerializer(authors, many=True)
        return Response(serializer.data)

    elif request.method == "POST":
        print("received payload ", request.data)
        serializer = AuthorSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# update and delete functions
@api_view(["GET", "PUT", "DELETE"])
def author_detail_ops(request, pk):
    try:
        author = Author.objects.get(id=pk)
    except Author.DoesNotExist:
        return Response(
            {"message": "author not found"}, status=status.HTTP_404_NOT_FOUND
        )

    if request.method == "PUT":
        serializer = AuthorSerializer(author, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_202_ACCEPTED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == "DELETE":
        author.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    elif request.method == "GET":
        # returning Author profile too
        profile_instance = AuthorProfile.objects.get(author=author)
        profile_serializer = AuthorProfileSerializer(profile_instance)
        author.profile = profile_serializer.data
        print("author profile ", profile_serializer.data)
        serializer = AuthorSerializer(author)
        print("author base detail ", serializer.data)
        full_bio = serializer.data
        full_bio["profile"] = profile_serializer.data
        return Response(full_bio, status=status.HTTP_200_OK)


class BookView(APIView):
    def get(self, request, pk=None):
        paginator = PageNumberPagination()
        paginator.page_size = 2
        if pk:
            try:
                book = Book.objects.get(id=pk)
            except Book.DoesNotExist:
                return Response(
                    {"message": "book not found"}, status=status.HTTP_404_NOT_FOUND
                )
            serializer = BookSerializer(book)
            return Response(serializer.data)

        books = Book.objects.all()
        result_page = paginator.paginate_queryset(books, request)
        serializer = BookSerializer(result_page, many=True)
        return paginator.get_paginated_response(serializer.data)

    def post(self, request):
        print("received_payload ", request.data)
        serializer = BookSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def put(self, request, pk):
        print("received payload ", request.data)
        try:
            book = Book.objects.get(id=pk)
        except Book.DoesNotExist:
            return Response(
                {"message": "book not found"}, status=status.HTTP_404_NOT_FOUND
            )

        serializer = BookSerializer(book, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_202_ACCEPTED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        try:
            book = Book.objects.get(id=pk)
        except Book.DoesNotExist:
            return Response(
                {"message": "book not found"}, status=status.HTTP_404_NOT_FOUND
            )

        book.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


class AuthorProfileViewset(ModelViewSet):
    queryset = AuthorProfile.objects.all()
    serializer_class = AuthorProfileSerializer

    # listing out all the books details action method
    @action(methods=["get"], detail=True, url_path="books")
    def get_books(self, request, pk=None):
        try:
            profile = AuthorProfile.objects.get(id=pk)
        except AuthorProfile.DoesNotExist:
            return Response(
                {"message": "author profile not found"},
                status=status.HTTP_404_NOT_FOUND,
            )

        author_instance = profile.author
        # books = (
        #     author_instance.books.all()
        # )  # using the reverse mapping retrive all the books for the author
        books = Book.objects.filter(author=author_instance)
        serializer = BookSerializer(books, many=True)
        # return Response(serializer.data)
        # displaying with author details
        return Response(
            {
                "author": AuthorSerializer(author_instance).data,
                "books": serializer.data,
            }
        )


class GenreCreateView(ListCreateAPIView):
    """
    Genric Views == it is a class based view with built in logic for common
    operations like get(), create(), update(),delete() as readymad methods
    """

    queryset = Genre.objects.all()  # model
    serializer_class = GenreSerializer  # serialization


class GenreDetailView(RetrieveUpdateDestroyAPIView):
    queryset = Genre.objects.all()
    serializer_class = GenreSerializer
