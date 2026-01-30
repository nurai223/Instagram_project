from .models import Post, Hashtag
from django_filters import  FilterSet

class HashtagFilter(FilterSet):
    class Meta:
        model = Hashtag
        fields = {
            'name':['exact'],

        }

class PostFilter(FilterSet):
    class Meta:
        model = Post
        fields = {
            'created_date': ['gt', 'lt'],
            'hashtags':['exact'],


        }