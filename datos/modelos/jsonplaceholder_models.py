"""Modelos Peewee del esquema JsonPlaceholder indicado en la guía docente."""

from peewee import (
    AutoField,
    BooleanField,
    CharField,
    DecimalField,
    ForeignKeyField,
    Model,
    TextField,
)

from datos.jsonplaceholder_conexion import conectar_jsonplaceholder


base_datos = conectar_jsonplaceholder()


class BaseJsonPlaceholderModel(Model):
    class Meta:
        database = base_datos


class Geo(BaseJsonPlaceholderModel):
    id = AutoField()
    lat = DecimalField(max_digits=10, decimal_places=4)
    lng = DecimalField(max_digits=10, decimal_places=4)

    class Meta:
        table_name = "geos"


class Address(BaseJsonPlaceholderModel):
    id = AutoField()
    street = CharField(max_length=50)
    suite = CharField(max_length=25)
    city = CharField(max_length=50)
    zipcode = CharField(max_length=20)
    geo = ForeignKeyField(Geo, backref="addresses", column_name="geo_id", on_delete="RESTRICT")

    class Meta:
        table_name = "addresses"


class Company(BaseJsonPlaceholderModel):
    id = AutoField()
    name = CharField(max_length=50)
    catch_phrase = TextField(column_name="catchPhrase")
    bs = CharField(max_length=255)

    class Meta:
        table_name = "companies"


class User(BaseJsonPlaceholderModel):
    id = AutoField()
    name = CharField(max_length=50)
    username = CharField(max_length=25)
    email = CharField(max_length=255)
    address = ForeignKeyField(Address, backref="users", column_name="address_id", on_delete="RESTRICT")
    phone = CharField(max_length=50)
    website = CharField(max_length=2048)
    company = ForeignKeyField(Company, backref="users", column_name="company_id", on_delete="RESTRICT")

    class Meta:
        table_name = "users"


class Post(BaseJsonPlaceholderModel):
    id = AutoField()
    title = CharField(max_length=255)
    body = TextField()
    user = ForeignKeyField(User, backref="posts", column_name="user_id", on_delete="RESTRICT")

    class Meta:
        table_name = "posts"


class Comment(BaseJsonPlaceholderModel):
    id = AutoField()
    name = CharField(max_length=100)
    email = CharField(max_length=255)
    body = TextField()
    post = ForeignKeyField(Post, backref="comments", column_name="post_id", on_delete="RESTRICT")

    class Meta:
        table_name = "comments"


class Album(BaseJsonPlaceholderModel):
    id = AutoField()
    title = CharField(max_length=255)
    user = ForeignKeyField(User, backref="albums", column_name="user_id", on_delete="RESTRICT")

    class Meta:
        table_name = "albums"


class Photo(BaseJsonPlaceholderModel):
    id = AutoField()
    title = CharField(max_length=255)
    url = CharField(max_length=2048)
    thumbnail_url = CharField(max_length=2048, column_name="thumbnailUrl")
    album = ForeignKeyField(Album, backref="photos", column_name="album_id", on_delete="RESTRICT")

    class Meta:
        table_name = "photos"


class Todo(BaseJsonPlaceholderModel):
    id = AutoField()
    title = CharField(max_length=255)
    completed = BooleanField()
    user = ForeignKeyField(User, backref="todos", column_name="user_id", null=True, on_delete="RESTRICT")

    class Meta:
        table_name = "todos"


JSONPLACEHOLDER_MODELOS = [
    Geo,
    Address,
    Company,
    User,
    Post,
    Comment,
    Album,
    Photo,
    Todo,
]
