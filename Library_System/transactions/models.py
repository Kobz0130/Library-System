from django.db import models
from books.models import Book
from members.models import Member
from datetime import timedelta
from django.utils.timezone import now

class Transaction(models.Model):
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    member = models.ForeignKey(Member, on_delete=models.CASCADE)
    borrow_date = models.DateField(auto_now_add=True)
    due_date = models.DateField()
    return_date = models.DateField(null=True, blank=True)

    def save(self, *args, **kwargs):
        if not self.due_date:
            self.due_date = now().date() + timedelta(days=7)
        super().save(*args, **kwargs)