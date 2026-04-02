from django.contrib import admin
from .models import Author, AuthorProfile, Book, Genre

# Register your models here.


class BookAdmin(admin.ModelAdmin):
    # function pulls name of the author
    def author_name(self, obj):
        return obj.author.name

    list_display = ("title", "author_name", "published_date", "number_of_pages")
    search_fields = ("title", "author__name")
    list_filter = ("published_date",)
    list_editable = ("published_date", "number_of_pages")

    # defining fieldssets
    fieldsets = (
        ("primary info  ", {"fields": ("title", "author")}),
        (
            "Additional Info",
            {"fields": ("summary", "published_date", "number_of_pages")},
        ),
    )


admin.site.register(Author)
admin.site.register(AuthorProfile)
admin.site.register(Book, BookAdmin)
admin.site.register(Genre)
