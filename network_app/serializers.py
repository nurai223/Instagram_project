from .models import *
from rest_framework import serializers
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate

class UserProfileRegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['username', 'email', 'password', 'first_name', 'last_name'
                  ]
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = UserProfile.objects.create_user(**validated_data)
        return user


class UserProfileLoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(**data)
        if user and user.is_active:
            return user
        raise serializers.ValidationError("Неверные учетные данные")

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }


class UserProfileListSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['id', 'username', 'user_image']


class UserProfileDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields =[
            'id', 'username', 'email',
            'user_image', 'bio', 'user_network',
            'date_joined'
        ]



class FollowSerializer(serializers.ModelSerializer):
    class Meta:
        model = Follow
        fields =  ['id', 'follower', 'following']
        read_only_fields = ['follower',]

class HashtagSerializer(serializers.ModelSerializer):
    class Meta:
        model = Hashtag
        fields = ['id', 'name']

class ContentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Content
        fields = ['id', 'file']

class PostListSerializer(serializers.ModelSerializer):
    user = UserProfileListSerializer(read_only=True)
    count_like = serializers.SerializerMethodField()


    class Meta:
        model = Post
        fields = ['id', 'user', 'description', 'created_date','count_like']

    def get_count_like(self, obj):
        return obj.get_count_like()


class PostDetailSerializer(serializers.ModelSerializer):
    user = UserProfileDetailSerializer(read_only=True)
    hashtags = HashtagSerializer(many=True, read_only=True)
    contents = ContentSerializer(many=True, read_only=True)
    count_like = serializers.SerializerMethodField()

    class Meta:
        model = Post
        fields = [
            'id', 'user', 'description',
            'hashtags', 'contents',
            'created_date','count_like'
        ]

    def get_count_like(self, obj):
        return obj.get_count_like()

class PostLikeSerializer(serializers.ModelSerializer):
    class Meta:
        model = PostLike
        fields = ['id', 'user', 'post', 'like']

class CommentListSerializer(serializers.ModelSerializer):
    user = UserProfileListSerializer(read_only=True)

    class Meta:
        model = Comment
        fields = ['id', 'user', 'text', 'created_date']


class CommentDetailSerializer(serializers.ModelSerializer):
    user = UserProfileDetailSerializer(read_only=True)

    class Meta:
        model = Comment
        fields = ['id', 'user', 'text', 'created_date']

class CommentLikeSerializer(serializers.ModelSerializer):
    class Meta:
        model = CommentLike
        fields = ['id', 'user', 'comment', 'like']

class SavePostSerializer(serializers.ModelSerializer):
    class Meta:
        model = SavePost
        fields = '__all__'

class SavePostItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = SavePostItem
        fields = '__all__'

class StoriesListSerializer(serializers.ModelSerializer):
    user = UserProfileListSerializer(read_only=True)

    class Meta:
        model = Stories
        fields = ['id', 'user', 'created_date']


class StoriesDetailSerializer(serializers.ModelSerializer):
    user = UserProfileDetailSerializer(read_only=True)

    class Meta:
        model = Stories
        fields = ['id', 'user', 'file', 'created_date']


