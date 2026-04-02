import json
from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from Magazine.models import Book, AuthorProfile
from datetime import datetime
import csv


# backup file location
BACKUP_FILE = "book_backup.csv"

# author backup
BACKUP_FILE1 = "authorprofile.json"


# taking the dictionary record and inserting into csv file
def append_to_csv(record):
    fieldnames = [
        "id",
        "title",
        "summary",
        "author_id",
        "published_date",
        "number_of_pages",
        "timestamp",
    ]
    with open(BACKUP_FILE, mode="a", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writerow(record)


# signal function
@receiver(post_save, sender=Book)
def backup_book_on_create(sender, instance, created, **kwargs):
    record = {
        "id": instance.id,
        "title": instance.title,
        "summary": instance.summary,
        "author_id": instance.author.id,
        "published_date": (
            instance.published_date.isoformat() if instance.published_date else None
        ),
        "number_of_pages": instance.number_of_pages,
        "timestamp": datetime.now().isoformat(),
    }
    append_to_csv(record)


# taking the dictionary record and inserting into json file
def append_to_json(record):
    with open(BACKUP_FILE1, mode="a") as file:
        json.dump(record, file)
        file.write("\n")


# signal for deleting author profile
@receiver(post_delete, sender=AuthorProfile)
def backup_author_on_delete(sender, instance, **kwargs):
    record = {
        "id": instance.id,
        "name": instance.author.name,
        "bio": instance.author.bio,
        "website": instance.website,
        "fullname": instance.fullname,
        "address": instance.address,
        "timestamp": datetime.now().isoformat(),
    }
    append_to_json(record)
