# app/models.py
from tortoise import fields, models
from tortoise.models import Model
from datetime import datetime

class User(Model):
    id = fields.IntField(pk=True)
    username = fields.CharField(max_length=50, unique=True, index=True)
    email = fields.CharField(max_length=255, unique=True, index=True, null=True)
    password_hash = fields.CharField(max_length=255)  # store hashed password
    created_at = fields.DatetimeField(auto_now_add=True)

    flashcards: fields.ReverseRelation["Flashcard"]

    class Meta:
        table = "users"

class Category(Model):
    id = fields.IntField(pk=True)
    name = fields.CharField(max_length=100, unique=True, index=True)

    flashcards: fields.ReverseRelation["Flashcard"]

    class Meta:
        table = "categories"

class Flashcard(Model):
    id = fields.IntField(pk=True)
    front_text = fields.TextField()
    back_text = fields.TextField()
    category = fields.ForeignKeyField("models.Category", related_name="flashcards", null=True)
    owner = fields.ForeignKeyField("models.User", related_name="flashcards", null=True)  # optional owner
    created_at = fields.DatetimeField(auto_now_add=True)
    updated_at = fields.DatetimeField(auto_now=True)

    class Meta:
        table = "flashcards"
