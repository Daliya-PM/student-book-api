from rest_framework import serializers
from .models import Book

class BookSerializer(serializers.ModelSerializer):
    class Meta:
        fields="__all__"
        model=Book
        read_only_fields=["id"]

    def validate_pages(self,value):
        if value<1 or value>10000:
            raise serializers.ValidationError("Pages must be between 1 and 10000")
        return value

    def validate_published_year(self,value):
        if value<1500 or value>2025:
            raise serializers.ValidationError("Published year looks invalid")
        return value


